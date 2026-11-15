// Decoding and thumbnails. sharp, two at a time, no cache (keeps the server small).
import sharp from 'sharp';
import fs from 'node:fs';
import path from 'node:path';

sharp.cache(false);
sharp.concurrency(1);

const THUMB_WIDTH = 840;
let running = 0;
const queue = [];

function slot() {
  if (running < 2) {
    running++;
    return Promise.resolve();
  }
  return new Promise((resolve) => queue.push(resolve));
}
function release() {
  const next = queue.shift();
  if (next) next();
  else running--;
}

/**
 * Fully decodes a PNG buffer and makes the board thumbnail. Throws on a broken or half-written file,
 * which is what tells the ingest to wait and try again.
 */
export async function decodeAndThumb(buf) {
  await slot();
  try {
    const img = sharp(buf, { failOn: 'truncated' });
    const meta = await img.metadata();
    const { data } = await img
      .resize({ width: Math.min(THUMB_WIDTH, meta.width || THUMB_WIDTH), withoutEnlargement: true })
      .webp({ quality: 82 })
      .toBuffer({ resolveWithObject: true });
    return { thumb: data, w: meta.width, h: meta.height };
  } finally {
    release();
  }
}

/** Write a file so a reader never sees half of it: tmp then rename. */
export function writeAtomic(file, data) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const tmp = `${file}.${process.pid}.tmp`;
  fs.writeFileSync(tmp, data);
  fs.renameSync(tmp, file);
}
