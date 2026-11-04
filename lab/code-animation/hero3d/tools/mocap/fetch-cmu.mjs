#!/usr/bin/env node
// Downloads the CMU clips we use (BVH conversion by Bruce Hahne, mirrored at github.com/sfd158/cmu-mocap) into data/cmu/.
// Licence text and per-clip credit: notes/mocap.md. Files stay out of git (data/.gitignore).
//   node tools/mocap/fetch-cmu.mjs [18_08 80_14 ...]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const OUT = path.join(path.dirname(fileURLToPath(import.meta.url)), '../../data/cmu');
const BASE = 'https://raw.githubusercontent.com/sfd158/cmu-mocap/HEAD/data';
const DEFAULT = ['13_26', '13_27', '13_28', '14_24', '14_25', '14_26', '18_08', '19_08', '18_10', '19_10', '80_14', '80_48', '74_12', '77_02', '77_01', '111_25', '113_16', '111_28', '111_37', '113_27', '13_14', '79_70', '79_36'];
const ids = process.argv.length > 2 ? process.argv.slice(2) : DEFAULT;
fs.mkdirSync(OUT, { recursive: true });
for (const id of ids) {
  const file = path.join(OUT, id + '.bvh');
  if (fs.existsSync(file)) continue;
  const sub = id.split('_')[0].padStart(3, '0');
  const r = await fetch(`${BASE}/${sub}/${id}.bvh`);
  if (!r.ok) { console.log(id, 'HTTP', r.status); continue; }
  fs.writeFileSync(file, Buffer.from(await r.arrayBuffer()));
  console.log(id, fs.statSync(file).size);
}
