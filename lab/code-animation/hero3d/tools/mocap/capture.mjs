#!/usr/bin/env node
// video file -> <work>/raw.json (per frame landmarks with confidence). See notes/mocap.md.
//   node tools/mocap/capture.mjs in.mov --work tools/mocap/work/take1 [--fps 30] [--start 0] [--dur 20] [--debug 15]
// Step 1: ffmpeg makes a constant-rate, all-intra H.264 copy (phones record variable rate and often HEVC; ffmpeg also applies
// rotation). Step 2: one headless Chrome runs page.js over it. Footage is served from a private port, never from Vite's root.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer-core';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.wasm': 'application/wasm', '.mp4': 'video/mp4' };

export async function capture(input, { work, fps = 30, start = 0, dur = 0, debug = 0 }) {
  fs.mkdirSync(work, { recursive: true });
  const video = path.join(work, 'cfr.mp4');
  const clipArgs = [...(start ? ['-ss', String(start)] : []), ...(dur ? ['-t', String(dur)] : [])];
  const ff = spawnSync('ffmpeg', ['-v', 'error', '-y', ...clipArgs, '-i', input, '-an', '-vf', `fps=${fps},scale='if(gt(iw,ih),1280,720)':-2`,
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-g', '1', '-pix_fmt', 'yuv420p', video], { stdio: 'inherit' });
  if (ff.status) throw new Error('ffmpeg failed on ' + input);

  const roots = { '/pkg/': path.join(HERE, 'node_modules/@mediapipe/tasks-vision/'), '/models/': path.join(HERE, 'models/') };
  const server = http.createServer((req, res) => {
    const url = decodeURIComponent(req.url.split('?')[0]);
    let file = null;
    if (url === '/') { res.writeHead(200, { 'content-type': 'text/html' }); return res.end('<video id="v" src="/video.mp4" muted preload="auto"></video><script type="module" src="/page.js"></script>'); }
    if (url === '/page.js') file = path.join(HERE, 'page.js');
    if (url === '/video.mp4') file = video;
    for (const [p, d] of Object.entries(roots)) if (url.startsWith(p) && !url.includes('..')) file = path.join(d, url.slice(p.length));
    if (!file || !fs.existsSync(file)) { res.writeHead(404); return res.end(); }
    const size = fs.statSync(file).size, type = TYPES[path.extname(file)] || 'application/octet-stream';
    const m = /bytes=(\d+)-(\d*)/.exec(req.headers.range || '');
    if (m) {
      const a = +m[1], b = m[2] ? +m[2] : size - 1;
      res.writeHead(206, { 'content-type': type, 'accept-ranges': 'bytes', 'content-range': `bytes ${a}-${b}/${size}`, 'content-length': b - a + 1 });
      return fs.createReadStream(file, { start: a, end: b }).pipe(res);
    }
    res.writeHead(200, { 'content-type': type, 'accept-ranges': 'bytes', 'content-length': size });
    fs.createReadStream(file).pipe(res);
  });
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const port = server.address().port;

  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', protocolTimeout: 0, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
  try {
    const page = await browser.newPage();
    page.on('console', (m) => { const s = m.text(); if (!/^(INFO|W\d{4}|I\d{4})|Created TensorFlow|gl_context|landmark_projection/.test(s)) console.log('  page:', s.slice(0, 200)); });
    page.on('pageerror', (e) => console.log('  page error:', String(e).slice(0, 300)));
    if (debug) {
      fs.mkdirSync(path.join(work, 'dbg'), { recursive: true });
      await page.exposeFunction('__saveShot', (i, b64) => fs.writeFileSync(path.join(work, 'dbg', `f${String(i).padStart(4, '0')}.jpg`), Buffer.from(b64, 'base64')));
    }
    await page.goto(`http://127.0.0.1:${port}/`, { waitUntil: 'load' });
    await page.waitForFunction('window.__pageReady === true', { timeout: 60000 });
    const out = await page.evaluate((o) => window.runCapture(o), { fps, debugEvery: debug });
    out.meta.source = path.basename(input);
    fs.writeFileSync(path.join(work, 'raw.json'), JSON.stringify(out));
    const pose = out.frames.filter((f) => f.pose).length, l = out.frames.filter((f) => f.L).length, r = out.frames.filter((f) => f.R).length;
    console.log(`raw.json: ${out.meta.n} frames, ${out.meta.delegate}, ${out.meta.msPerFrame} ms per frame, pose found ${pose}, left hand ${l}, right hand ${r}`);
    return out;
  } finally {
    await browser.close();
    server.close();
  }
}

export function parseArgs(argv) {
  const pos = [], o = {};
  for (let i = 0; i < argv.length; i++) {
    if (!argv[i].startsWith('--')) { pos.push(argv[i]); continue; }
    const k = argv[i].slice(2), next = argv[i + 1];
    if (next === undefined || next.startsWith('--')) o[k] = true;
    else { o[k] = isNaN(+next) ? next : +next; i++; }
  }
  return { pos, o };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const { pos, o } = parseArgs(process.argv.slice(2));
  if (!pos[0] || !o.work) { console.log('usage: capture.mjs video --work dir [--fps 30] [--start s] [--dur s] [--debug N]'); process.exit(1); }
  await capture(pos[0], o);
}
