// Prints which frames of the hands clip put an arm inside the arm-lift fade bands (0.45-0.75 and 0.85-1.15 rad).
import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 300000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
await page.goto('http://127.0.0.1:5181/?view=hands&snap=1', { waitUntil: 'networkidle0' });
await page.waitForFunction('!!window.__seek', { timeout: 40000 });
const a = await page.evaluate(() => { const o = []; for (let f = 0; f < window.__clip.frames; f++) { window.__seek(f / 24); o.push(window.__lift()); } return o; });
await browser.close();
for (const [i, k] of [[0, 'L'], [1, 'R']]) {
  const v = a.map((x) => x[i]);
  const runs = []; let s = null;
  v.forEach((x, f) => { const on = x > 0.4; if (on && s === null) s = f; if (!on && s !== null) { runs.push([s, f - 1]); s = null; } });
  console.log(k, 'max', Math.max(...v).toFixed(2), 'runs over 0.4 rad:', runs.map(([p, q]) => `${p}-${q} peak ${Math.max(...v.slice(p, q + 1)).toFixed(2)}`).join(', '));
}
const worst = (i) => Math.max(...a.slice(1).map((x, f) => Math.abs(x[i] - a[f][i])));
console.log('fastest change per frame rad', worst(0).toFixed(3), worst(1).toFixed(3));
