#!/usr/bin/env node
// Phase 3 checks: bulk verdicts and the keyboard (docs/plans/studio-keys.md).
//   STUDIO_TMP=<scratch> node studio/tools/test-phase3.mjs
// A. Shift-select 30, A: one request, 30 history lines, counts right, nothing jumps.
// B. A keyboard-only pass over 50 frames in "Needs my approval": A approves and moves to the next that needs
//    approval; R + typed reason + Enter; then R + 1 reuses that reason (two keys). Time per approval measured.
//    The filter's rows do not move while judging.
// C. Every other key: J K N Home End X Space C Shift+J Cmd+A Esc Enter (detail: J K A V Esc) U Cmd+Z 1-4 . S ?
import fs from 'node:fs';
import path from 'node:path';
import { api, BASE, check, copyBoard, needBuild, readEvents, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { burst } from './burst.mjs';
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

async function setup(tag) {
  const { root, dir, pool } = copyBoard('synth', { tag });
  const srv = await startServer(root);
  const { id } = await api('POST', '/api/boards', { path: dir });
  await burst({ board: dir, n: 50, secs: 1.5, mode: 'atomic', pool });
  await until(async () => Object.values((await api('GET', `/api/boards/${id}`)).frames).filter((f) => f.v).length === 50);
  return { root, dir, srv, id, B: `/api/boards/${id}` };
}

const b = await openBrowser({ port: 9415 });
const { page } = b;
page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
let verdictPosts = 0;
page.on('request', (r) => r.method() === 'POST' && r.url().includes('/verdicts') && verdictPosts++);

// ---------- A. shift-select 30, approve ----------
{
  const t = await setup('phase3a');
  try {
    await page.goto(`${BASE}/?debug=1`);
    await page.waitForFunction(() => document.querySelectorAll('[data-box]').length === 100);
    await sleep(800);
    const order = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"]')].map((f) => f.dataset.frame));
    await page.locator(`[data-box="${order[0]}"]`).click();
    await page.locator(`[data-box="${order[29]}"]`).click({ modifiers: ['Shift'] });
    const sel = (await g(page)).sel;
    check('shift-click selects a range of 30', sel.length === 30, `${sel.length} selected`);
    const y0 = await page.evaluate(() => window.scrollY);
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
    // Focus moves to the next frame that needs approval (that may scroll); boxes are compared in page coordinates.
    const after = await boxes(page);
    const cls = await page.evaluate(() => window.__cls);
    out.bulk = { posts: verdictPosts, lines: ev1 - ev0, counts: s.counts, cls, boxDeltaPx: maxDelta(before, after), scroll: [y0, await page.evaluate(() => window.scrollY)] };
    check('A on 30 selected: one request', verdictPosts === 1, `${verdictPosts} POST /verdicts`);
    check('30 history lines in events.jsonl', ev1 - ev0 === 30, `${ev1 - ev0}`);
    check('counts right after bulk approve', s.counts.approved === 30 && s.counts.needs_approval === 20 && s.counts.todo === 50);
    check('nothing jumps: CLS 0 and no box moved', cls === 0 && maxDelta(before, after) < 0.5, `CLS ${cls}, max ${maxDelta(before, after).toFixed(2)} px`);
    const f = (await g(page)).f;
    check('focus moved to the next frame that needs approval', f === order[30], `${f}`);
    check('selection cleared after the verdict', (await g(page)).sel.length === 0);
  } finally {
    await t.srv.stop();
  }
}

// ---------- B. keyboard-only pass over 50 frames ----------
{
  const t = await setup('phase3b');
  try {
    await page.goto(`${BASE}/?debug=1`);
    await page.waitForFunction(() => document.querySelectorAll('[data-box]').length === 100);
    await sleep(800);
    await page.keyboard.press('1'); // Needs my approval
    await sleep(500);
    const order = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"]:not(.opacity-35)')].map((f) => f.dataset.frame));
    check('Needs my approval opens with 50 frames, focus on the first', order.length === 50 && (await g(page)).f === order[0], `${order.length}, focus ${(await g(page)).f}`);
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
          if (i === 14) await page.screenshot({ path: path.join(SHOTS, 'phase3-reason-box-recent.png') });
          await page.keyboard.press('1'); // the last reason: R then 1, two keys
          reasonKeys.push('R 1');
        }
      } else await page.keyboard.press('a');
      const moved = await until(async () => (await g(page)).f !== cur || i === 49, 4000);
      times.push(Date.now() - t0);
      if (!moved) break;
      await sleep(120); // a person's pace between keys is longer; this only keeps key order honest
    }
    const s = await until(async () => {
      const x = await api('GET', t.B);
      return x.counts.approved === 45 && x.counts.rejected === 5 && x;
    });
    const rows1 = await boxes(page);
    const rej = Object.values(s.frames || {}).filter((f) => f.status === 'rejected');
    const avg = times.reduce((a, b) => a + b, 0) / times.length;
    out.pass = { frames: times.length, avgMs: Math.round(avg), maxMs: Math.max(...times), counts: s.counts, reasons: rej.map((r) => r.reason) };
    check('keyboard pass over 50 frames: 45 approved, 5 rejected, none left', s && s.counts.needs_approval === 0, JSON.stringify(s?.counts));
    check('each key moves on to the next frame well under 1 s', Math.max(...times) < 1000, `average ${Math.round(avg)} ms, max ${Math.max(...times)} ms from key to next frame focused`);
    check('a repeated reason is two keys (R, 1)', rej.length === 5 && rej.every((r) => r.reason === 'eyes look right; must look left at him'), reasonKeys.join(', '));
    check('filter rows do not move while judging', maxDelta(rows0, rows1) < 0.5, `max ${maxDelta(rows0, rows1).toFixed(2)} px`);
    await page.screenshot({ path: path.join(SHOTS, 'phase3-filter-after-pass.png') });
  } finally {
    await t.srv.stop();
  }
}

