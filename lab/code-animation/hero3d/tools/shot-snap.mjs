// Stills of the anime-walk shot from the running dev server.
//   node tools/shot-snap.mjs <outPrefix> <frame,frame,...> [extra query, e.g. "&raw=1"]
// Writes shots/anime-walk/work/<outPrefix>-f<frame>.png (1080x1920).
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';
const [prefix = 'snap', frames = '0', extra = ''] = process.argv.slice(2);
const out = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../shots/anime-walk/work');
fs.mkdirSync(out, { recursive: true });
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
const errors = [];
page.on('console', (m) => { if (m.type() === 'error' && m.text().trim()) errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e)));
await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1${extra}`, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 40000 }).catch((e) => { console.log('NOT READY', errors.join('\n')); throw e; });
for (const f of frames.split(',').map(Number)) {
  const b64 = await page.evaluate((t) => { window.__seek(t); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, (f + 0.01) / 24);
  const file = path.join(out, `${prefix}-f${String(f).padStart(3, '0')}.png`);
  fs.writeFileSync(file, Buffer.from(b64, 'base64'));
  console.log('wrote', file);
}
await browser.close();
if (errors.length) { console.log('PAGE ERRORS:\n' + errors.join('\n')); process.exitCode = 1; }
