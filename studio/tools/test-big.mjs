#!/usr/bin/env node
// Scale test on a 1000-slot board (fixtures/big, 400 cuts, 9:16): the virtualized Board against ?novirtual=1
// (every row rendered, every picture loaded). Measures: pictures in the page, page nodes, JS heap, the test
// Chrome's memory (all its processes) at load and after scrolling the whole board, scroll smoothness (frame
// times while wheel-scrolling), a burst of 20 with zero layout shift, and the server's memory.
//   node studio/tools/make-fixtures.mjs big; STUDIO_TMP=<scratch> node studio/tools/test-big.mjs
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { api, BASE, boardOrder, boxes, check, copyBoard, moved, needBuild, results, startServer, STUDIO } from './testenv.mjs';
import { openBrowser } from './browser.mjs';
import { burst } from './burst.mjs';
import { sleep } from './lib.mjs';

needBuild();
const out = {};
const t = copyBoard('big', { tag: 'big' });
const konte = JSON.parse(fs.readFileSync(path.join(t.dir, 'konte.json'), 'utf8'));
const all = konte.cuts.flatMap((c) => c.panels.map((p) => p.img.slice(7, -4)));
const held = all.slice(0, 20); // left empty for the burst
for (const id of all.slice(20)) fs.copyFileSync(path.join(t.pool, `${id}.png`), path.join(t.dir, 'frames', `${id}.png`));

const srv = await startServer(t.root);
const t0 = Date.now();
const { id } = await api('POST', '/api/boards', { path: t.dir });
const B = `/api/boards/${id}`;
for (;;) {
  const c = (await api('GET', B)).counts;
  if (c.drawn === 980) break;
  if (Date.now() - t0 > 240000) throw new Error(`ingest stuck at ${c.drawn}`);
  await sleep(1000);
}
out.ingest = { frames: 980, seconds: Math.round((Date.now() - t0) / 100) / 10, serverMB: Math.round(srv.rss() / 1e6) };
console.log('ingest', out.ingest);

const PORT = 9418;
const chromeMB = () => {
  const lines = execFileSync('ps', ['-A', '-o', 'rss=,command=']).toString().split('\n');
  return Math.round(lines.filter((l) => l.includes(`studio-chrome-${PORT}`)).reduce((n, l) => n + Number(l.trim().split(/\s+/)[0] || 0), 0) / 1024);
};

async function measure(page, cdp) {
  const m = Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map((x) => [x.name, x.value]));
  const dom = await page.evaluate(() => ({ imgs: document.querySelectorAll('img').length, slots: document.querySelectorAll('[data-box]').length }));
  return { imgs: dom.imgs, slotsInPage: dom.slots, nodes: m.Nodes, jsHeapMB: Math.round(m.JSHeapUsedSize / 1e6), chromeMB: chromeMB() };
}

