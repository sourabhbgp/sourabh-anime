// Node only: the leg table against leg-spec. Knee flex per frame by the law of cosines, reach, seam, biggest changes.
import fs from 'node:fs';
import * as THREE from 'three';
import { ANCHORS } from '../../src/spec.js';
const d = JSON.parse(fs.readFileSync('src/walk/walk.json')), N = d.N;
const V = (a) => new THREE.Vector3(...a);
const a = V(ANCHORS.hipL).distanceTo(V(ANCHORS.kneeL)), b = V(ANCHORS.kneeL).distanceTo(V(ANCHORS.ankleL));
const hipOff = { L: V(ANCHORS.hipL).sub(V(ANCHORS.hip)), R: V(ANCHORS.hipR).sub(V(ANCHORS.hip)) };
for (const k of ['L', 'R']) {
  const knee = [], reach = [], ax = [];
  for (let i = 0; i < N; i++) {
    const p = d.pelvis[i], q = new THREE.Quaternion(p[3], p[4], p[5], p[6]);
    const H = hipOff[k].clone().applyQuaternion(q).add(V(p.slice(0, 3)));
    const A = V(d.legs[k][i].slice(0, 3)), dist = H.distanceTo(A), dd = Math.min(dist, 0.999 * (a + b));
    reach.push(dist / (a + b));
    knee.push(180 - Math.acos((a * a + b * b - dd * dd) / (2 * a * b)) * 57.3);
    ax.push(A);
  }
  const jump = knee.map((x, i) => Math.abs(x - knee[(i + N - 1) % N]));
  const d2 = knee.map((x, i) => Math.abs(x - 2 * knee[(i + N - 1) % N] + knee[(i + N - 2) % N]));
  const st = d.legs[k].map((r) => r[6]);
  console.log(k, 'knee', knee.map((x) => x.toFixed(0)).join(' '));
  console.log('  stance', st.join(''), '\n  max reach', Math.max(...reach).toFixed(3), 'frames at the clamp', reach.filter((r) => r > 0.999).length, '| knee step max', Math.max(...jump).toFixed(1), 'deg | knee second diff max', Math.max(...d2).toFixed(1), '| ankle top', Math.max(...ax.map((v) => v.y)).toFixed(3), 'm');
  // the worst frame to frame ankle jump in swing, against the fastest in the cycle; seam is frame N-1 to 0
  const stepA = ax.map((v, i) => v.distanceTo(ax[(i + N - 1) % N]) * 100);
  console.log('  ankle step cm: max', Math.max(...stepA).toFixed(1), 'seam', stepA[0].toFixed(1), '| neighbours', stepA[N - 1].toFixed(1), stepA[1].toFixed(1));
}
const seam = (T, c) => Math.abs(T[0][c] - T[N - 1][c]);
console.log('pelvis seam cm', [0, 1, 2].map((c) => (seam(d.pelvis, c) * 100).toFixed(2)).join(' '), '| body seam deg', [0, 1, 2, 3, 4, 5].map((c) => seam(d.body, c).toFixed(2)).join(' '));
for (const k of ['L', 'R']) console.log(k, 'arm seam theta deg', (seam(d.arms[k], 4) * 57.3).toFixed(2), 'twist', (seam(d.arms[k], 5) * 57.3).toFixed(2));
const dy = d.pelvis.map((r) => r[1] * 100), dxs = d.pelvis.map((r) => r[0] * 100);
console.log('hip height cm', dy.map((x) => x.toFixed(1)).join(' '));
console.log('bob', (Math.max(...dy) - Math.min(...dy)).toFixed(1), 'cm, sway', (Math.max(...dxs) - Math.min(...dxs)).toFixed(1), 'cm, yaw deg', Math.max(...d.body.map((r) => Math.abs(r[3]))).toFixed(1), 'spine yaw deg', Math.max(...d.body.map((r) => Math.abs(r[0]))).toFixed(1));
