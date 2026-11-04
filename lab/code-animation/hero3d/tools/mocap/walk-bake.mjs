#!/usr/bin/env node
// One real gait cycle from a CMU walk -> src/walk/walk.json. Treadmill: he stays near the origin, the ground runs under him at speed v.
//   node tools/mocap/walk-bake.mjs [clip=35_02]
// Stance feet are not taken from the capture: they are solved from a fixed ground point (heel pivot, flat, ball pivot), so they cannot
// slide. The capture gives timing, foot pitch, the swing path, pelvis, spine, head and arms. Hip height comes from what the legs reach (R15).
import fs from 'node:fs';
import * as THREE from 'three';
import { readBVH, fk } from './bvh.mjs';
import { FPS, tracksFromBVH, calibrate, solveSide } from './retarget.mjs';
import { lowpass, lowpassQuats } from './filters.mjs';
import { ANCHORS } from '../../src/spec.js';
import { footAnkleHeight, TURN_OUT } from '../../src/parts/body/foot.js';
import { BALL, GROUND } from '../../src/parts/body/foot/shape.js';

const id = process.argv[2] || '35_02';
const OPT = { wrap: true };
const V = (a) => new THREE.Vector3(...a);
const LEG = V(ANCHORS.hipL).distanceTo(V(ANCHORS.kneeL)) + V(ANCHORS.kneeL).distanceTo(V(ANCHORS.ankleL));
const HEEL_Z = -0.08;
const FOOT_X = 0.075;       // ankles nearer the centre line than the rest stance: approved image 57 walks almost on one line
const K = { sway: 0.45, pelvisYaw: 0.75, pelvisRoll: 0.6, pelvisPitch: 0.5, spine: 0.8, head: 0.35, bob: 0.85 };
const KZ = 0.85;             // stride against the capture: calm, and upright on his long legs
const BOB_MAX = 0.046;      // metres, top of the hip curve above its lowest point
const REACH = 0.995;        // of full leg length (R16)
const FLAT = { heel: 0.05, ball: 0.1 }; // foot pitch dead zone around flat, radians
const ROLL = [-0.4, 0.85];
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const sstep = (u) => { u = clamp(u, 0, 1); return u * u * (3 - 2 * u); };
const mean = (a) => a.reduce((s, v) => s + v, 0) / a.length;

// ---- source at full rate
const b = readBVH(`data/cmu/${id}.bvh`);
const J = (n) => b.byName[n];
const raw = [];
for (let f = 0; f < b.n; f++) {
  const { P, Q } = fk(b, f);
  raw.push({ hipL: P[J('LeftUpLeg')], hipR: P[J('RightUpLeg')], L: { a: P[J('LeftFoot')], t: P[J('LeftToeBase')] }, R: { a: P[J('RightFoot')], t: P[J('RightToeBase')] }, qh: Q[J('Hips')].clone(), qc: Q[J('Spine1')].clone(), qd: Q[J('Head')].clone() });
}
const legLen = raw[0].hipL.distanceTo(new THREE.Vector3().fromArray(fk(b, 0).P[J('LeftLeg')].toArray())) + fk(b, 0).P[J('LeftLeg')].distanceTo(raw[0].L.a);
const S = LEG / legLen;
const mid = (r) => r.hipL.clone().add(r.hipR).multiplyScalar(0.5);
// heading: straight line through the middle of the clip
const i0 = Math.floor(b.n * 0.15), i1 = Math.floor(b.n * 0.85);
const dir = mid(raw[i1]).sub(mid(raw[i0])); dir.y = 0; dir.normalize();
const head = new THREE.Quaternion().setFromUnitVectors(dir, new THREE.Vector3(0, 0, 1));
const vSrc = mid(raw[i1]).sub(mid(raw[i0])).applyQuaternion(head).z / ((i1 - i0) * b.dt); // source units per second

// left heel strikes: the ankle's forward speed falling through 30% of walking speed
const az = raw.map((r) => r.L.a.clone().applyQuaternion(head).z);
const spd = (a, i) => (a[Math.min(a.length - 1, i + 6)] - a[Math.max(0, i - 6)]) / (12 * b.dt);
const strikes = [];
for (let i = 8; i < b.n - 8; i++) if (spd(az, i) < 0.3 * vSrc && spd(az, i - 1) >= 0.3 * vSrc && (!strikes.length || i - strikes[strikes.length - 1] > 60)) strikes.push(i);
const f0 = strikes[strikes.length >= 3 ? 1 : 0] - 0, f1 = strikes[strikes.length >= 3 ? 2 : 1];
if (!f1) throw new Error('no full cycle in ' + id + ': strikes ' + strikes);
const T = (f1 - f0) * b.dt, N = Math.round(T * FPS);
const v = S * KZ * vSrc, stride = v * (N / FPS);
console.log(`clip ${id}: scale ${S.toFixed(4)}, cycle ${T.toFixed(3)} s -> ${N} frames, speed ${v.toFixed(2)} m/s, stride ${stride.toFixed(3)} m, strikes ${strikes}`);