async function run(mode) {
  const b = await openBrowser({ port: PORT });
  const { page } = b;
  page.on('pageerror', (e) => console.log('PAGE ERROR', e.message));
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Performance.enable');
  try {
    const tl = Date.now();
    await page.goto(`${BASE}/?debug=1${mode === 'novirtual' ? '&novirtual=1' : ''}`);
    await page.waitForFunction(() => document.querySelector('main[data-view="board"]'));
    await page.keyboard.press('4');
    await sleep(3000);
    const loadMs = Date.now() - tl;
    const atLoad = await measure(page, cdp);
    // wheel through the whole board, sampling the frame times and the number of pictures in the page
    await page.evaluate(() => {
      window.__frames = [];
      let last = performance.now();
      window.__sampling = true;
      const tick = (t) => {
        window.__frames.push(t - last);
        last = t;
        if (window.__sampling) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
    await page.mouse.move(700, 450);
    let maxImgs = 0;
    const height = await page.evaluate(() => document.body.scrollHeight);
    for (let i = 0; i < 400; i++) {
      await page.mouse.wheel(0, 300);
      await sleep(16);
      if (i % 10 === 0) maxImgs = Math.max(maxImgs, await page.evaluate(() => document.querySelectorAll('img').length));
      if (await page.evaluate(() => window.scrollY + innerHeight >= document.body.scrollHeight - 4)) break;
    }
    const frames = await page.evaluate(() => ((window.__sampling = false), window.__frames.slice(2)));
    const avg = frames.reduce((a, c) => a + c, 0) / frames.length;
    const slow = frames.filter((f) => f > 34).length;
    await sleep(2500);
    const afterScroll = await measure(page, cdp);
    const r = { loadMs, boardHeightPx: height, atLoad, afterScroll, maxImgsWhileScrolling: maxImgs, scroll: { frames: frames.length, avgFrameMs: Math.round(avg * 10) / 10, over34ms: slow, worstMs: Math.round(Math.max(...frames)) } };
    // burst of 20 at the top of the view: zero layout shift (virtualized only)
    if (mode === 'virtual') {
      await page.evaluate(() => window.scrollTo(0, 0));
      await sleep(800);
      const before = await boxes(page);
      await page.evaluate(() => {
        window.__cls = 0;
        new PerformanceObserver((l) => l.getEntries().forEach((e) => !e.hadRecentInput && (window.__cls += e.value))).observe({ type: 'layout-shift' });
        window.__studio.shown = [];
      });
      const recs = await burst({ board: t.dir, ids: held, secs: 2, mode: 'atomic', pool: t.pool });
      let shown = {};
      for (let i = 0; i < 100; i++) {
        shown = await page.evaluate((ids) => Object.fromEntries(window.__studio.shown.filter((s) => ids.includes(s.frame)).map((s) => [s.frame, s.t])), held);
        if (Object.keys(shown).length === 20) break;
        await sleep(100);
      }
      await sleep(500);
      const mv = moved(before, await boxes(page));
      const lat = recs.map((x) => (shown[x.frame] ?? Infinity) - x.done);
      r.burst = { shown: Object.keys(shown).length, maxMs: Math.round(Math.max(...lat)), cls: await page.evaluate(() => window.__cls), movedPx: mv.px, boxes: mv.n };
    }
    return r;
  } finally {
    await b.close();
  }
}

out.virtual = await run('virtual');
console.log('virtual', JSON.stringify(out.virtual));
out.novirtual = await run('novirtual');
console.log('novirtual', JSON.stringify(out.novirtual));
out.serverAfterMB = Math.round(srv.rss() / 1e6);
await srv.stop();

const v = out.virtual;
check('1000 slots: pictures in the page stay under 150 while scrolling the whole board', v.maxImgsWhileScrolling < 150, `max ${v.maxImgsWhileScrolling} (without virtualizing: ${out.novirtual.maxImgsWhileScrolling})`);
check('smooth scroll: average frame under 20 ms, few frames over 34 ms', v.scroll.avgFrameMs < 20 && v.scroll.over34ms <= v.scroll.frames * 0.05, `${v.scroll.avgFrameMs} ms average, ${v.scroll.over34ms} of ${v.scroll.frames} frames over 34 ms, worst ${v.scroll.worstMs} ms`);
check('the test Chrome uses less memory than with every row rendered, at load and after scrolling all 1000', v.afterScroll.chromeMB < out.novirtual.afterScroll.chromeMB && v.atLoad.chromeMB < out.novirtual.atLoad.chromeMB, `virtualized ${v.atLoad.chromeMB} -> ${v.afterScroll.chromeMB} MB; everything rendered ${out.novirtual.atLoad.chromeMB} -> ${out.novirtual.afterScroll.chromeMB} MB`);
check('burst of 20 on the 1000 board: all shown under 2 s, CLS 0, nothing moved', v.burst.shown === 20 && v.burst.maxMs < 2000 && v.burst.cls === 0 && v.burst.movedPx < 0.5, JSON.stringify(v.burst));
check('server RAM with 1000 frames', out.serverAfterMB < 200, `${out.ingest.serverMB} MB after ingest, ${out.serverAfterMB} MB at the end`);
out.results = results;
fs.writeFileSync(path.join(STUDIO, 'fixtures', 'results-big.json'), JSON.stringify(out, null, 1));
const failed = results.filter((r) => !r.ok);
console.log(`\n${results.length - failed.length} of ${results.length} passed`);
process.exit(failed.length ? 1 : 0);
