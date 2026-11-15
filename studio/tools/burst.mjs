#!/usr/bin/env node
// Drops N frames into a board in T seconds, the way drawers do.
//   node studio/tools/burst.mjs --board <dir> --n 20 --secs 2 --mode atomic|cp|chunks [--pool <dir>] [--log <file>]
// Takes the board's empty slots in order. Pictures come from --pool (<id>.png) or are made on the fly.
// Prints one JSON line per frame: {"frame":"S1-01a","done":<ms epoch when the write finished>}.
import fs from 'node:fs';
import path from 'node:path';
import { arg, makePicture, slotsOf, sleep, writeFrame } from './lib.mjs';

export async function burst({ board, n = 20, secs = 2, mode = 'atomic', pool = null, ids = null, onDone = null }) {
  const framesDir = path.join(board, 'frames');
  const { ids: slots, aspect } = slotsOf(board);
  const size = String(aspect) === '16:9' ? [1280, 720] : [720, 1280];
  const todo = ids || slots.filter((id) => !fs.existsSync(path.join(framesDir, `${id}.png`))).slice(0, n);
  // Prepare every picture first so the burst itself is only writes.
  const bufs = await Promise.all(todo.map(async (id) => (pool && fs.existsSync(path.join(pool, `${id}.png`)) ? fs.readFileSync(path.join(pool, `${id}.png`)) : makePicture(id, 1, size))));
  const gap = (secs * 1000) / Math.max(1, todo.length);
  const t0 = Date.now();
  const out = [];
  await Promise.all(
    todo.map(async (id, i) => {
      await sleep(Math.max(0, t0 + i * gap - Date.now()));
      const done = await writeFrame(framesDir, id, bufs[i], mode);
      const rec = { frame: id, done, mode };
      out.push(rec);
      onDone?.(rec);
    }),
  );
  return out;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const recs = await burst({ board: arg('board'), n: Number(arg('n', 20)), secs: Number(arg('secs', 2)), mode: arg('mode', 'atomic'), pool: arg('pool', null) });
  const log = arg('log');
  for (const r of recs) console.log(JSON.stringify(r));
  if (log) fs.writeFileSync(log, recs.map((r) => JSON.stringify(r)).join('\n') + '\n');
}
