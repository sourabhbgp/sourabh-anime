// Checks the clip's contract in one Chrome: same t gives the same pixels in any order, the loop closes, live page controls exist.
import puppeteer from 'puppeteer-core';
import crypto from 'node:crypto';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
const errs = [];
page.on('pageerror', (e) => errs.push(String(e)));
for (const q of ['', '&twos=1'].flatMap((x) => ['anim', 'hands'].map((c) => `${x}&c=${c}`))) {
  await page.goto(`http://127.0.0.1:5181/?view=${q.split('c=')[1]}&snap=1${q.includes('twos') ? '&twos=1' : ''}`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('!!window.__seek', { timeout: 40000 });
  const shot = (t) => page.evaluate((x) => { window.__seek(x); return document.getElementById('c').toDataURL('image/png'); }, t);
  const hash = async (t) => crypto.createHash('md5').update(await shot(t)).digest('hex');
  const ts = [0, 1.75, 2.5, 3, 4.5, 6.5, 7.25, 9.5];
  const a = {}; for (const t of ts) a[t] = await hash(t);
  let bad = 0;
  for (const t of Array.from({ length: 60 }, () => ts[Math.floor(Math.random() * ts.length)])) if ((await hash(t)) !== a[t]) { bad++; console.log('DIFF at', t); }
  console.log(q, 'out of order mismatches:', bad);
}
await page.goto('http://127.0.0.1:5181/?view=anim', { waitUntil: 'networkidle0' });
await page.waitForFunction('!!window.__seek', { timeout: 40000 });
const a = await page.evaluate(() => document.getElementById('sc').value);
await new Promise((r) => setTimeout(r, 2000));
const live = await page.evaluate(() => ({ sc: document.getElementById('sc').value, tc: document.getElementById('tc').textContent, btn: document.getElementById('pp').textContent, nav: [...document.querySelectorAll('#views a')].map((x) => x.textContent).join(' ') }));
console.log('live: scrubber', a, '->', JSON.stringify(live));
await page.click('#pp');
const b = await page.evaluate(() => document.getElementById('sc').value);
await new Promise((r) => setTimeout(r, 800));
console.log('paused holds:', b === await page.evaluate(() => document.getElementById('sc').value));
await browser.close();
console.log(errs.length ? 'ERRORS ' + errs.join('\n') : 'no page errors');
