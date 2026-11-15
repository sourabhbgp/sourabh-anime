// Shared bits for the test tools: placeholder pictures and the three ways drawers write a file.
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';

export const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function hue(s) {
  let h = 0;
  for (const ch of s) h = (h * 31 + ch.charCodeAt(0)) % 360;
  return h;
}

/** A placeholder picture with the frame id and version on it. Noise keeps the file a realistic size. */
export async function makePicture(id, v = 1, [w, h] = [720, 1280], { noise = true } = {}) {
  const hh = (hue(id) + v * 67) % 360;
  const fs1 = Math.round(Math.min(w, h) / 5);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">
    <rect width="100%" height="100%" fill="hsl(${hh},45%,32%)"/>
    <circle cx="${w * 0.7}" cy="${h * 0.3}" r="${Math.min(w, h) * 0.25}" fill="hsl(${(hh + 40) % 360},55%,55%)"/>
    <text x="50%" y="50%" font-family="Helvetica, Arial, sans-serif" font-size="${fs1}" font-weight="700" fill="white" text-anchor="middle">${id}</text>
    <text x="50%" y="${50 + (fs1 / h) * 110}%" font-family="Helvetica, Arial, sans-serif" font-size="${Math.round(fs1 * 0.6)}" fill="white" text-anchor="middle">v${v}</text>
  </svg>`;
  let img = sharp(Buffer.from(svg));
  if (noise) {
    const raw = Buffer.alloc(Math.round(w / 4) * Math.round(h / 4) * 3);
    for (let i = 0; i < raw.length; i++) raw[i] = (Math.random() * 14) | 0;
    const n = await sharp(raw, { raw: { width: Math.round(w / 4), height: Math.round(h / 4), channels: 3 } }).resize(w, h).png().toBuffer();
    img = sharp(await img.png().toBuffer()).composite([{ input: n, blend: 'add' }]);
  }
  return img.png({ compressionLevel: 6 }).toBuffer();
}

/**
 * Write a picture the way a drawer does.
 *   atomic: BOARD/frames/.<id>.tmp.png then rename (the contract)
 *   cp:     plain copy over the file (truncate + write, as `cp` does)
 *   chunks: open, then write in 64 KB pieces with small pauses (PIL-style slow save)
 *   stall:  half the file, a 400 ms stop, then the rest (Studio must read the half file, refuse it, retry)
 */
export async function writeFrame(framesDir, id, buf, mode = 'atomic') {
  const file = path.join(framesDir, `${id}.png`);
  if (mode === 'atomic') {
    const tmp = path.join(framesDir, `.${id}.tmp.png`);
    fs.writeFileSync(tmp, buf);
    fs.renameSync(tmp, file);
  } else if (mode === 'cp') {
    const src = path.join(framesDir, '..', `.src-${id}-${process.pid}.png`);
    fs.writeFileSync(src, buf);
    fs.copyFileSync(src, file); // what `cp` over an existing file does (no rename)
    fs.unlinkSync(src);
  } else if (mode === 'chunks') {
    const fd = fs.openSync(file, 'w');
    for (let i = 0; i < buf.length; i += 65536) {
      fs.writeSync(fd, buf, i, Math.min(65536, buf.length - i));
      await sleep(15);
    }
    fs.closeSync(fd);
  } else if (mode === 'stall') {
    // A writer that stops half way for 400 ms (longer than Studio's 120 ms settle), then finishes in place.
    const fd = fs.openSync(file, 'w');
    const half = Math.floor(buf.length / 2);
    fs.writeSync(fd, buf, 0, half);
    await sleep(400);
    fs.writeSync(fd, buf, half, buf.length - half);
    fs.closeSync(fd);
  } else throw new Error(`unknown mode ${mode}`);
  return Date.now();
}

/** Slot frame ids of a konte.json, in order, unique. */
export function slotsOf(boardDir) {
  const k = JSON.parse(fs.readFileSync(path.join(boardDir, 'konte.json'), 'utf8'));
  const out = [];
  for (const c of k.cuts) for (const p of c.panels || []) {
    const m = String(p.img || '').match(/^frames\/(.+)\.png$/);
    if (m && !out.includes(m[1])) out.push(m[1]);
  }
  return { ids: out, aspect: k.aspect };
}

export function arg(name, def) {
  const i = process.argv.indexOf(`--${name}`);
  return i > 0 ? process.argv[i + 1] : def;
}
