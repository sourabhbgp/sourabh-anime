#!/usr/bin/env node
// Phase 1 checks in a real browser (a background Chrome per the ui-testing skill, or headless with STUDIO_HEADLESS=1).
//   STUDIO_TMP=<scratch> node studio/tools/test-phase1.mjs
// 1. burst 20 in 2 s: each visible under 2 s after its write finished, zero layout shift (CLS and every slot's
//    box), scroll position unchanged, only those 20 cards re-render
// 2. redraw 5 in each write mode (atomic, cp, chunks): no blank frame (checked every animation frame)
// 3. kill the server mid-burst and restart it: the page catches up by itself
// 4. reel 8's real konte.json (unchanged, ekonte/ paths): every cut and slot renders; server RSS
import fs from 'node:fs';
import path from 'node:path';
import { api, BASE, boardOrder, boxes, check, copyBoard, moved, needBuild, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser, frameRate } from './browser.mjs';
import { burst } from './burst.mjs';
import { redraw } from './redraw.mjs';
import { sleep } from './lib.mjs';

needBuild();
const SHOTS = path.join(STUDIO, 'fixtures/shots');
fs.mkdirSync(SHOTS, { recursive: true });
const out = { when: new Date().toISOString() };

const shownFor = (page, ids, v) =>
  page.evaluate(
    ([ids, v]) => {
      const m = {};
      for (const s of window.__studio.shown) if (ids.includes(s.frame) && (v == null || s.v >= v) && !m[s.frame]) m[s.frame] = s.t;
      return m;
    },
    [ids, v],
  );
async function waitShown(page, ids, v, ms = 10000) {
  const t0 = Date.now();
  for (;;) {
    const m = await shownFor(page, ids, v);
    if (Object.keys(m).length === ids.length || Date.now() - t0 > ms) return m;
    await sleep(50);
  }
}