/** Series sampled over the cycle: frame i of N, from source time. Periodic by a short crossfade of the last frames onto the frames before the cycle. */
const CF = 6;
const at = (i) => f0 + (i / N) * (f1 - f0);
function cyc(fn) { // fn(sourceFrame float) -> number; the linear drift across the cycle is removed first
  const g = (i) => { const x = clamp(at(i), 0, b.n - 1), a = Math.floor(x), c = Math.min(b.n - 1, a + 1); return fn(a) + (fn(c) - fn(a)) * (x - a); };
  const drift = g(N) - g(0);
  const h = (i) => g(i) - (drift * i) / N;
  return Array.from({ length: N }, (_, i) => { const w = sstep((i - (N - CF)) / CF); return h(i) * (1 - w) + (h(i - N) + 0) * w; });
}
const line = (f) => (f - f0) * b.dt * vSrc; // the body's mean path in source units
const P3 = (p) => p.clone().applyQuaternion(head);
const eul = (q) => new THREE.Euler().setFromQuaternion(q, 'YXZ');
const hq = (q) => head.clone().multiply(q);

// ---- pelvis, spine, head
const pelZ = cyc((f) => P3(mid(raw[f])).z - line(f) - P3(mid(raw[f0])).z);
const pelX = cyc((f) => P3(mid(raw[f])).x);
const pelY = cyc((f) => mid(raw[f]).y);
const demean = (a) => { const m = mean(a); return a.map((x) => x - m); };
const pel = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(hq(raw[f].qh))[c])));
const sp = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(raw[f].qh.clone().invert().multiply(raw[f].qc))[c])));
const hd = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(hq(raw[f].qd))[c])));

// ---- feet: pitch, stance windows
const foot = {};
for (const k of ['L', 'R']) {
  const za = cyc((f) => P3(raw[f][k].a).z - line(f)), zt = cyc((f) => P3(raw[f][k].t).z - line(f)), ya = cyc((f) => raw[f][k].a.y);
  const pitch = cyc((f) => { const d = P3(raw[f][k].t).sub(P3(raw[f][k].a)); return Math.atan2(-d.y, d.z); });
  // ground-frame forward speed, as a share of walking speed (frame differences, wrapped)
  const vf = vSrc / FPS * (T * FPS / N);
  const rel = (z, i) => ((z[(i + 1) % N] - z[(i + N - 1) % N]) / 2 + vf) / vf;
  const grounded = Array.from({ length: N }, (_, i) => rel(za, i) < 0.3 || rel(zt, i) < 0.6);
  // longest grounded run, in unrolled frames
  let s = 0, best = -1, len = 0;
  for (let i = 0; i < N; i++) if (grounded[i] && !grounded[(i + N - 1) % N]) { let l = 0; while (l < N && grounded[(i + l) % N]) l++; if (l > len) { len = l; best = i; } }
  s = best;
  foot[k] = { za, zt, ya, pitch, s, e: s + len - 1 };
}
// flat pitch = mean pitch in the middle third of stance
for (const k of ['L', 'R']) {
  const F = foot[k], n = F.e - F.s + 1, a = Math.round(F.s + n * 0.3), c = Math.round(F.s + n * 0.55);
  const flat = [];
  for (let i = a; i <= c; i++) flat.push(F.pitch[i % N]);
  const m = mean(flat);
  let r = F.pitch.map((x) => { const u = x - m; return u < -FLAT.heel ? u + FLAT.heel : u > FLAT.ball ? u - FLAT.ball : 0; });
  r = lowpass(r, 7, FPS, OPT).map((x) => clamp(x, ...ROLL));
  F.roll = r;
  console.log(k, 'stance frames', F.s, 'to', F.e, `(${Math.round((F.e - F.s + 1) / N * 100)}% of cycle)`, 'roll range', Math.min(...r).toFixed(2), Math.max(...r).toFixed(2));
}

