#!/usr/bin/env node
// Stick figures of BVH clips in chest space, to pick segments by eye: node tools/mocap/survey.mjs out.json step_s id id ...
// then python3 tools/mocap/survey.py out.json sheet.png
import fs from 'node:fs';
import * as THREE from 'three';
import { readBVH, fk } from './bvh.mjs';

const [out, step, ...ids] = process.argv.slice(2);
const res = {};
for (const id of ids) {
  const b = readBVH(`data/cmu/${id}.bvh`);
  const J = (n) => b.byName[n];
  const names = ['LeftArm', 'LeftForeArm', 'LeftHand', 'LeftHandIndex1', 'LThumb', 'RightArm', 'RightForeArm', 'RightHand', 'RightHandIndex1', 'RThumb', 'Neck1', 'Head', 'Spine'];
  const rows = [];
  for (let t = 0; t < b.n * b.dt; t += +step) {
    const f = Math.min(b.n - 1, Math.round(t / b.dt));
    const { P, Q } = fk(b, f);
    const c = Q[J('Spine1')].clone().invert(), o = P[J('Spine1')];
    const pts = names.map((n) => P[J(n)].clone().sub(o).applyQuaternion(c).toArray().map((v) => +v.toFixed(2)));
    rows.push({ t: +t.toFixed(2), pts });
  }
  res[id] = { dur: +(b.n * b.dt).toFixed(1), rows };
  console.log(id, res[id].dur, 's');
}
fs.writeFileSync(out, JSON.stringify(res));
