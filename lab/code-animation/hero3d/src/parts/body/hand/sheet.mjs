// Contact sheet of every hand pose. One Chrome, one page load per side, many shots through window.__handLab.
// Usage (from hero3d): node src/parts/body/hand/sheet.mjs [--poses a,b] [--views palm,back,thumb,pinky] [--sides L,R]
// Writes shots/<SNAP_PREFIX or hand->...-<pose>-<L|R>-<view>.png and <prefix>sheet.png (via sheet.py).
import puppeteer from 'puppeteer-core';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1].split(',') : d; };
const poses = arg('poses', ['relaxed', 'open', 'fist', 'point', 'thumbsUp', 'grip', 'holdCup']);
const views = arg('views', ['palm', 'back']);
const sides = arg('sides', ['L', 'R']);
const here = path.dirname(new URL(import.meta.url).pathname);
const out = path.resolve(here, '../../../../shots');
const prefix = process.env.SNAP_PREFIX || 'hand-';

const browser = await puppeteer.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: 'new',
  protocolTimeout: 400000, // the Mac is often busy
  args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'],
});
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
page.on('pageerror', (e) => console.log('PAGE ERROR', String(e)));
for (const s of sides) {
  await page.goto(`http://127.0.0.1:5181/?view=hand${s}&snap=1&handlab=1`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('window.__ready === true && !!window.__handLab', { timeout: 30000 });
  const el = await page.$('#c');
  for (const p of poses) for (const v of views) {
    const [name, amt] = p.split('@'); // fist@0.5 = half way from relaxed
    await page.evaluate((a, b, c) => window.__handLab(a, b, c), name, v, amt ? +amt : 1);
    await new Promise((r) => setTimeout(r, 180));
    await el.screenshot({ path: path.join(out, `${prefix}${p}-${s}-${v}.png`) });
  }
}
await browser.close();
execFileSync('python3', [path.join(here, 'sheet.py'), out, poses.join(','), views.join(','), sides.join(','), prefix], { stdio: 'inherit' });