// ---- ankle targets. Ground frame: g(i); hero frame: z = g(i) - v * i / FPS.
const sideSign = { L: 1, R: -1 };
const fwd = { L: [Math.sin(TURN_OUT), Math.cos(TURN_OUT)], R: [-Math.sin(TURN_OUT), Math.cos(TURN_OUT)] }; // the sole's forward direction in x, z
for (const k of ['L', 'R']) {
  const F = foot[k], n = F.e - F.s + 1;
  const tv = (i) => v * i / FPS;
  // the flat ankle spot in the ground frame, from the middle of stance
  const hz = []; for (let i = F.s + Math.round(n * 0.3); i <= F.s + Math.round(n * 0.55); i++) hz.push(S * KZ * F.za[i % N] + tv(i));
  const zf = mean(hz) + S * 0; // ankle over this spot when flat
  const unrolledStance = (i) => { // i in s..e: toe, lag and the ankle from the pivot
    const r = F.roll[i % N];
    const toe = r > 0 ? Math.min(r, 0.8) : 0;
    const peel = sstep((i - (F.s + n * 0.55)) / (n * 0.45));
    const lag = r > 0.02 ? peel * clamp(r / 0.5, 0, 1) : 0;
    const zc = r < 0 ? HEEL_Z : BALL.z;
    const off = zc * Math.cos(r) + GROUND * Math.sin(r) * 1 - zc; // how far the pivot moved forward of the ankle (rotation about X)
    return { r, toe, lag, along: -off, y: footAnkleHeight({ roll: r, toe, lag }).height };
  };
  const out = new Array(N);
  for (let i = F.s; i <= F.e; i++) {
    const u = unrolledStance(i);
    out[i % N] = { g: zf + u.along * fwd[k][1], x: sideSign[k] * FOOT_X + u.along * fwd[k][0], y: u.y, roll: u.r, toe: u.toe, lag: u.lag, st: F.roll[i % N] < 0 ? 1 : F.roll[i % N] > 0 ? 3 : 2, i };
  }
  // swing: the capture's ankle path, its end errors spread across the swing so it leaves and lands exactly
  const a = out[F.e % N], c = out[F.s % N];
  const nS = N - n + 1; // frames e .. s + N
  const gE = a.g, gS = c.g + stride, yE = a.y, yS = c.y;
  const capG = (i) => S * KZ * F.za[i % N] + tv(i), capY = (i) => S * F.ya[i % N];
  const dG0 = gE - capG(F.e), dG1 = gS - capG(F.s + N), dY0 = yE - capY(F.e), dY1 = yS - capY(F.s + N);
  const baseY = S * mean(F.ya); // for the floor check only
  for (let j = 1; j < nS; j++) {
    const i = F.e + j, u = j / nS, w = sstep(u);
    const g = capG(i) + dG0 + (dG1 - dG0) * w, y = capY(i) + dY0 + (dY1 - dY0) * w;
    const r = F.roll[i % N];
    const toe = 0.05 + Math.max(0, 0.75 * (1 - sstep(u / 0.35)));
    const lag = 1 - sstep((u - 0.45) / 0.4);
    const lo = footAnkleHeight({ roll: r, toe, lag }).height + 0.002;
    out[i % N] = { g, x: a.x + (c.x - a.x) * w, y: Math.max(y, lo), roll: r, toe, lag, st: 0, i };
  }
  F.out = out;
  void baseY;
}

// hero frame
const legs = { L: [], R: [] };
for (const k of ['L', 'R']) for (let i = 0; i < N; i++) {
  const o = foot[k].out[i];
  legs[k].push({ x: o.x, y: o.y, z: o.g - (v * o.i) / FPS, roll: o.roll, toe: o.toe, lag: o.lag, st: o.st });
}
// centre: pelvis z residual averages to zero, feet share that origin
const zc = mean(pelZ.map((z) => S * z));
const pz = pelZ.map((z) => S * z - zc);
// the capture's zero for the ankles is the same line: shift so stance passes under the pelvis symmetrically
const zm = mean([...legs.L, ...legs.R].map((l) => l.z)) ;
for (const k of ['L', 'R']) legs[k].forEach((l) => { l.z -= zm; });
for (const k of ['L', 'R']) legs[k].forEach((l, i) => { if (i === 0) l.z += 0; });

// ---- pelvis height: as high as the loaded legs reach
const hipLocal = { L: V(ANCHORS.hipL).sub(V(ANCHORS.hip)), R: V(ANCHORS.hipR).sub(V(ANCHORS.hip)) };
const px = demean(lowpass(pelX, 3, FPS, OPT)).map((x) => S * x * K.sway);
const ceil = Array.from({ length: N }, (_, i) => Math.min(...['L', 'R'].map((k) => {
  const l = legs[k][i], dx = px[i] + hipLocal[k].x - l.x, dz = pz[i] - l.z;
  return l.y + Math.sqrt(Math.max(0, (REACH * LEG) ** 2 - dx * dx - dz * dz)) - hipLocal[k].y;
})));
const top = Math.min(...ceil) + BOB_MAX;
let py = lowpass(ceil.map((y) => Math.min(y, top)), 5, FPS, OPT);
const over = Math.max(...py.map((y, i) => y - ceil[i]));
py = py.map((y) => y - Math.max(0, over));
console.log('pelvis y', Math.min(...py).toFixed(3), Math.max(...py).toFixed(3), 'bob cm', ((Math.max(...py) - Math.min(...py)) * 100).toFixed(1), 'sway cm', ((Math.max(...px) - Math.min(...px)) * 100).toFixed(1), 'pelvis z cm', ((Math.max(...pz) - Math.min(...pz)) * 100).toFixed(1));

