#!/usr/bin/env node
// Picks a walk clip: speed, cycle, stride against leg length, bob, side sway, straightness, in real units of the performer's leg.
//   node tools/mocap/walk-survey.mjs 07_01 08_01 ...
import * as THREE from 'three';
import { readBVH, fk } from './bvh.mjs';

for (const id of process.argv.slice(2)) {
  const b = readBVH(`data/cmu/${id}.bvh`);
  const j = (n) => b.byName[n];
  const step = 4, P = [];
  for (let f = 0; f < b.n; f += step) { const { P: p } = fk(b, f); P.push({ hip: p[j('Hips')], la: p[j('LeftFoot')], ra: p[j('RightFoot')], lt: p[j('LeftToeBase')], lu: p[j('LeftUpLeg')], ll: p[j('LeftLeg')] }); }
  const leg = P[0].lu.distanceTo(P[0].ll) + P[0].ll.distanceTo(P[0].la);
  const dt = b.dt * step, n = P.length;
  const lo = Math.floor(n * 0.15), hi = Math.floor(n * 0.85);
  const d = P[hi].hip.clone().sub(P[lo].hip); d.y = 0;
  const dur = (hi - lo) * dt, v = d.length() / dur, dir = d.clone().normalize(), side = new THREE.Vector3(dir.z, 0, -dir.x);
  // heel strikes of the left foot: minima of its forward speed after moving fast
  const fz = P.map((p) => p.la.dot ? p.la.dot(dir) : 0);
  const speed = fz.map((z, i) => (i ? (z - fz[i - 1]) / dt : 0));
  const strikes = [];
  for (let i = 2; i < n; i++) if (speed[i] < 0.3 * v && speed[i - 1] >= 0.3 * v) strikes.push(i * dt);
  const cyc = strikes.slice(1).map((t, i) => t - strikes[i]);
  const hy = P.slice(lo, hi).map((p) => p.hip.y), bob = Math.max(...hy) - Math.min(...hy);
  const sw = P.slice(lo, hi).map((p, i) => p.hip.dot(side) - P[lo].hip.dot(side) - 0);
  const swing = Math.max(...sw) - Math.min(...sw);
  const T = cyc.length ? cyc.reduce((a, c) => a + c, 0) / cyc.length : 0;
  console.log(id.padEnd(7), 'dur', (b.n * b.dt).toFixed(1), 'v', (v / leg).toFixed(2), 'legs/s', 'strikes', strikes.length, 'cycle', T.toFixed(2), 's', 'stride', (v * T / leg).toFixed(2), 'legs', 'bob', (bob / leg * 100).toFixed(1), '%', 'side', (swing / leg * 100).toFixed(1), '%', 'cycles', cyc.map((c) => c.toFixed(2)).join(' '));
}
