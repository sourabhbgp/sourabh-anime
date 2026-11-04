#!/usr/bin/env node
// Numbers on a baked clip: fastest joint steps (a pop at a blend shows here), and any bone inside the torso or head volume.
import fs from 'node:fs';
import * as THREE from 'three';
import { LU, LF, S, TORSO, HEAD } from './retarget.mjs';

const d = JSON.parse(fs.readFileSync(`src/mocap/clips/${process.argv[2] || 'assembled'}.json`));
const X = new THREE.Vector3(1, 0, 0), DOWN = new THREE.Vector3(0, -1, 0);
const q = (r, i) => new THREE.Quaternion(r[i], r[i + 1], r[i + 2], r[i + 3]);
for (const k of ['L', 'R']) {
  const T = d.raw[k];
  const step = T.map((r, i) => (i ? q(T[i - 1], 0).angleTo(q(r, 0)) * 57.3 : 0));
  const el = T.map((r, i) => (i ? Math.abs(r[4] - T[i - 1][4]) * 57.3 : 0));
  const tw = T.map((r, i) => (i ? Math.abs(r[5] - T[i - 1][5]) * 57.3 : 0));
  const jerk = step.map((s, i) => (i ? Math.abs(s - step[i - 1]) : 0));
  const top = (a) => { const m = Math.max(...a); return `${m.toFixed(1)} at f${a.indexOf(m)}`; };
  let inT = 0, inH = 0, deep = 0, wristMax = 0;
  const hitT = new Set(), hitH = new Set();
  T.forEach((r, fi) => {
    const Fu = q(r, 0), E = S.clone().add(DOWN.clone().multiplyScalar(-1).multiplyScalar(-LU).applyQuaternion(Fu));
    const Ff = Fu.clone().multiply(new THREE.Quaternion().setFromAxisAngle(X, -r[4]));
    const dF = DOWN.clone().applyQuaternion(Ff);
    for (const s of [0, 0.5, 1, 1.45, 1.8]) {
      const P = E.clone().addScaledVector(dF, s * LF);
      if (P.y > TORSO.y0 && P.y < TORSO.y1) { const rr = Math.hypot(P.x / TORSO.ax, (P.z - TORSO.cz) / TORSO.az); if (rr < 0.97) { inT++; hitT.add(fi); deep = Math.max(deep, 1 - rr); } }
      if (P.distanceTo(HEAD.c) < HEAD.r * 0.97) { inH++; hitH.add(fi); }
    }
    wristMax = Math.max(wristMax, 2 * Math.acos(Math.min(1, Math.abs(r[9]))) * 57.3);
  });
  console.log(k, 'upper arm step deg/frame', top(step), '| elbow', top(el), '| twist', top(tw), '| step change', top(jerk), `| in torso ${inT} (deepest ${(deep * 100).toFixed(0)}%), in head ${inH}, wrist max ${wristMax.toFixed(1)} deg`);
  console.log('  torso frames', [...hitT].join(' '), '\n  head frames', [...hitH].join(' '));
}
