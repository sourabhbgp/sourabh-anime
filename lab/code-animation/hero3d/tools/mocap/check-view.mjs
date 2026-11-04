// The mocap view's contract in one Chrome: same t, same pixels in any order (smooth, twos, anime); live controls work; hands view still loads.
import puppeteer from 'puppeteer-core';
import crypto from 'node:crypto';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 300000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
const errs = [];
page.on('pageerror', (e) => errs.push(String(e)));
for (const q of ['', '&twos=1', '&anime=1&twos=1']) {
  await page.goto(`http://127.0.0.1:5181/?view=mocap&snap=1${q}`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('!!window.__seek', { timeout: 60000 });
  const hash = async (t) => crypto.createHash('md5').update(await page.evaluate((x) => { window.__seek(x); return document.getElementById('c').toDataURL('image/png'); }, t)).digest('hex');
  const ts = [0, 2, 4.5, 8, 10.5, 14, 17.2], a = {};
  for (const t of ts) a[t] = await hash(t);
  let bad = 0;
  for (let i = 0; i < 24; i++) { const t = ts[(i * 5 + 3) % ts.length]; if ((await hash(t)) !== a[t]) bad++; }
  console.log(`mocap${q}: out of order mismatches ${bad}, distinct frames ${new Set(Object.values(a)).size}/${ts.length}`);
}
await page.goto('http://127.0.0.1:5181/?view=mocap', { waitUntil: 'networkidle0' });
await page.waitForFunction('!!window.__seek', { timeout: 60000 });
await new Promise((r) => setTimeout(r, 1500));
const live = await page.evaluate(() => ({ sc: document.getElementById('sc').value, btn: document.getElementById('pp').textContent, beats: [...document.querySelectorAll('[data-b]')].map((x) => x.textContent).join(' '), twos: [...document.querySelectorAll('#animui a')].map((x) => x.textContent).join(' ') }));
console.log('live', JSON.stringify(live));
await page.click('#pp');
const b = await page.evaluate(() => document.getElementById('sc').value);
await new Promise((r) => setTimeout(r, 700));
console.log('paused holds', b === await page.evaluate(() => document.getElementById('sc').value));
await page.evaluate(() => document.querySelector('[data-b="3"]').click());
await new Promise((r) => setTimeout(r, 200));
console.log('beat button jumps to', await page.evaluate(() => document.getElementById('tc').textContent));
await page.goto('http://127.0.0.1:5181/?view=hands&snap=1', { waitUntil: 'networkidle0' });
await page.waitForFunction('!!window.__seek', { timeout: 60000 });
console.log('hands view loads', await page.evaluate('window.__clip.frames'));
await browser.close();
console.log(errs.length ? 'ERRORS ' + errs.join('\n') : 'no page errors');