const { root, dir, pool } = copyBoard('synth', { tag: 'phase1' });
let srv = await startServer(root);
await api('POST', '/api/boards', { path: dir });
const b = await openBrowser({ port: 9413 });
const { page } = b;
page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
try {
  await page.goto(`${BASE}/?debug=1`);
  await page.waitForFunction(() => document.querySelector('main[data-view="board"]'), null, { timeout: 15000 });
  await sleep(500);
  const fr = await frameRate(page);
  out.browser = { mode: b.mode, ...fr };
  console.log(`browser: ${b.mode}, ${fr.fps} frames/s, ${fr.visibility}`);
  const tot = await page.evaluate(() => ({ cuts: document.querySelector('main').dataset.cutsTotal, slots: document.querySelector('main').dataset.slotsTotal, inDom: document.querySelectorAll('[data-box]').length }));
  check('phase 1: board lays out 40 cuts and 100 slots (rows in view rendered)', tot.cuts === '40' && tot.slots === '100', `${tot.inDom} slots in the page now`);
  const B = `/api/boards/${(await api('GET', '/api/boards')).current}`;
  const slots = await boardOrder(B);

  // ---- 1. burst 20 in 2 s, in view
  await page.evaluate(() => window.scrollTo(0, 0));
  await sleep(600);
  const y0 = await page.evaluate(() => window.scrollY);
  const before = await boxes(page);
  await page.evaluate(() => {
    window.__cls = 0;
    new PerformanceObserver((l) => {
      for (const e of l.getEntries())
        if (!e.hadRecentInput) {
          window.__cls += e.value;
          window.__shifts = (window.__shifts || []).concat(
            (e.sources || []).map((x) => {
              const n = x.node?.nodeType === 1 ? x.node : x.node?.parentElement;
              return `${n?.tagName}.${(n?.className || '').toString().slice(0, 50)} "${(n?.textContent || '').slice(0, 30)}" ${Math.round(x.previousRect.x)}->${Math.round(x.currentRect.x)}`;
            }),
          );
        }
    }).observe({ type: 'layout-shift' });
    window.__studio.renders = {};
    window.__studio.shown = [];
  });
  let media = [];
  page.on('request', (r) => r.url().includes('/media/') && media.push(r.url()));
  const recs = await burst({ board: dir, ids: slots.slice(0, 20), secs: 2, mode: 'atomic', pool });
  const ids = recs.map((r) => r.frame);
  const shown = await waitShown(page, ids, 1);
  const lat = recs.map((r) => (shown[r.frame] ?? Infinity) - r.done).sort((a, b) => a - b);
  await sleep(500);
  const after = await boxes(page);
  const cls = await page.evaluate(() => window.__cls);
  const shifts = await page.evaluate(() => window.__shifts || []);
  if (shifts.length) console.log('shifted:', [...new Set(shifts)].slice(0, 12).join('\n  '));
  const y1 = await page.evaluate(() => window.scrollY);
  const rendered = Object.keys(await page.evaluate(() => window.__studio.renders));
  const mv = moved(before, after);
  out.burst = { maxMs: lat.at(-1), medianMs: lat[10], cls, boxDeltaPx: mv.px, boxes: mv.n, scroll: [y0, y1], rendered: rendered.length };
  check('burst 20 in 2 s: every frame visible', Object.keys(shown).length === 20, `${Object.keys(shown).length} of 20`);
  check('burst: each visible under 2 s after its write finished', lat.at(-1) < 2000, `max ${Math.round(lat.at(-1))} ms, median ${Math.round(lat[10])} ms`);
  check('burst: zero layout shift (CLS)', cls === 0, `CLS ${cls}`);
  check('burst: no slot box or cut row moved', mv.px < 0.5 && mv.n > 20, `max ${mv.px.toFixed(2)} px over ${mv.n} boxes`);
  check('burst: scroll position unchanged', y0 === y1, `${y0} -> ${y1}`);
  check('burst: only the changed cards re-rendered', rendered.length === 20 && rendered.every((f) => ids.includes(f)), `${rendered.length} cards rendered`);
  await page.screenshot({ path: path.join(SHOTS, 'phase1-board-after-burst.png') });

  // ---- 1b. a burst far below the view: data only, no picture fetched, nothing moves
  const far = slots.slice(-20);
  media = [];
  const beforeFar = await boxes(page);
  await page.evaluate(() => (window.__cls = 0));
  await burst({ board: dir, ids: far, secs: 1, mode: 'atomic', pool });
  const inStore = await (async () => {
    for (let i = 0; i < 100; i++) {
      const n = await page.evaluate((far) => far.filter((id) => window.__studio.frame(id)?.v === 1).length, far);
      if (n === 20) return n;
      await sleep(100);
    }
    return 0;
  })();
  await sleep(500);
  const fetched = media.filter((u) => far.some((id) => u.includes(`/${id}/`))).length;
  const mvFar = moved(beforeFar, await boxes(page));
  out.farBurst = { inStore, fetched, cls: await page.evaluate(() => window.__cls), scroll: await page.evaluate(() => window.scrollY), moved: mvFar.px };
  check('burst far below the view: the page data has all 20, no picture fetched', inStore === 20 && fetched === 0, `${inStore} in the page data, ${fetched} pictures fetched`);
  check('burst far below the view: CLS 0, nothing moved, scroll unchanged', out.farBurst.cls === 0 && mvFar.px < 0.5 && out.farBurst.scroll === 0);
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  const late = await waitShown(page, far, 1, 8000);
  check('scrolled down: they load then (fetched and faded in when near)', Object.keys(late).length >= 15, `${Object.keys(late).length} of 20 shown (the rest are in the last rows below the fold)`);
  await page.evaluate(() => window.scrollTo(0, 0));
  await sleep(400);

  // ---- 2. redraw 5 in each write mode: no blank frame
  out.redraw = {};
  for (const [i, mode] of ['atomic', 'cp', 'chunks'].entries()) {
    const five = ids.slice(i * 5, i * 5 + 5);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.evaluate((five) => {
      window.__blank = 0;
      window.__samples = 0;
      window.__sampling = true;
      const tick = () => {
        for (const id of five) {
          const box = document.querySelector(`[data-box="${id}"]`);
          const ok = [...(box?.querySelectorAll('img') || [])].some((im) => im.complete && im.naturalWidth > 0);
          window.__samples++;
          if (!ok) window.__blank++;
        }
        if (window.__sampling) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }, five);
    const rd = await redraw({ board: dir, ids: five, mode, gapMs: 100 });
    const m = await waitShown(page, five, 2);
    await sleep(300);
    const { blank, samples } = await page.evaluate(() => ((window.__sampling = false), { blank: window.__blank, samples: window.__samples }));
    const rl = rd.map((r) => (m[r.frame] ?? Infinity) - r.done);
    out.redraw[mode] = { blank, samples, maxMs: Math.max(...rl) };
    check(`redraw 5 (${mode}): every new version shown, no blank frame`, Object.keys(m).length === 5 && blank === 0, `${blank} blank of ${samples} samples, max ${Math.round(Math.max(...rl))} ms`);
  }

  // ---- 3. kill and restart mid-burst
  await page.evaluate(() => (window.__studio.shown = []));
  const ids2 = [];
  const p2 = burst({ board: dir, ids: slots.slice(20, 40), secs: 2, mode: 'atomic', pool, onDone: (r) => ids2.push(r.frame) });
  await sleep(900);
  await srv.kill();
  const tKill = Date.now();
  await sleep(1500);
  srv = await startServer(root);
  const tUp = Date.now();
  await p2;
  // caught up = the page's data has every frame (pictures off screen are fetched only when near)
  let m3 = {};
  for (let i = 0; i < 200; i++) {
    m3 = await page.evaluate((ids) => Object.fromEntries(ids.filter((id) => window.__studio.frame(id)?.v >= 1).map((id) => [id, Date.now()])), ids2);
    if (Object.keys(m3).length === 20) break;
    await sleep(100);
  }
  const caught = Math.max(...Object.values(m3)) - tUp;
  await sleep(500);
  const live = await page.evaluate(() => !document.querySelector('header').innerText.includes('Reconnecting'));
  out.restart = { killedAfterMs: 900, downMs: tUp - tKill, caughtUpMs: Math.round(caught), shown: Object.keys(m3).length };
  check('kill and restart mid-burst: the page catches up by itself', Object.keys(m3).length === 20 && live, `${Object.keys(m3).length} of 20, all in the page ${Math.round(caught)} ms after restart`);
  await page.evaluate(() => window.scrollTo(0, 0));
  await sleep(300);
  await page.screenshot({ path: path.join(SHOTS, 'phase1-board.png') });
} finally {
  await srv.stop();
}

// ---- 4. the real reel 8 konte.json, unchanged (133 placeholder pictures in ekonte/ and frames/)
{
  const t = copyBoard('totli', { withFrames: true, tag: 'phase1-totli' });
  const s2 = await startServer(t.root);
  try {
    const { id } = await api('POST', '/api/boards', { path: t.dir });
    // let the startup ingest finish, so "To review" opens on the whole board
    for (let last = -1, same = 0; same < 4; ) {
      const n = Object.values((await api('GET', `/api/boards/${id}`)).frames).filter((f) => f.v).length;
      same = n === last ? same + 1 : 0;
      last = n;
      await sleep(300);
    }
    await page.goto(`${BASE}/?debug=1`);
    await page.waitForFunction(() => document.querySelector('main[data-view="board"]'), null, { timeout: 15000 });
    await sleep(500);
    // scroll the whole board a screen at a time; every picture must load when it comes near
    const total = await page.evaluate(() => ({ cuts: document.querySelector('main').dataset.cutsTotal, slots: document.querySelector('main').dataset.slotsTotal }));
    let maxImgs = 0;
    for (let y = 0; y < 30000; y += 700) {
      await page.evaluate((y) => window.scrollTo(0, y), y);
      await sleep(250);
      maxImgs = Math.max(maxImgs, await page.evaluate(() => document.querySelectorAll('main img').length));
      if (await page.evaluate(() => window.scrollY + innerHeight >= document.body.scrollHeight - 2)) break;
    }
    await sleep(800);
    const shownIds = await page.evaluate(() => new Set(window.__studio.shown.map((x) => x.frame)).size);
    const n = { rows: Number(total.cuts), slots: Number(total.slots), loaded: shownIds, maxImgs };
    const board = await api('GET', `/api/boards/${id}`);
    await sleep(3000);
    const rss = s2.rss();
    out.totli = { ...n, frames: Object.keys(board.frames).length, counts: board.counts, rssMB: Math.round(rss / 1e6) };
    check("reel 8's real konte.json: 72 cuts, 133 slots (2 pictures shared by two cuts), every picture loads when scrolled to", n.rows === 72 && n.slots === 133 && n.loaded === 133, `${n.rows} cuts, ${n.slots} frames laid out, ${n.loaded} shown while scrolling, at most ${n.maxImgs} pictures in the page`);
    check('server RAM under 150 MB with 135 slots (133 files)', rss < 150e6, `${Math.round(rss / 1e6)} MB`);
    await page.screenshot({ path: path.join(SHOTS, 'phase1-totli.png') });
  } finally {
    await s2.stop();
  }
}
await b.close();

out.results = results;
fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-phase1.json'), JSON.stringify(out, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