// ---- angles (degrees in the rig's clip units)
const R2D = 180 / Math.PI;
const lp = (a, hz) => lowpass(a, hz, FPS, OPT);
const pelYaw = lp(pel[0], 3).map((x) => x * K.pelvisYaw), pelPitch = lp(pel[1], 2.5).map((x) => x * K.pelvisPitch), pelRoll = lp(pel[2], 3).map((x) => x * K.pelvisRoll);
const spY = lp(sp[0], 3).map((x) => x * K.spine), spP = lp(sp[1], 2.5).map((x) => x * K.spine * 0.5), spR = lp(sp[2], 3).map((x) => x * K.spine);
const hdY = lp(hd[0], 3), hdP = lp(hd[1], 3), hdR = lp(hd[2], 3);
const pelvis = [], body = [];
for (let i = 0; i < N; i++) {
  const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(pelPitch[i], pelYaw[i], pelRoll[i], 'YXZ'));
  pelvis.push([px[i], py[i], pz[i], ...q.toArray()].map((x) => +x.toFixed(5)));
  // yaw, pitch, roll of the head are in the pelvis frame for applyBody: cancel the pelvis, keep a little of the performer's head
  body.push([spY[i] * R2D, spP[i] * R2D, spR[i] * R2D, (K.head * hdY[i] - pelYaw[i]) * R2D, (K.head * hdP[i] - pelPitch[i]) * R2D, (K.head * hdR[i] - pelRoll[i]) * R2D].map((x) => +x.toFixed(3)));
}

// ---- arms
const tr = tracksFromBVH(`data/cmu/${id}.bvh`);
const arms = {};
for (const k of ['L', 'R']) {
  const res = solveSide(tr, k, calibrate(tr, k));
  const s24 = (x) => { const c = clamp(x, 0, res.length - 1.001), a = Math.floor(c), u = c - a; const p = res[a], n2 = res[a + 1]; return { Fu: p.Fu.clone().slerp(n2.Fu, u), theta: p.theta + (n2.theta - p.theta) * u, twist: p.twist + (n2.twist - p.twist) * u, wrist: p.wrist.clone().slerp(n2.wrist, u) }; };
  const toSrc = (i) => at(i) * b.dt * FPS;
  const fr = Array.from({ length: N }, (_, i) => {
    const w = sstep((i - (N - CF)) / CF), A = s24(toSrc(i)), B = s24(toSrc(i - N));
    return { Fu: A.Fu.clone().slerp(B.Fu, w), theta: A.theta + (B.theta - A.theta) * w, twist: A.twist + (B.twist - A.twist) * w, wrist: A.wrist.clone().slerp(B.wrist, w) };
  });
  const Fu = lowpassQuats(fr.map((r) => r.Fu.toArray()), 4, FPS, OPT), wr = lowpassQuats(fr.map((r) => r.wrist.toArray()), 3, FPS, OPT);
  const th = lp(fr.map((r) => r.theta), 5), tw = lp(fr.map((r) => r.twist), 3);
  arms[k] = fr.map((_, i) => [...Fu[i], th[i], tw[i], ...wr[i]].map((x) => +x.toFixed(5)));
}

fs.mkdirSync('src/walk', { recursive: true });
const out = { source: id, credit: 'CMU Graphics Lab Motion Capture Database, mocap.cs.cmu.edu (NSF EIA-0196217), not for resale even converted; BVH conversion by Bruce Hahne', fps: FPS, N, v: +v.toFixed(5), stride: +stride.toFixed(5), pelvis, body, arms,
  legs: Object.fromEntries(['L', 'R'].map((k) => [k, legs[k].map((l) => [l.x, l.y, l.z, l.roll, l.toe, l.lag, l.st].map((x) => +x.toFixed(5)))])) };
fs.writeFileSync('src/walk/walk.json', JSON.stringify(out));
console.log('wrote src/walk/walk.json', (fs.statSync('src/walk/walk.json').size / 1024).toFixed(0), 'KB');
