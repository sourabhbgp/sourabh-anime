// Writes the plate layout guide: shots/anime-walk/work/plate-guide.png
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';
const out = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../shots/anime-walk/work');
fs.mkdirSync(out, { recursive: true });
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1400, height: 1400 });
await page.goto('http://127.0.0.1:5181/?shot=anime-walk&snap=1&layout=1', { waitUntil: 'networkidle0' });
await page.waitForFunction('window.__ready === true', { timeout: 40000 });
const url = await page.evaluate(() => window.__shot.plateGuide());
fs.writeFileSync(path.join(out, 'plate-guide.png'), Buffer.from(url.split(',')[1], 'base64'));
console.log('wrote plate-guide.png');
await browser.close();