// ---------- C. every other key ----------
{
  const t = await setup('phase3c');
  try {
    await page.goto(`${BASE}/?debug=1`);
    await page.waitForFunction(() => document.querySelectorAll('[data-box]').length === 100);
    await sleep(800);
    const all = await page.evaluate(() => [...new Set([...document.querySelectorAll('figure[data-frame]')].map((f) => f.dataset.frame))]);
    const drawn = await page.evaluate(() => [...document.querySelectorAll('figure[data-status="needs_approval"]')].map((f) => f.dataset.frame));
    const key = async (k, wait = 150) => (await page.keyboard.press(k), await sleep(wait));
    const r = {};
    r.start = (await g(page)).f === all[0];
    await key('j');
    r.j = (await g(page)).f === all[1];
    await key('ArrowRight');
    r.right = (await g(page)).f === all[2];
    await key('k');
    r.k = (await g(page)).f === all[1];
    await key('ArrowUp');
    r.up = (await g(page)).f === all[0];
    await key('End', 600);
    r.end = (await g(page)).f === all.at(-1);
    await key('Home', 600);
    r.home = (await g(page)).f === all[0];
    await key('x');
    r.x = (await g(page)).sel.includes(all[0]);
    await key(' ');
    r.space = !(await g(page)).sel.includes(all[0]);
    await key('c');
    r.c = (await g(page)).sel.length === 3; // S1-01 has 3 panels
    await key('Escape');
    r.esc = (await g(page)).sel.length === 0;
    await page.keyboard.press('Shift+j');
    await page.keyboard.press('Shift+j');
    await sleep(150);
    r.shiftJ = (await g(page)).sel.length === 3;
    await key('Escape');
    await key('Meta+a');
    r.cmdA = (await g(page)).sel.length === 50;
    await key('Escape');
    // N: next that needs approval. Focus a to-draw frame (S3-...), press N.
    await page.evaluate((id) => document.querySelector(`[data-box="${id}"]`).click(), all[60]);
    await sleep(100);
    await key('n', 600);
    r.n = drawn.includes((await g(page)).f);
    // Enter: detail view, J inside it, A inside it, V, Esc.
    await key('Home', 400);
    await key('Enter', 400);
    r.enter = await page.locator('[role=region][aria-label^="Detail of"]').isVisible();
    await key('j', 300);
    r.detailJ = (await page.locator('[role=region]').getAttribute('aria-label')) === `Detail of ${all[1]}`;
    await page.screenshot({ path: path.join(SHOTS, 'phase3-detail.png') });
    await key('a', 600);
    const st = await api('GET', t.B);
    r.detailA = st.frames[all[1]].status === 'approved' && (await page.locator('[role=region]').getAttribute('aria-label')) !== `Detail of ${all[1]}`;
    await key('u', 600);
    r.u = (await api('GET', t.B)).frames[all[1]].status === 'needs_approval' && (await page.locator('[role=region]').getAttribute('aria-label')) === `Detail of ${all[1]}`;
    await key('Escape', 300);
    r.detailEsc = !(await page.locator('[role=region][aria-label^="Detail of"]').count());
    await key('a', 500);
    await key('Meta+z', 600);
    r.cmdZ = (await api('GET', t.B)).frames[all[1]].status === 'needs_approval' && (await g(page)).f === all[1];
    await key('2', 300);
    r.f2 = await page.evaluate(() => document.querySelector('button[title="Key 2"]').className.includes('bg-chip-active'));
    await key('3', 300);
    await key('4', 300);
    await key('1', 300);
    r.f1 = await page.evaluate(() => document.querySelector('button[title="Key 1"]').className.includes('bg-chip-active'));
    await key('?', 300);
    r.help = await page.getByRole('dialog').getByText('Next frame that needs approval').isVisible();
    await key('Escape', 300);
    // R on a selection: one shared reason; S sends.
    await key('x');
    await key('j');
    await key('x');
    await key('r', 300);
    await page.keyboard.type('both too dark');
    await page.screenshot({ path: path.join(SHOTS, 'phase3-reason-box-two.png') });
    await key('Enter', 600);
    const s2 = await api('GET', t.B);
    r.rejectSelection = Object.values(s2.frames).filter((f) => f.reason === 'both too dark').length === 2;
    await key('s', 600);
    r.s = JSON.parse(fs.readFileSync(path.join(t.dir, 'studio/rejects.json'), 'utf8')).rejects.length === 2;
    // V in the detail view of a redrawn frame: old and new side by side, V flips them in place.
    const { redraw } = await import('./redraw.mjs');
    const redrawnId = Object.values(s2.frames).find((f) => f.reason === 'both too dark').id;
    await redraw({ board: t.dir, ids: [redrawnId], mode: 'atomic' });
    await until(async () => (await api('GET', t.B)).frames[redrawnId].v === 2);
    await sleep(400);
    await page.evaluate((id) => document.querySelector(`[data-box="${id}"]`).click(), redrawnId);
    await key('Enter', 800);
    const sideBySide = await page.getByText('v1 rejected', { exact: true }).isVisible();
    await page.screenshot({ path: path.join(SHOTS, 'phase3-detail-redrawn.png') });
    await key('v', 300);
    r.v = sideBySide && (await page.getByText('v1 rejected (flipped, V)').isVisible());
    await key('Escape', 300);
    // Esc closes the reason box without a verdict.
    await key('r', 300);
    await key('Escape', 300);
    r.escBox = !(await page.locator('[data-reason-box]').count());
    // '.': frames that arrive after the filter was opened wait behind a pill, then come in.
    await key('1', 400);
    await burst({ board: t.dir, n: 3, secs: 0.3, mode: 'atomic' });
    await sleep(1200);
    const pill = await page.getByText('3 new to review').isVisible();
    await key('.', 400);
    r.dot = pill && (await page.getByText('3 new to review').count()) === 0;
    await page.keyboard.press('4');
    await sleep(500);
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
