// Foot sliding measured on the real rig in Chrome: each frame reads the world position of the sole's heel and ball, adds the distance the
// ground has run, and looks at how far the point carrying the weight moves during stance (st 1 heel, 2 flat, 3 ball). Also floor height.
import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 300000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
const errs = [];
page.on('pageerror', (e) => errs.push(String(e)));
await page.goto('http://127.0.0.1:5181/?view=walk&snap=1', { waitUntil: 'networkidle0' });
await page.waitForFunction('!!window.__seek && !!window.__walk', { timeout: 60000 });
const rows = await page.evaluate(() => {
  const w = window.__walk, out = [];
  for (let f = 0; f < w.N; f++) {
    window.__seek(f / w.FPS);
    out.push({ f, L: w.sole('L'), R: w.sole('R') });
  }
  return { rows: out, v: w.v, N: w.N, FPS: w.FPS, table: w.table };
});
const { v, N, FPS, table } = rows;
let worst = 0, worstY = 1;
for (const k of ['L', 'R']) {
  const st = table[k].map((r) => r[6]);
  // start of stance in the cycle, walked forward through the wrap
  const s = st.findIndex((x, i) => x > 0 && st[(i + N - 1) % N] === 0);
  const pts = { heel: [], ball: [] };
  for (let j = 0; j < N; j++) {
    const i = (s + j) % N;
    if (st[i] === 0) break;
    const r = rows.rows[i][k], g = (p) => [p[0], p[1], p[2] + v * (s + j) / FPS];
    if (st[i] <= 2) pts.heel.push(g(r.heel));
    if (st[i] >= 2) pts.ball.push(g(r.ball));
  }
  for (const n of ['heel', 'ball']) {
    const P = pts[n];
    if (P.length < 2) continue;
    const rng = (c) => Math.max(...P.map((p) => p[c])) - Math.min(...P.map((p) => p[c]));
    const y = Math.min(...P.map((p) => p[1])), yM = Math.max(...P.map((p) => p[1]));
    console.log(k, n, `${P.length} frames: slide along ${(rng(2) * 100).toFixed(2)} cm, across ${(rng(0) * 100).toFixed(2)} cm, height ${(y * 100).toFixed(2)} to ${(yM * 100).toFixed(2)} cm`);
    worst = Math.max(worst, rng(2), rng(0)); worstY = Math.min(worstY, y);
  }
}
console.log('worst slide', (worst * 100).toFixed(2), 'cm; lowest pivot', (worstY * 100).toFixed(2), 'cm');
await browser.close();
console.log(errs.length ? 'ERRORS ' + errs.join('\n') : 'no page errors');
