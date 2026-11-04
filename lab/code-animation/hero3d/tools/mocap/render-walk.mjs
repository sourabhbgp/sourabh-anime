#!/usr/bin/env node
// shots/walk-side.mp4, walk-q34.mp4, walk-front.mp4, one render after the other (one Chrome at a time). Add "twos" for walk-<angle>-twos.mp4.
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
const twos = process.argv.includes('twos');
for (const a of ['side', 'q34', 'front']) {
  const mode = twos ? 'twos' : 'smooth';
  const r = spawnSync('node', ['tools/render.mjs', mode], { env: { ...process.env, CLIP: 'walk', ANIM_QUERY: `&angle=${a}` }, encoding: 'utf8' });
  if (!/wrote/.test(r.stdout)) { console.log(r.stdout.slice(-400), r.stderr.slice(-400)); process.exit(1); }
  fs.renameSync(`shots/walk-${mode}.mp4`, `shots/walk-${a}${twos ? '-twos' : ''}.mp4`);
  fs.rmSync(`shots/walk-frames/${a}`, { recursive: true, force: true });
  fs.renameSync(`shots/walk-frames/${mode}`, `shots/walk-frames/${a}`);
  console.log('wrote', a);
}
