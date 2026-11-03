// Screenshots of named views from the running dev server (npm run dev, port 5181).
// Usage: node tools/snap.mjs [view ...]   default: front q34 side back face faceq34
// Writes shots/<view>.png (1080x1920) and shots/<view>-phone.png (360x640, phone viewing size).
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';

const views = process.argv.slice(2).length ? process.argv.slice(2) : ['front', 'q34', 'side', 'back', 'face', 'faceq34'];
const out = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../shots');
fs.mkdirSync(out, { recursive: true });

const browser = await puppeteer.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: 'new',
  args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'],
});
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
const errors = [];
page.on('console', (m) => { if (m.type() === 'error' && m.text().trim()) errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e)));
for (const v of views) {
  await page.goto(`http://127.0.0.1:5181/?view=${v}&snap=1`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('window.__ready === true', { timeout: 15000 });
  await new Promise((r) => setTimeout(r, 400));
  const el = await page.$('#c');
  const file = path.join(out, `${process.env.SNAP_PREFIX || ''}${v.replace(/[&=]/g, "_")}.png`);
  await el.screenshot({ path: file });
  console.log('wrote', file);
}
await browser.close();
if (errors.length) { console.log('PAGE ERRORS:\n' + errors.join('\n')); process.exitCode = 1; }
