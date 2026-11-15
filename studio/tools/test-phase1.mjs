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
import { api, BASE, check, copyBoard, needBuild, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser, frameRate } from './browser.mjs';
import { burst } from './burst.mjs';
import { redraw } from './redraw.mjs';
import { sleep } from './lib.mjs';

needBuild();
const SHOTS = path.join(STUDIO, 'fixtures/shots');
fs.mkdirSync(SHOTS, { recursive: true });
const out = { when: new Date().toISOString() };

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
  await page.waitForFunction(() => document.querySelectorAll('[data-box]').length === 100, null, { timeout: 15000 });
  const fr = await frameRate(page);
  out.browser = { mode: b.mode, ...fr };
  console.log(`browser: ${b.mode}, ${fr.fps} frames/s, ${fr.visibility}`);
  check('phase 1: board renders 40 cuts and 100 slots', (await page.locator('[data-cut-row]').count()) === 40);

  // ---- 1. burst 20 in 2 s
  await page.evaluate(() => window.scrollTo(0, 2400));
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
  const recs = await burst({ board: dir, n: 20, secs: 2, mode: 'atomic', pool });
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
  out.burst = { maxMs: lat.at(-1), medianMs: lat[10], cls, boxDeltaPx: maxDelta(before, after), scroll: [y0, y1], rendered: rendered.length };
  check('burst 20 in 2 s: every frame visible', Object.keys(shown).length === 20, `${Object.keys(shown).length} of 20`);
  check('burst: each visible under 2 s after its write finished', lat.at(-1) < 2000, `max ${Math.round(lat.at(-1))} ms, median ${Math.round(lat[10])} ms`);
  check('burst: zero layout shift (CLS)', cls === 0, `CLS ${cls}`);
  check('burst: no slot box or cut row moved', maxDelta(before, after) < 0.5, `max ${maxDelta(before, after).toFixed(2)} px over ${Object.keys(before).length} boxes`);
  check('burst: scroll position unchanged', y0 === y1, `${y0} -> ${y1}`);
  check('burst: only the 20 changed cards re-rendered', rendered.length === 20 && rendered.every((f) => ids.includes(f)), `${rendered.length} cards rendered`);
  await page.screenshot({ path: path.join(SHOTS, 'phase1-board-after-burst.png') });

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
  const p2 = burst({ board: dir, n: 20, secs: 2, mode: 'atomic', pool, onDone: (r) => ids2.push(r.frame) });
  await sleep(900);
  await srv.kill();
  const tKill = Date.now();
  await sleep(1500);
  srv = await startServer(root);
  const tUp = Date.now();
  await p2;
  const m3 = await waitShown(page, ids2, 1, 20000);
  const caught = Math.max(...Object.values(m3)) - tUp;
  await sleep(500);
  const live = await page.evaluate(() => !document.querySelector('header').innerText.includes('Reconnecting'));
  out.restart = { killedAfterMs: 900, downMs: tUp - tKill, caughtUpMs: Math.round(caught), shown: Object.keys(m3).length };
  check('kill and restart mid-burst: the page catches up by itself', Object.keys(m3).length === 20 && live, `${Object.keys(m3).length} of 20, all shown ${Math.round(caught)} ms after restart`);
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
    await page.waitForFunction(() => document.querySelectorAll('[data-box]').length >= 135, null, { timeout: 15000 });
    const t0 = Date.now();
    let n = {};
    for (;;) {
      n = await page.evaluate(() => ({
        rows: document.querySelectorAll('[data-cut-row]').length,
        slots: document.querySelectorAll('[data-cut-row] [data-box]').length,
        loaded: [...document.querySelectorAll('[data-cut-row] [data-box]')].filter((b) => [...b.querySelectorAll('img')].some((i) => i.complete && i.naturalWidth)).length,
      }));
      if (n.loaded === 135 || Date.now() - t0 > 30000) break;
      await sleep(300);
    }
    const board = await api('GET', `/api/boards/${id}`);
    await sleep(3000);
    const rss = s2.rss();
    out.totli = { ...n, frames: Object.keys(board.frames).length, counts: board.counts, rssMB: Math.round(rss / 1e6) };
    check("reel 8's real konte.json: all 72 cuts and 135 slots render with pictures", n.rows === 72 && n.slots === 135 && n.loaded === 135, `${n.rows} cuts, ${n.slots} slots, ${n.loaded} with a picture`);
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
