#!/usr/bin/env node
// Phase 3 checks: bulk verdicts and the keyboard (docs/plans/studio-ux.md section 8, over studio-keys.md).
//   STUDIO_TMP=<scratch> node studio/tools/test-phase3.mjs
// A. Shift-select 30, A: one request, 30 history lines, counts right, nothing jumps.
// B. A keyboard-only pass over 50 frames in "To review": A approves and moves to the next to review;
//    R + typed reason + Enter; then R + 1 reuses that reason (two keys). Time per key measured.
//    The filter's rows do not move while judging.
// C. Every other key, and the fast-key cases: two A presses 10 ms apart judge two frames; a held A judges one.
import fs from 'node:fs';
import path from 'node:path';
import { api, BASE, check, copyBoard, needBuild, readEvents, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { burst } from './burst.mjs';
import { redraw } from './redraw.mjs';
import { sleep } from './lib.mjs';

needBuild();
const SHOTS = path.join(STUDIO, 'fixtures/shots');
const out = {};
const g = (page) => page.evaluate(() => ({ f: window.__studio.focused, sel: window.__studio.selected || [] }));
async function until(fn, ms = 6000) {
  const t0 = Date.now();
  for (;;) {
    const v = await fn();
    if (v || Date.now() - t0 > ms) return v;
    await sleep(20);
  }
}
const boxes = (page) =>
  page.evaluate(() => {
    const m = {};
    for (const el of document.querySelectorAll('[data-box], [data-cut-row]')) {
      const r = el.getBoundingClientRect();
      m[(el.dataset.box || 'row:' + el.dataset.cutRow) + ':' + Object.keys(m).length] = [r.left, r.top + window.scrollY, r.width, r.height];
    }
    return m;
  });
const maxDelta = (a, b) => Math.max(0, ...Object.keys(a).map((k) => (b[k] ? Math.max(...a[k].map((v, i) => Math.abs(v - b[k][i]))) : 9999)));

async function setup(tag, n = 50) {
  const { root, dir, pool } = copyBoard('synth', { tag });
  const srv = await startServer(root);
  const { id } = await api('POST', '/api/boards', { path: dir });
  await burst({ board: dir, n, secs: 1.5, mode: 'atomic', pool });
  await until(async () => Object.values((await api('GET', `/api/boards/${id}`)).frames).filter((f) => f.v).length === n);
  return { root, dir, srv, id, B: `/api/boards/${id}` };
}
const openPage = async (page) => {
  await page.goto(`${BASE}/?debug=1`);
  await page.waitForFunction(() => document.querySelectorAll('[data-cut-row]').length > 0);
  await sleep(800);
};

const b = await openBrowser({ port: 9415 });
const { page } = b;
page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
let verdictPosts = 0;
page.on('request', (r) => r.method() === 'POST' && r.url().includes('/verdicts') && verdictPosts++);

// ---------- A. shift-select 30, approve ----------
{
  const t = await setup('phase3a');
  try {
    await openPage(page);
    const order = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"]')].map((f) => f.dataset.frame));
    await page.locator(`[data-box="${order[0]}"]`).click();
    await page.locator(`[data-box="${order[29]}"]`).click({ modifiers: ['Shift'] });
    const sel = (await g(page)).sel;
    check('shift-click selects a range of 30', sel.length === 30, `${sel.length} selected`);
    const bar = await page.locator('[data-selected-count]').innerText();
    check('the status line becomes the selection bar', bar === '30 selected', bar);
    const before = await boxes(page);
    await page.evaluate(() => {
      window.__cls = 0;
      new PerformanceObserver((l) => l.getEntries().forEach((e) => !e.hadRecentInput && (window.__cls += e.value))).observe({ type: 'layout-shift' });
    });
    const ev0 = readEvents(t.dir).filter((e) => e.type === 'verdict').length;
    verdictPosts = 0;
    await page.keyboard.press('a');
    const s = await until(async () => {
      const x = await api('GET', t.B);
      return x.counts.approved === 30 && x;
    });
    await sleep(700);
    const ev1 = readEvents(t.dir).filter((e) => e.type === 'verdict').length;
    const after = await boxes(page);
    const cls = await page.evaluate(() => window.__cls);
    out.bulk = { posts: verdictPosts, lines: ev1 - ev0, counts: s.counts, cls, boxDeltaPx: maxDelta(before, after) };
    check('A on 30 selected: one request', verdictPosts === 1, `${verdictPosts} POST /verdicts`);
    check('30 history lines in events.jsonl', ev1 - ev0 === 30, `${ev1 - ev0}`);
    check('counts right after bulk approve', s.counts.approved === 30 && s.counts.needs_approval === 20 && s.counts.todo === 50);
    check('nothing jumps: CLS 0 and no box moved', cls === 0 && maxDelta(before, after) < 0.5, `CLS ${cls}, max ${maxDelta(before, after).toFixed(2)} px`);
    const f = (await g(page)).f;
    check('focus moved to the next frame to review', f === order[30], `${f}`);
    check('selection cleared after the verdict', (await g(page)).sel.length === 0);
    const msg = await page.locator('[data-message]').getAttribute('data-message');
    check('the message slot names it with U undo', msg === 'Approved 30 frames' && (await page.locator('[data-status-line]').innerText()).includes('undo'), msg);
  } finally {
    await t.srv.stop();
  }
}

// ---------- B. keyboard-only pass over 50 frames ----------
{
  const t = await setup('phase3b');
  try {
    await openPage(page);
    const order = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"][data-dim="0"]')].map((f) => f.dataset.frame));
    check('the page opens on To review with 50 frames, focus on the first', order.length === 50 && (await g(page)).f === order[0], `${order.length}, focus ${(await g(page)).f}`);
    const rows0 = await boxes(page);
    const times = [];
    const reasonKeys = [];
    const rejectAt = new Set([4, 14, 24, 34, 44]);
    for (let i = 0; i < 50; i++) {
      const cur = (await g(page)).f;
      const t0 = Date.now();
      if (rejectAt.has(i)) {
        await page.keyboard.press('r');
        await page.waitForSelector('[data-reason-box] textarea');
        if (i === 4) {
          await page.keyboard.type('eyes look right; must look left at him');
          await page.keyboard.press('Enter');
          reasonKeys.push('typed');
        } else {
          if (i === 14) await page.screenshot({ path: path.join(SHOTS, 'phase3-reason-box.png') });
          await page.keyboard.press('1'); // the last reason: R then 1, two keys
          reasonKeys.push('R 1');
        }
      } else await page.keyboard.press('a');
      const moved = await until(async () => (await g(page)).f !== cur || i === 49, 4000);
      times.push(Date.now() - t0);
      if (!moved) break;
      await sleep(120);
    }
    const s = await until(async () => {
      const x = await api('GET', t.B);
      return x.counts.approved === 45 && x.counts.rejected === 5 && x;
    });
    const rows1 = await boxes(page);
    const rej = Object.values(s.frames || {}).filter((f) => f.status === 'rejected');
    const avg = times.reduce((a, c) => a + c, 0) / times.length;
    out.pass = { frames: times.length, avgMs: Math.round(avg), maxMs: Math.max(...times), counts: s.counts };
    check('keyboard pass over 50 frames: 45 approved, 5 rejected, none left', s && s.counts.needs_approval === 0, JSON.stringify(s?.counts));
    check('each key moves on to the next frame well under 1 s', Math.max(...times) < 1000, `average ${Math.round(avg)} ms, max ${Math.max(...times)} ms from key to next frame focused`);
    check('a repeated reason is two keys (R, 1)', rej.length === 5 && rej.every((r) => r.reason === 'eyes look right; must look left at him'), reasonKeys.join(', '));
    check('filter rows do not move while judging', maxDelta(rows0, rows1) < 0.5, `max ${maxDelta(rows0, rows1).toFixed(2)} px`);
    const msg = await page.locator('[data-message]').getAttribute('data-message');
    check('the end of the list says what is left', /^Nothing left to review\. 5 rejects wait: S sends them/.test(msg || ''), msg);
    await page.screenshot({ path: path.join(SHOTS, 'phase3-filter-after-pass.png') });
  } finally {
    await t.srv.stop();
  }
}

// ---------- C. every other key ----------
{
  const t = await setup('phase3c');
  try {
    await openPage(page);
    const key = async (k, wait = 150) => (await page.keyboard.press(k), await sleep(wait));
    await key('4', 400); // All
    const all = await page.evaluate(() => [...new Set([...document.querySelectorAll('figure[data-frame]')].map((f) => f.dataset.frame))].filter(Boolean));
    const drawn = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"]')].map((f) => f.dataset.frame));
    const r = {};
    r.start = (await g(page)).f === all[0];
    await key('j');
    r.j = (await g(page)).f === all[1];
    await key('ArrowRight');
    r.right = (await g(page)).f === all[2];
    await key('k');
    r.k = (await g(page)).f === all[1];
    await key('ArrowLeft');
    r.left = (await g(page)).f === all[0];
    await key('ArrowDown', 700);
    const fDown = (await g(page)).f;
    r.down = await page.evaluate(
      ([a, d]) => d !== a && document.querySelector(`[data-box="${d}"]`).getBoundingClientRect().top > document.querySelector(`[data-box="${a}"]`).getBoundingClientRect().bottom,
      [all[0], fDown],
    );
    await key('ArrowUp', 400);
    r.up = (await g(page)).f === all[0];
    await key('End', 600);
    r.end = (await g(page)).f === all.at(-1);
    await key('Home', 600);
    r.home = (await g(page)).f === all[0];
    await key('x');
    r.x = (await g(page)).sel.includes(all[0]);
    await key('x');
    await key('c');
    r.c = (await g(page)).sel.length === 3; // S1-01 has 3 panels
    await key('Escape');
    r.escClears = (await g(page)).sel.length === 0;
    await page.keyboard.press('Shift+j');
    await page.keyboard.press('Shift+j');
    await sleep(150);
    r.shiftJ = (await g(page)).sel.length === 3;
    await key('2', 300);
    r.filterClearsSelection = (await g(page)).sel.length === 0 && (await page.locator('[data-filter-control]').getAttribute('data-filter-control')) === 'approved';
    await key('4', 300);
    await key('Meta+a');
    r.cmdA = (await g(page)).sel.length === 50;
    await key('Escape');
    // Space: look closer; Esc returns
    await key('Home', 400);
    await key(' ', 400);
    r.space = await page.locator('[data-look-closer]').isVisible();
    await key('Escape', 300);
    r.spaceEsc = !(await page.locator('[data-look-closer]').count());
    // N from a frame that is not drawn
    await page.evaluate((id) => document.querySelector(`[data-box="${id}"]`).click(), all[60]);
    await sleep(100);
    await key('n', 600);
    r.n = drawn.includes((await g(page)).f);
    // Enter: Review; J inside; A inside; U; Esc
    await key('Home', 400);
    await key('Enter', 500);
    r.enter = (await page.locator('main[data-view="review"]').count()) === 1;
    await page.screenshot({ path: path.join(SHOTS, 'phase3-review.png') });
    await key('j', 300);
    r.reviewJ = (await g(page)).f === all[1];
    await key('a', 600);
    r.reviewA = (await api('GET', t.B)).frames[all[1]].status === 'approved' && (await g(page)).f !== all[1];
    await key('u', 700);
    r.u = (await api('GET', t.B)).frames[all[1]].status === 'needs_approval' && (await g(page)).f === all[1];
    await key('ArrowDown', 400);
    r.reviewDown = (await page.locator('main[data-view="review"]').getAttribute('data-review-cut')) === 'S1-02';
    if (!r.reviewDown) console.log('review cut after Down:', await page.locator('main[data-view="review"]').getAttribute('data-review-cut'), (await g(page)).f);
    await key('ArrowUp', 400);
    await key('Escape', 400);
    r.reviewEsc = (await page.locator('main[data-view="board"]').count()) === 1;
    // Shift+A on the focused cut: every frame of it that needs review, then the next cut
    await key('Home', 300);
    await page.keyboard.press('Shift+A');
    await sleep(700);
    const sa = await api('GET', t.B);
    r.shiftA = ['S1-01a', 'S1-01b', 'S1-01c'].every((f) => sa.frames[f].status === 'approved') && (await g(page)).f === 'S1-02a';
    await key('Meta+z', 700);
    r.cmdZ = ['S1-01a', 'S1-01b', 'S1-01c'].every((f) => sa.frames[f] && true) && (await api('GET', t.B)).frames['S1-01a'].status === 'needs_approval' && (await g(page)).f === 'S1-01a';
    // Two A presses 10 ms apart judge two different frames; focus ends on the third.
    const startF = (await g(page)).f;
    await page.keyboard.press('a');
    await sleep(10);
    await page.keyboard.press('a');
    await sleep(900);
    const fa = await api('GET', t.B);
    const evA = readEvents(t.dir).filter((e) => e.type === 'verdict' && e.verdict === 'approved');
    const lastTwo = evA.slice(-2).map((e) => e.frame);
    r.fastA = lastTwo[0] === startF && lastTwo[1] !== startF && fa.frames[lastTwo[1]].status === 'approved' && (await g(page)).f !== lastTwo[1];
    // A held down (key repeat) judges once.
    const n0 = readEvents(t.dir).filter((e) => e.type === 'verdict').length;
    await page.keyboard.down('a');
    await page.keyboard.down('a');
    await page.keyboard.down('a');
    await page.keyboard.up('a');
    await sleep(700);
    r.heldA = readEvents(t.dir).filter((e) => e.type === 'verdict').length === n0 + 1;
    await key('2', 300);
    r.f2 = (await page.locator('[data-filter-control]').getAttribute('data-filter-control')) === 'approved';
    await key('1', 300);
    r.f1 = (await page.locator('[data-filter-control]').getAttribute('data-filter-control')) === 'needs';
    await key('?', 300);
    r.help = await page.getByText('Next frame to review (wraps)').isVisible();
    await key('Escape', 300);
    // T: the cut text sheet; O: camera marks; G: go to cut
    await key('t', 300);
    r.t = await page.locator('[data-text-sheet]').isVisible();
    await key('t', 300);
    r.tOff = !(await page.locator('[data-text-sheet]').count());
    await key('o', 200);
    r.o = await page.evaluate(() => localStorage.getItem('studio.marks') === '1');
    await key('o', 200);
    await key('g', 300);
    await page.keyboard.type('S2-05');
    await key('Enter', 500);
    r.g = (await g(page)).f === 'S2-05a';
    // R on a selection: one shared reason; S sends.
    await key('4', 400);
    await key('Home', 300);
    await key('x');
    await key('j');
    await key('x');
    await key('r', 300);
    await page.keyboard.type('both too dark');
    await page.screenshot({ path: path.join(SHOTS, 'phase3-reason-box-two.png') });
    await key('Enter', 700);
    const s2 = await api('GET', t.B);
    const dark = Object.values(s2.frames).filter((f) => f.reason === 'both too dark');
    r.rejectSelection = dark.length === 2;
    await key('s', 600);
    r.s = JSON.parse(fs.readFileSync(path.join(t.dir, 'studio/rejects.json'), 'utf8')).rejects.length === 2;
    // V on a redrawn frame, on the Board: flips in place; A is off while the old one shows.
    await redraw({ board: t.dir, ids: [dark[0].id], mode: 'atomic' });
    await until(async () => (await api('GET', t.B)).frames[dark[0].id].v === 2);
    await sleep(1000);
    await page.evaluate((id) => document.querySelector(`[data-box="${id}"]`).click(), dark[0].id);
    await key('v', 400);
    const fl = await page.locator(`figure[data-frame="${dark[0].id}"]`).getAttribute('data-flipped');
    await key('a', 300);
    const blocked = (await page.locator('[data-message]').getAttribute('data-message')) === 'Showing the old one. V goes back';
    r.v = fl === '1' && blocked && (await page.getByText('v1, old').isVisible());
    await page.screenshot({ path: path.join(SHOTS, 'phase3-flip.png') });
    await key('v', 300);
    await key('Enter', 600);
    await page.screenshot({ path: path.join(SHOTS, 'phase3-review-redrawn.png') });
    r.reviewCaption = (await page.locator('[data-caption]').innerText()).includes('Rejected v1: both too dark');
    await key('Escape', 400);
    // Esc closes the reason box without a verdict.
    await key('r', 300);
    await key('Escape', 300);
    r.escBox = !(await page.locator('[data-reason-box]').count());
    // '.': frames that arrive after the filter was opened wait behind "N new", then come in.
    await key('1', 400);
    await burst({ board: t.dir, n: 3, secs: 0.3, mode: 'atomic' });
    await sleep(1200);
    const pill = await page.locator('[data-new-pill]').innerText().catch(() => '');
    await key('.', 400);
    r.dot = pill === '3 new' && (await page.locator('[data-new-pill]').count()) === 0;
    await key('4', 500);
    await page.evaluate(() => window.scrollTo(0, 0));
    await sleep(300);
    await page.screenshot({ path: path.join(SHOTS, 'phase3-board.png') });
    out.keys = r;
    for (const [k, v] of Object.entries(r)) check(`key ${k}`, v);
  } finally {
    await t.srv.stop();
  }
}
await b.close();

out.results = results;
fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-phase3.json'), JSON.stringify(out, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
