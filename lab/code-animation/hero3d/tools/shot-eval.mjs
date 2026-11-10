// Evaluate an expression on the anime-walk shot page at given frames (checks, numbers).
//   node tools/shot-eval.mjs "<js expression using f>" 0,36,69 ["&extra=1"]
import puppeteer from 'puppeteer-core';
const [expr = 'window.__style', frames = '0', extra = ''] = process.argv.slice(2);
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
page.on('pageerror', (e) => console.log('PAGE ERROR', String(e)));
await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1${extra}`, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 40000 });
for (const f of frames.split(',').map(Number)) {
  const r = await page.evaluate((t, f, e) => { window.__seek(t); return JSON.stringify(new Function('f', 'return (' + e + ')')(f)); }, (f + 0.01) / 24, f, expr);
  console.log(f, r);
}
await browser.close();
