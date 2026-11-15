#!/usr/bin/env node
// Overwrites K frames that already exist with a new picture (a redraw), the way drawers do.
//   node studio/tools/redraw.mjs --board <dir> --k 5 --mode atomic|cp|chunks [--ids S1-01a,S1-02b] [--note "eyes only"]
// --note writes the optional frames/<id>.json sidecar BEFORE the png (contract).
import fs from 'node:fs';
import path from 'node:path';
import { arg, makePicture, slotsOf, sleep, writeFrame } from './lib.mjs';

export async function redraw({ board, k = 5, mode = 'atomic', ids = null, note = null, by = 'fixer', gapMs = 150, onDone = null }) {
  const framesDir = path.join(board, 'frames');
  const { ids: slots, aspect } = slotsOf(board);
  const size = String(aspect) === '16:9' ? [1280, 720] : [720, 1280];
  const have = ids || slots.filter((id) => fs.existsSync(path.join(framesDir, `${id}.png`))).slice(0, k);
  const out = [];
  for (const id of have) {
    const v = 2 + Math.floor(Math.random() * 1000); // a picture that differs from any earlier one
    const buf = await makePicture(id, v, size);
    if (note) fs.writeFileSync(path.join(framesDir, `${id}.json`), JSON.stringify({ by, note, source: 'redraw.mjs' }));
    const done = await writeFrame(framesDir, id, buf, mode);
    const rec = { frame: id, done, mode };
    out.push(rec);
    onDone?.(rec);
    await sleep(gapMs);
  }
  return out;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const ids = arg('ids') ? arg('ids').split(',') : null;
  const recs = await redraw({ board: arg('board'), k: Number(arg('k', 5)), mode: arg('mode', 'atomic'), ids, note: arg('note', null) });
  for (const r of recs) console.log(JSON.stringify(r));
}
