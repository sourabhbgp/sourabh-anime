// Contact strips of the anime-walk shot: every drawing (not every frame), cropped around him.
//   node tools/shot-strip.mjs <name> ["&timing=twos&plain=1&nofinish=1"] [firstDrawing] [count]
// Writes shots/anime-walk/work/<name>-body.png (whole figure), -feet.png and -hands.png (2x zoom), -hair.png (4x), -hem.png (3x). Labels: frame, sample.
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';
const [name = 'strip', extra = '', first = '0', count = '999'] = process.argv.slice(2);
const out = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../shots/anime-walk/work');
fs.mkdirSync(out, { recursive: true });
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));
await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1${extra}`, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 60000 });
const sheets = await page.evaluate(async (first, count) => {
  const sh = window.__shot, hold = sh.walk.hold, frames = window.__clip.frames, src = document.getElementById('c');
  const D = []; for (let d = first; d < Math.min(first + count, Math.ceil(frames / hold)); d++) D.push(d);
  const kinds = { body: { w: 420, h: 640, cy: 0.9, s: 0.75 }, feet: { w: 300, h: 150, cy: 0.07, s: 2 }, hands: { w: 330, h: 200, cy: 0.86, s: 2 },
    hair: { w: 130, h: 120, cy: 1.63, s: 4 }, hem: { w: 250, h: 190, cy: 0.9, s: 3 } }; // overlap: hair clumps; tee hem, cuffs and shorts hem
  const per = 12, rows = Math.ceil(D.length / per), res = {};
  const cv = {};
  for (const [k, c] of Object.entries(kinds)) { const e = document.createElement('canvas'); e.width = Math.min(per, D.length) * c.w * c.s; e.height = rows * (c.h * c.s + 22); const g = e.getContext('2d'); g.fillStyle = '#222'; g.fillRect(0, 0, e.width, e.height); cv[k] = { e, g, c }; }
  D.forEach((d, n) => {
    const f = d * hold;
    window.__seek((f + 0.01) / 24);
    const dr = sh.drawingAt(f);
    const col = n % per, row = Math.floor(n / per);
    for (const k of Object.keys(kinds)) {
      const { g, c } = cv[k];
      // his place on screen: the ground point under him, and a point at the kind's height
      const x = sh.ground(0, dr.z)[0];
      const a = sh.ground(0, dr.z);
      const pxPerM = Math.abs(a[1] - sh.point(0, 1, dr.z)[1]);
      const cyPx = a[1] - c.cy * pxPerM;
      const dx = col * c.w * c.s, dy = row * (c.h * c.s + 22);
      g.drawImage(src, x - c.w / 2, cyPx - c.h / 2, c.w, c.h, dx, dy + 22, c.w * c.s, c.h * c.s);
      g.fillStyle = '#eaa81a'; g.font = '14px monospace'; g.fillText(`f${f} s${((dr.sample % sh.walk.M) + sh.walk.M) % sh.walk.M} L${sh.stance('L', f)} R${sh.stance('R', f)}`, dx + 4, dy + 15);
    }
  });
  for (const k of Object.keys(kinds)) res[k] = cv[k].e.toDataURL('image/png').split(',')[1];
  return res;
}, +first, +count);
for (const [k, b64] of Object.entries(sheets)) { const file = path.join(out, `${name}-${k}.png`); fs.writeFileSync(file, Buffer.from(b64, 'base64')); console.log('wrote', file); }
await browser.close();
if (errors.length) { console.log('PAGE ERRORS:\n' + errors.join('\n')); process.exitCode = 1; }
