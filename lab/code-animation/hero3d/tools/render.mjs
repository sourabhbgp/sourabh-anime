// Renders the anim clip frame by frame through window.__seek (never in real time), then encodes with ffmpeg.
// Usage: [CLIP=hands] node tools/render.mjs [smooth|twos ...]   default clip anim, both modes, one after the other in ONE Chrome.
//        FRAMES=120,132,148 node tools/render.mjs smooth   only those frames (PNG, no mp4), for checks
// Writes shots/anim-frames/<mode>/f0000.png, shots/anim-smooth.mp4, shots/anim-twos.mp4 (1080x1920, 24 fps).
// The anime-walk shot: CLIP=animewalk [OUT=animewalk-final] node tools/render.mjs smooth   1920x1080, 24 fps, the live
//   ?shot=anime-walk as it is. The page holds its own drawings (twos) and camera, so `twos` is refused for it.
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const clipName = process.env.CLIP || 'anim';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const modes = process.argv.slice(2).length ? process.argv.slice(2) : ['smooth', 'twos'];
const isShot = clipName === 'animewalk'; // landscape film shot, src/shot/
const [W, H] = isShot ? [1920, 1080] : [1080, 1920];
if (isShot && modes.includes('twos')) { console.log('animewalk times its own drawings: run it with `smooth` only'); process.exit(1); }
const only = process.env.FRAMES ? process.env.FRAMES.split(',').map(Number) : null;

const browser = await puppeteer.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: 'new',
  protocolTimeout: 600000,
  args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'],
});
const page = await browser.newPage();
await page.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
const errors = [];
page.on('console', (m) => { if (m.type() === 'error' && m.text().trim()) errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e)));

for (const mode of modes) {
  const dir = path.join(root, `shots/${clipName}-frames`, mode);
  if (!only) fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  await page.goto(`http://127.0.0.1:5181/?${isShot ? 'shot=anime-walk' : `view=${clipName}`}&snap=1${mode === "twos" ? "&twos=1" : ""}${process.env.ANIM_QUERY || ""}`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 40000 }).catch((e) => { console.log('NOT READY', errors.join('\n')); throw e; });
  const clip = await page.evaluate('window.__clip');
  console.log(mode, JSON.stringify(clip));
  const size = await page.evaluate('[document.getElementById("c").width, document.getElementById("c").height]');
  if (size[0] !== W || size[1] !== H) throw new Error(`canvas is ${size.join('x')}, expected ${W}x${H}`);
  const list = only || Array.from({ length: clip.frames }, (_, i) => i);
  const started = Date.now();
  let prevShown = -1, prevFile = null;
  for (const f of list) {
    const file = path.join(dir, `f${String(f).padStart(4, '0')}.png`);
    const shown = mode === 'twos' ? f - (f % 2) : f;
    if (shown === prevShown) { fs.copyFileSync(prevFile, file); continue; } // a held drawing
    const b64 = await page.evaluate((t) => {
      window.__seek(t);
      return document.getElementById('c').toDataURL('image/png').split(',')[1];
    }, (f + 0.01) / clip.fps); // a hair inside the frame, so float rounding never lands on the frame before
    fs.writeFileSync(file, Buffer.from(b64, 'base64'));
    prevShown = shown; prevFile = file;
    if (f % 48 === 0) console.log(mode, 'frame', f, `${((Date.now() - started) / 1000).toFixed(0)} s`);
  }
  if (only) continue;
  const out = path.join(root, `shots/${process.env.OUT || `${clipName}-${mode}`}.mp4`);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(clip.fps), '-start_number', '0', '-i', path.join(dir, 'f%04d.png'),
    // sRGB PNGs to BT.709 limited range, tagged, so players show the colours the page shows
    '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
    '-r', String(clip.fps), '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]);
  console.log('wrote', out);
}
await browser.close();
if (errors.length) { console.log('PAGE ERRORS:\n' + errors.join('\n')); process.exitCode = 1; }
