// Prints what a BVH clip looks like in our axes at a calm moment, and at its T pose: left must be +x, thumb forward when hanging.
import { tracksFromBVH, calibrate, solveSide } from './retarget.mjs';
import { readBVH } from './bvh.mjs';
const id = process.argv[2] || '18_08', t = +(process.argv[3] || 4);
const b = readBVH(`data/cmu/${id}.bvh`);
for (const n of ['LeftArm', 'LeftForeArm', 'LeftHand', 'LeftFingerBase', 'LeftHandIndex1', 'LThumb', 'RightArm', 'Head']) console.log(n, b.joints[b.byName[n]].offset.map((v) => +v.toFixed(2)));
const tr = tracksFromBVH(`data/cmu/${id}.bvh`);
const f = tr[Math.round(t * 24)], r = (v) => v.toArray().map((x) => +x.toFixed(2));
for (const k of ['L', 'R']) console.log(k, 'dU', r(f[k].dU), 'dF', r(f[k].dF), 'f', r(f[k].f), 'thumb', r(f[k].a));
console.log('spine', f.spine.map((x) => +x.toFixed(1)), 'head', f.head.map((x) => +x.toFixed(1)));
for (const k of ['L', 'R']) {
  const C = calibrate(tr, k), s = solveSide(tr, k, C), p = s[Math.round(t * 24)];
  console.log(k, 'calib deg', (2 * Math.acos(C.C.w) * 57.3).toFixed(1), 'theta', (p.theta * 57.3).toFixed(1), 'twist', (p.twist * 57.3).toFixed(1), 'wrist deg', (2 * Math.acos(Math.min(1, Math.abs(p.wrist.w))) * 57.3).toFixed(1));
}
