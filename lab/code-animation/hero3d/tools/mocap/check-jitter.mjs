#!/usr/bin/env node
// High-frequency motion per bone on a baked clip. node tools/mocap/check-jitter.mjs [file.json]
// step  = RMS rotation per frame, degrees (real motion is in here too)
// d2    = RMS and worst second difference of the rotation vector, degrees per frame^2 (buzz: changes of velocity)
// hf    = RMS residual above 5 Hz: the bone against its own zero-phase 5 Hz low-pass, degrees (what the eye sees as vibration)
// quiet = hf in the frames where that bone is hardly travelling (speed under 1.5 degrees per frame); vibration on a still bone shows most
import fs from 'node:fs';
import * as THREE from 'three';
import { lowpass } from './filters.mjs';

const d = JSON.parse(fs.readFileSync(process.argv[2] || 'src/mocap/clips/assembled.json'));
const fps = d.fps, R = 180 / Math.PI;
const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0);
const e = (x, y, z) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x / R, y / R, z / R, 'YXZ'));
const qa = (r, i) => new THREE.Quaternion(r[i], r[i + 1], r[i + 2], r[i + 3]);

// joints as the rig sees them (rig.js applyBody, armRig.apply)
const series = {};
const B = d.raw.body;
series['spine+chest'] = B.map((b) => e(b[1], b[0], b[2]));
series.neck = B.map((b) => e((b[4] - b[1]) * 0.4, 0, (b[5] - b[2]) * 0.4));
series.head = B.map((b) => e(b[4], b[3], b[5]));
for (const k of ['L', 'R']) {
  const T = d.raw[k];
  series['shoulder+upperArm ' + k] = T.map((r) => qa(r, 0));
  series['forearm ' + k] = T.map((r) => new THREE.Quaternion().setFromAxisAngle(X, -r[4]).multiply(new THREE.Quaternion().setFromAxisAngle(Y, r[5])));
  series['hand ' + k] = T.map((r) => qa(r, 6));
}

function rotvec(a, b) { // a to b, as a vector in degrees
  const q = a.clone().invert().multiply(b);
  if (q.w < 0) q.set(-q.x, -q.y, -q.z, -q.w);
  const s = Math.hypot(q.x, q.y, q.z), ang = 2 * Math.atan2(s, q.w) * R;
  return s < 1e-9 ? [0, 0, 0] : [q.x / s * ang, q.y / s * ang, q.z / s * ang];
}
const rms = (a) => Math.sqrt(a.reduce((s, v) => s + v * v, 0) / Math.max(1, a.length));
const out = {};
for (const [name, Q] of Object.entries(series)) {
  const w = Q.map((q, i) => (i ? rotvec(Q[i - 1], q) : [0, 0, 0]));
  const sp = w.map((v) => Math.hypot(...v));
  const d2 = w.map((v, i) => (i ? Math.hypot(v[0] - w[i - 1][0], v[1] - w[i - 1][1], v[2] - w[i - 1][2]) : 0));
  // residual above 5 Hz, in the frame of the middle pose
  const ref = Q[Q.length >> 1], rv = Q.map((q) => rotvec(ref, q));
  const res = rv.map(() => 0);
  for (const c of [0, 1, 2]) { const x = rv.map((v) => v[c]), l = lowpass(x, 5, fps); x.forEach((v, i) => { res[i] += (v - l[i]) ** 2; }); }
  const hf = res.map(Math.sqrt);
  const quiet = hf.filter((_, i) => sp[i] < 1.5);
  out[name] = { step: rms(sp), peak: Math.max(...sp), d2: rms(d2), d2max: Math.max(...d2), d2at: d2.indexOf(Math.max(...d2)), hf: rms(hf), quiet: rms(quiet) };
}
console.log('bone'.padEnd(22), 'step'.padStart(6), 'peak'.padStart(6), 'd2'.padStart(6), 'd2max'.padStart(7), 'at'.padStart(5), 'hf'.padStart(6), 'quiet'.padStart(6));
for (const [n, v] of Object.entries(out)) console.log(n.padEnd(22), v.step.toFixed(2).padStart(6), v.peak.toFixed(1).padStart(6), v.d2.toFixed(3).padStart(6), v.d2max.toFixed(2).padStart(7), String(v.d2at).padStart(5), v.hf.toFixed(3).padStart(6), v.quiet.toFixed(3).padStart(6));
if (process.argv[3]) fs.writeFileSync(process.argv[3], JSON.stringify(out));
