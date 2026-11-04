#!/usr/bin/env node
// One sheet per BVH clip, on the real hero, a frame every `step` seconds: node tools/mocap/preview-sheet.mjs 0.75 13_27 80_14 ...
// Writes shots/mocap-sheet-<id>.png. One Chrome at a time (runs one render after the other).
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import { readBVH } from './bvh.mjs';

const [step, ...ids] = process.argv.slice(2);
for (const arg of ids) {
  const [id, a, b] = arg.split(':');
  const bv = readBVH(`data/cmu/${id}.bvh`);
  const dur = bv.n * bv.dt, from = +(a ?? 0), to = +(b ?? dur);
  spawnSync('node', ['tools/mocap/assemble.mjs', '--preview', id, '--from', String(from), '--to', String(to)], { stdio: 'ignore' });
  const fr = [];
  for (let t = 0; t < to - from - 0.05; t += +step) fr.push(Math.round(t * 24));
  fs.rmSync('shots/mocap-frames/smooth', { recursive: true, force: true });
  spawnSync('node', ['tools/render.mjs', 'smooth'], { env: { ...process.env, CLIP: 'mocap', ANIM_QUERY: '&take=_preview', FRAMES: fr.join(',') }, stdio: 'ignore' });
  spawnSync('python3', ['tools/strip.py', `shots/mocap-sheet-${id}.png`, 'smooth', fr.join(','), 'clip=mocap', 'h=250', 'cols=12', 'crop=60,260,1020,1500'], { stdio: 'inherit' });
}
