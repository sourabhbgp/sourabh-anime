// Same frame, reached from different frames, must give the same pixels (cloth is baked, no state at seek time).
// Also reports how many frames of each clip the table recognised. Usage: node tools/cloth-determinism.mjs
import puppeteer from 'puppeteer-core';
import crypto from 'node:crypto';

const browser = await puppeteer.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: 'new', protocolTimeout: 300000,
  args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'],
});
const page = await browser.newPage();
await page.setViewport({ width: 540, height: 960 });
const errs = [];
page.on('pageerror', (e) => errs.push(String(e)));
for (const clip of ['mocap', 'hands', 'anim']) {
  await page.goto(`http://127.0.0.1:5181/?view=${clip}&snap=1`, { waitUntil: 'networkidle0', timeout: 120000 });
  await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 60000 });
  const fps = (await page.evaluate('window.__clip')).fps, frames = (await page.evaluate('window.__clip')).frames;
  const shot = async (f) => crypto.createHash('md5').update(await page.evaluate((t) => { window.__seek(t); return document.getElementById('c').toDataURL('image/png'); }, f / fps)).digest('hex');
  let bad = 0;
  for (const f of [40, 137, 222, 300]) {
    if (f >= frames) continue;
    const a = await shot(f); await shot((f + 90) % frames); const b = await shot(f); await shot((f + 3) % frames); const c = await shot(f);
    if (a !== b || a !== c) bad++;
  }
  const hit = await page.evaluate(() => window.__clothHits?.());
  console.log(clip, 'frames', frames, 'order mismatches', bad, 'table', hit ?? 'none');
}
console.log('page errors', errs.length, errs.slice(0, 3));
await browser.close();
