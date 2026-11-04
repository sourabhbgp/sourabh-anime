// The walk view's contract in one Chrome: same t, same pixels in any order, smooth and twos; loop closes; live controls; other views still load.
import puppeteer from 'puppeteer-core';
import crypto from 'node:crypto';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 300000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
const errs = [];
page.on('pageerror', (e) => errs.push(String(e)));
for (const q of ['&angle=side', '&angle=front&twos=1']) {
  await page.goto(`http://127.0.0.1:5181/?view=walk&snap=1${q}`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('!!window.__seek', { timeout: 60000 });
  const hash = async (t) => crypto.createHash('md5').update(await page.evaluate((x) => { window.__seek(x); return document.getElementById('c').toDataURL('image/png'); }, t)).digest('hex');
  const ts = [0, 0.5, 1.25, 3, 5.5, 8.25, 9], a = {};
  for (const t of ts) a[t] = await hash(t);
  let bad = 0;
  for (let i = 0; i < 21; i++) { const t = ts[(i * 5 + 3) % ts.length]; if ((await hash(t)) !== a[t]) bad++; }
  const c = await page.evaluate('window.__clip');
  console.log(`walk${q}: out of order mismatches ${bad}, distinct ${new Set(Object.values(a)).size}/${ts.length}, clip ${c.dur.toFixed(2)} s, ${c.frames} frames, cloth ${await page.evaluate('window.__clothHits ? window.__clothHits() : "?"')}`);
}
await page.goto('http://127.0.0.1:5181/?view=walk&angle=side', { waitUntil: 'networkidle0' });
await page.waitForFunction('!!window.__seek', { timeout: 60000 });
await new Promise((r) => setTimeout(r, 1200));
console.log('live', JSON.stringify(await page.evaluate(() => ({ sc: document.getElementById('sc').value, btn: document.getElementById('pp').textContent, links: [...document.querySelectorAll('#animui a')].map((x) => x.textContent).join(' | ') }))));
for (const v of ['hands', 'mocap', 'anim', 'front']) {
  await page.goto(`http://127.0.0.1:5181/?view=${v}&snap=1`, { waitUntil: 'networkidle0' });
  await new Promise((r) => setTimeout(r, 300));
  console.log(v, 'loads', await page.evaluate('!!window.__ready'));
}
await browser.close();
console.log(errs.length ? 'ERRORS ' + errs.join('\n') : 'no page errors');
