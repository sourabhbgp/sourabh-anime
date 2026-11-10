#!/usr/bin/env node
// The old walk cleaned: one captured gait cycle of CMU 35_02 (mocap.cs.cmu.edu) on the hero -> src/walk/walkClean.json.
//   node tools/mocap/walk-bake-clean.mjs [firstFrame] [lastFrame] [cycleIndex=1]
// Same capture and the same calm character as walk-bake.mjs (src/walk/walk.json, the old walk, kept for the lab views and the
// compare page), with what the walk physics rulebook asks for (shots/anime-walk/physics/RULEBOOK.md):
// - Straight front knee at the heel strike: feet and pelvis keep the capture's common frame (walk-bake.mjs centred the feet by
//   their mean, which put the landing foot too far ahead and bent every knee about 20 degrees), and the pelvis height is solved
//   so the front leg is at RMAX of its length on the first planted sample. A rear foot that cannot reach lifts its heel more.
// - A fuller arm swing from the shoulder (SHOULDER_SWING), arms opposite the legs as captured.
// - M samples per cycle instead of 24 fps frames: the shot picks which samples become drawings (keys) and how long each is held.
//   Travel is per sample (stride / M), so any choice of drawings keeps the planted foot on its ground spot.
// - Stance feet are solved from a fixed ground spot (heel pivot, flat, ball pivot), as in walk-bake.mjs.
// Checks after every bake: tools/walk-phase.mjs, tools/walk-calm.mjs, tools/shot-feet.mjs, shots/anime-walk/physics/measure.mjs.
import fs from 'node:fs';
import * as THREE from 'three';
import { readBVH, fk } from './bvh.mjs';
import { solveSide } from './retarget.mjs';
import { lowpass } from './filters.mjs';
import { ANCHORS } from '../../src/spec.js';
import { footAnkleHeight, TURN_OUT } from '../../src/parts/body/foot.js';
import { BALL, GROUND } from '../../src/parts/body/foot/shape.js';

const FILE = 'data/cmu/35_02.bvh';
// joint names of the CMU skeleton (BVH conversion by Bruce Hahne): T pose, y up, facing +z, his left is +x
const N_ = { hip: 'UpLeg', knee: 'Leg', ankle: 'Foot', toe: 'ToeBase', shoulder: 'Arm', elbow: 'ForeArm', wrist: 'Hand', finger: 'HandIndex1', thumb: 'FingerBase', chest: 'Spine1' };
// The calm character of the old walk (same gains as walk-bake.mjs, sway a little up for the rulebook's 1.5% of height):
// share of the capture kept, and the low-pass (Hz) that takes marker noise off pelvis, spine and head. Legs and arms are not gained.
const K = { sway: 0.6, pelvisYaw: 0.75, pelvisRoll: 0.6, pelvisPitch: 0.5, spine: 0.8, spinePitch: 0.4, head: 0.35 };
const LP = { turn: 3, pitch: 2.5, height: 5 };
const KZ = +(process.env.KZ ?? 0.93);             // stride against the capture: the old walk used 0.85; 0.93 gives the bob its 2 cm and still lands on a straight leg
const FOOT_X = 0.075;        // ankles this far from the centre line (as the old walk: the approved look walks almost on one line)
const M = 120;               // samples per cycle
const V = (a) => new THREE.Vector3(...a);
const LEG = V(ANCHORS.hipL).distanceTo(V(ANCHORS.kneeL)) + V(ANCHORS.kneeL).distanceTo(V(ANCHORS.ankleL));
const HEEL_Z = -0.08;
const RMAX = 0.9992;         // of full leg length, the straightest loaded leg (knee about 4.5 degrees)
const RLIM = 0.9985;         // rear and swing legs are kept inside this
const FLAT = { heel: 0.05, ball: 0.1 }; // foot pitch dead zone around flat, radians
const ROLL = [-0.45, 1.05];
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const sstep = (u) => { u = clamp(u, 0, 1); return u * u * (3 - 2 * u); };
const mean = (a) => a.reduce((s, v) => s + v, 0) / a.length;
const R2D = 180 / Math.PI;

// ---- source at full rate, only the stretch needed
const b = readBVH(FILE);
const J = (n) => b.byName[n];
const A0 = +(process.argv[2] || 0), A1 = +(process.argv[3] || b.n - 1), CYC = +(process.argv[4] || 1);
const PAD = Math.round(0.67 / b.dt);
const lo = Math.max(0, A0 - PAD), hi = Math.min(b.n - 1, A1 + PAD);
const raw = [];
for (let f = lo; f <= hi; f++) {
  const { P, Q } = fk(b, f);
  const side = (pre) => ({ a: P[J(pre + N_.ankle)], t: P[J(pre + N_.toe)], S: P[J(pre + N_.shoulder)], E: P[J(pre + N_.elbow)], W: P[J(pre + N_.wrist)],
    fin: P[J(pre + N_.finger)].clone().sub(P[J(pre + N_.wrist)]), thumb: new THREE.Vector3(0, 0, 1).applyQuaternion(Q[J(pre + N_.thumb)]) }); // thumb side from the hand's rotation (T pose: palm down, thumb forward)
  raw[f] = { hipL: P[J('Left' + N_.hip)], hipR: P[J('Right' + N_.hip)], kneeL: P[J('Left' + N_.knee)], L: side('Left'), R: side('Right'), qh: Q[J('Hips')].clone(), qc: Q[J(N_.chest)].clone(), qd: Q[J('Head')].clone() };
}
const legLen = raw[lo].hipL.distanceTo(raw[lo].kneeL) + raw[lo].kneeL.distanceTo(raw[lo].L.a);
const S = LEG / legLen, SZ = S * KZ; // SZ: every distance along the walk
const mid = (r) => r.hipL.clone().add(r.hipR).multiplyScalar(0.5);

// left heel strikes in the stretch: the ankle's forward speed falling through 30% of walking speed
function strikesFor(head, vSrc) {
  const z = (f) => raw[f].L.a.clone().applyQuaternion(head).z;
  const w = Math.max(1, Math.round(0.05 / b.dt));
  const spd = (f) => (z(Math.min(hi, f + w)) - z(Math.max(lo, f - w))) / (2 * w * b.dt);
  const out = [];
  for (let f = lo + w + 1; f < hi - w - 1; f++) if (spd(f) < 0.3 * vSrc && spd(f - 1) >= 0.3 * vSrc && (!out.length || f - out[out.length - 1] > 0.5 / b.dt)) out.push(f);
  return out;
}
const headingOf = (f0, f1) => { const d = mid(raw[f1]).sub(mid(raw[f0])); d.y = 0; const len = d.length(); d.normalize(); return { head: new THREE.Quaternion().setFromUnitVectors(d, new THREE.Vector3(0, 0, 1)), vSrc: len / ((f1 - f0) * b.dt) }; };
let { head, vSrc } = headingOf(Math.round(A0 + (A1 - A0) * 0.15), Math.round(A0 + (A1 - A0) * 0.85));
const strikes = strikesFor(head, vSrc);
const f0 = strikes[strikes.length >= 3 ? CYC : 0], f1 = strikes[strikes.length >= 3 ? CYC + 1 : 1];
if (!f1) throw new Error('no full cycle: strikes ' + strikes);
({ head, vSrc } = headingOf(f0, f1)); // heading and speed of this very cycle
const T = (f1 - f0) * b.dt;
const stride = SZ * vSrc * T, ds = stride / M, SR = M / T; // metres per cycle, per sample; samples per second of performance
console.log(`CMU 35_02 frames ${f0} to ${f1} (strikes ${strikes}): scale ${S.toFixed(5)}, cycle ${T.toFixed(3)} s, stride ${stride.toFixed(3)} m, captured speed ${(stride / T).toFixed(2)} m/s`);

/** Series over the cycle, sample i of M. Periodic: the linear drift is removed and the last CF samples crossfade onto the samples before the cycle. */
const CF = Math.round(M * 0.2);
const at = (i) => f0 + (i / M) * (f1 - f0);
const samp = (fn, x) => { x = clamp(x, lo, hi - 1e-6); const a = Math.floor(x); return fn(a) + (fn(a + 1) - fn(a)) * (x - a); };
function cyc(fn) {
  const g = (i) => samp(fn, at(i));
  const drift = g(M) - g(0);
  const h = (i) => g(i) - (drift * i) / M;
  return Array.from({ length: M }, (_, i) => { const w = sstep((i - (M - CF)) / CF); return h(i) * (1 - w) + h(i - M) * w; });
}
const line = (f) => (f - f0) * b.dt * vSrc; // the body's mean path in source units
const P3 = (p) => p.clone().applyQuaternion(head);
const eul = (q) => new THREE.Euler().setFromQuaternion(q, 'YXZ');
const hq = (q) => head.clone().multiply(q);
const demean = (a) => { const m = mean(a); return a.map((x) => x - m); };

// No limp (rulebook L5 to L7): the performer's left and right steps differ (height by a centimetre, 62 against 58 samples, one arm
// bigger). Every series is made even: each side becomes the mean of itself and the other side's mirror half a cycle away. The walk
// keeps its shape and loses only the difference between its two steps. EVEN.one(series, sign) for the trunk (sign -1 for what
// mirrors: side shift, yaw, roll), EVEN.pair(left, right, sign) for limbs.
const HALF = M / 2;
const EVEN = {
  one: (a, sign = 1) => a.map((x, i) => (x + sign * a[(i + HALF) % M]) / 2),
  pair: (l, r, sign = 1) => [l.map((x, i) => (x + sign * r[(i + HALF) % M]) / 2), r.map((x, i) => (x + sign * l[(i + HALF) % M]) / 2)],
};
// ---- pelvis, spine, head: the capture, about its own mean
const pelZraw = cyc((f) => P3(mid(raw[f])).z - line(f)), pelZm = mean(pelZraw);
const lpw = (a, hz) => lowpass(a, hz, SR, { wrap: true });
const pelZ = EVEN.one(lpw(pelZraw.map((z) => SZ * (z - pelZm)), LP.turn));
const pelXraw = cyc((f) => P3(mid(raw[f])).x), pelXm = mean(pelXraw);
const pelX = EVEN.one(lpw(pelXraw.map((x) => S * (x - pelXm) * K.sway), LP.turn), -1);
const pelY = EVEN.one(lpw(cyc((f) => mid(raw[f]).y).map((y) => S * y), LP.height));
const pel = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(hq(raw[f].qh))[c])));
const sp = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(raw[f].qh.clone().invert().multiply(raw[f].qc))[c])));
const hd = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(raw[f].qh.clone().invert().multiply(raw[f].qd))[c])));
{ // the old walk's calm trunk: marker noise low-passed, a share of each turn kept. The head is held steady in the WORLD: it keeps
  // K.head of its own world motion, whatever the pelvis does (the rig's head angles are in the pelvis frame, so the pelvis is taken out).
  const P0 = pel.map((a, c) => lpw(a, c === 1 ? LP.pitch : LP.turn)), H0 = hd.map((a) => lpw(a, LP.turn));
  const g = [K.pelvisYaw, K.pelvisPitch, K.pelvisRoll], gs = [K.spine, K.spinePitch, K.spine];
  for (const c of [0, 1, 2]) {
    pel[c] = P0[c].map((x) => x * g[c]);
    sp[c] = lpw(sp[c], c === 1 ? LP.pitch : LP.turn).map((x) => x * gs[c]);
    hd[c] = H0[c].map((x, i) => K.head * (P0[c][i] + x) - pel[c][i]);
    const sg = c === 1 ? 1 : -1; // yaw and roll mirror, pitch does not
    pel[c] = EVEN.one(pel[c], sg); sp[c] = EVEN.one(sp[c], sg); hd[c] = EVEN.one(hd[c], sg);
  }
}

// ---- feet: pitch, stance windows
const foot = {}, ser = {};
for (const k of ['L', 'R']) {
  const xraw = cyc((f) => P3(raw[f][k].a).x).map((x) => S * (x - pelXm));
  ser[k] = { za: cyc((f) => P3(raw[f][k].a).z - line(f)), zt: cyc((f) => P3(raw[f][k].t).z - line(f)), ya: cyc((f) => raw[f][k].a.y),
    xa: xraw.map((x) => x - mean(xraw)), pitch: cyc((f) => { const d = P3(raw[f][k].t).sub(P3(raw[f][k].a)); return Math.atan2(-d.y, d.z); }) };
}
for (const n of ['za', 'zt', 'ya', 'xa', 'pitch']) [ser.L[n], ser.R[n]] = EVEN.pair(ser.L[n], ser.R[n], n === 'xa' ? -1 : 1);
for (const k of ['L', 'R']) {
  const { za, zt, ya, pitch } = ser[k], sideX = k === 'L' ? FOOT_X : -FOOT_X;
  const xa = ser[k].xa.map((x) => x + sideX); // the capture's side path, about our own stance width
  const vf = vSrc * T / M; // body travel per sample, source units
  const W = Math.round(M / 30);
  const rel = (z, i) => ((z[(i + W) % M] - z[(i + M - W) % M]) / (2 * W) + vf) / vf;
  const grounded = Array.from({ length: M }, (_, i) => rel(za, i) < 0.3 || rel(zt, i) < 0.6);
  let best = -1, len = 0;
  for (let i = 0; i < M; i++) if (grounded[i] && !grounded[(i + M - 1) % M]) { let l = 0; while (l < M && grounded[(i + l) % M]) l++; if (l > len) { len = l; best = i; } }
  if (best > M / 2 && k === 'L') best -= M; // the left stance starts at the cycle start
  if (k === 'R' && foot.L) { best = foot.L.s + HALF; len = foot.L.e - foot.L.s + 1; } // even: the right stance is the left one, half a cycle on
  foot[k] = { za, zt, ya, xa, pitch, s: best, e: best + len - 1 };
}
const W_ = (i) => ((i % M) + M) % M;
for (const k of ['L', 'R']) {
  const F = foot[k], n = F.e - F.s + 1, a = Math.round(F.s + n * 0.3), c = Math.round(F.s + n * 0.55);
  const flat = [];
  for (let i = a; i <= c; i++) flat.push(F.pitch[W_(i)]);
  const m = mean(flat);
  let r = F.pitch.map((x) => { const u = x - m; return u < -FLAT.heel ? u + FLAT.heel : u > FLAT.ball ? u - FLAT.ball : 0; });
  r = lowpass(r, 9, SR, { wrap: true }).map((x) => clamp(x, ...ROLL)); // only rounds the dead zone's corners
  F.roll = r;
  console.log(k, 'stance samples', F.s, 'to', F.e, `(${Math.round((F.e - F.s + 1) / M * 100)}% of cycle)`, 'roll range', Math.min(...r).toFixed(2), Math.max(...r).toFixed(2));
}

// ---- ankle targets. Ground frame: g; hero frame: z = g - ds * i.
const fwd = { L: [Math.sin(TURN_OUT), Math.cos(TURN_OUT)], R: [-Math.sin(TURN_OUT), Math.cos(TURN_OUT)] };
const stanceAt = (r, n, F, i) => { // foot pose and ankle offset from the pivot for roll r at stance sample i
  const toe = r > 0 ? Math.min(r, 0.8) : 0;
  const peel = sstep((i - (F.s + n * 0.55)) / (n * 0.45));
  const lag = r > 0.02 ? peel * clamp(r / 0.5, 0, 1) : 0;
  const zc = r < 0 ? HEEL_Z : BALL.z;
  const off = zc * Math.cos(r) + GROUND * Math.sin(r) - zc;
  return { r, toe, lag, along: -off, y: footAnkleHeight({ roll: r, toe, lag }).height };
};
for (const k of ['L', 'R']) {
  const F = foot[k], n = F.e - F.s + 1;
  const hz = [], hx = [];
  for (let i = F.s + Math.round(n * 0.3); i <= F.s + Math.round(n * 0.55); i++) { hz.push(SZ * F.za[W_(i)] + ds * i); hx.push(F.xa[W_(i)]); }
  F.zf = mean(hz); F.xf = k === 'L' ? FOOT_X : -FOOT_X; F.n = n; void hx;
  F.place = (i, r) => { const u = stanceAt(r, n, F, i); return { g: F.zf + u.along * fwd[k][1], x: F.xf + u.along * fwd[k][0], y: u.y, roll: u.r, toe: u.toe, lag: u.lag, st: r < 0 ? 1 : r > 0 ? 3 : 2, i }; };
  const out = new Array(M);
  for (let i = F.s; i <= F.e; i++) out[W_(i)] = F.place(i, F.roll[W_(i)]);
  F.out = out;
}
function swing(k) { // the capture's ankle path, its end errors spread across the swing so it leaves and lands exactly
  const F = foot[k], n = F.n, out = F.out;
  const a = out[W_(F.e)], c = out[W_(F.s)];
  const nS = M - n + 1;
  const capG = (i) => SZ * F.za[W_(i)] + ds * i, capY = (i) => S * F.ya[W_(i)], capX = (i) => F.xa[W_(i)];
  const d0 = [a.g - capG(F.e), a.y - capY(F.e), a.x - capX(F.e)], d1 = [c.g + stride - capG(F.s + M), c.y - capY(F.s + M), c.x - capX(F.s + M)];
  for (let j = 1; j < nS; j++) {
    const i = F.e + j, u = j / nS, w = sstep(u);
    const r = F.roll[W_(i)];
    const toe = 0.05 + Math.max(0, 0.75 * (1 - sstep(u / 0.35)));
    const lag = 1 - sstep((u - 0.45) / 0.4);
    const low = footAnkleHeight({ roll: r, toe, lag }).height + 0.002;
    out[W_(i)] = { g: capG(i) + d0[0] + (d1[0] - d0[0]) * w, x: capX(i) + d0[2] + (d1[2] - d0[2]) * w, y: Math.max(capY(i) + d0[1] + (d1[1] - d0[1]) * w, low), roll: r, toe, lag, st: 0, i };
  }
}
swing('L'); swing('R');

// ---- pelvis: capture, then one height shift so the straightest loaded leg is at RMAX
const hipLocal = { L: V(ANCHORS.hipL).sub(V(ANCHORS.hip)), R: V(ANCHORS.hipR).sub(V(ANCHORS.hip)) };
const pq = Array.from({ length: M }, (_, i) => new THREE.Quaternion().setFromEuler(new THREE.Euler(pel[1][i], pel[0][i], pel[2][i], 'YXZ')));
const zShift = SZ * pelZm; // feet and pelvis keep the capture's common frame: the foot lands as far ahead of the hips as it did
const hz = (o) => o.g - ds * o.i - zShift;
const need = (k, i, dy, o = foot[k].out[i]) => { // leg length asked for, as a share of the full leg
  const h = hipLocal[k].clone().applyQuaternion(pq[i]);
  return Math.hypot(pelX[i] + h.x - o.x, pelY[i] + dy + h.y - o.y, pelZ[i] + h.z - hz(o)) / LEG;
};
// Height shift. Base: one value per stance side, eased between them, as high as the legs allow through the middle of stance (no heel lift before half stance).
// Plus a small local rise at each heel strike, so the front leg is at RMAX on the first planted sample: the contact drawing has
// a straight knee AND the heel already on its ground spot. (Our flat ankle is lower than the performer's, so the capture's own
// height leaves the contact knee bent about 18 degrees.)
const stanceJ = (k, i) => W_(i - foot[k].s); // samples since this foot was planted
const early = (k, i) => stanceJ(k, i) < foot[k].n * 0.3;
const midSt = (k, i) => { const j = stanceJ(k, i), n = foot[k].n; return j >= n * 0.3 && j <= n * 0.5; };
const BW = Math.round(M * 0.14); // half width of the rise, samples
const BUMP_LEAD = +(process.env.BL ?? 2); // samples before the plant that the rise peaks: the leg is already straight as the foot comes down (rulebook L1 reads the knee a few samples before the plant)
const bump = (k, i) => { let j = W_(i - foot[k].s + BUMP_LEAD); if (j > M / 2) j -= M; const u = Math.abs(j) / BW; return u >= 1 ? 0 : Math.cos(u * Math.PI / 2) ** 2; };
const DY = { baseL: 0, baseR: 0, L: 0, R: 0 };
const cL = foot.L.s + foot.L.n * 0.4, wBase = (i) => 0.5 + 0.5 * Math.cos(((i - cL) / M) * 2 * Math.PI); // 1 in the middle of the left stance
const dyAt = (i) => DY.baseL * wBase(i) + DY.baseR * (1 - wBase(i)) + DY.L * bump('L', i) + DY.R * bump('R', i);
const worstIn = (k, test) => { let w = 0, at = 0; for (let i = 0; i < M; i++) if (test(k, i)) { const r = need(k, i, dyAt(i)); if (r > w) { w = r; at = i; } } return { w, at }; };
const solve = (key, test, limit, ks) => { let a = -0.4, c = 0.4; for (let it = 0; it < 40; it++) { DY[key] = (a + c) / 2; if (Math.max(...ks.map((k) => test(k).w)) > limit) c = DY[key]; else a = DY[key]; } DY[key] = a; };
solve('baseL', (kk) => { DY.baseR = DY.baseL; return worstIn(kk, midSt); }, RLIM, ['L', 'R']); DY.baseR = DY.baseL; // one base for both sides
// // per side: the performer dips 2 cm deeper on right steps, which read as a limp
for (const k of ['L', 'R']) solve(k, (kk) => worstIn(kk, early), RMAX, [k]);
const straight = { L: worstIn('L', early).at, R: worstIn('R', early).at }; // the first planted sample of each foot
const dyArr = Array.from({ length: M }, (_, i) => dyAt(i));
// rear foot on its ball that cannot reach: more heel lift. Then the swing is laid again from the new toe-off, and pulled in where needed.
let lifted = 0, pulled = 0;
for (const k of ['L', 'R']) {
  const F = foot[k];
  for (let i = F.s; i <= F.e; i++) {
    const o = F.out[W_(i)];
    if (early(k, W_(i)) || o.st === 0 || need(k, W_(i), dyArr[W_(i)]) <= RLIM) continue;
    let a = Math.max(0, o.roll), c = ROLL[1];
    for (let it = 0; it < 30; it++) { const m = (a + c) / 2; if (need(k, W_(i), dyArr[W_(i)], F.place(i, m)) > RLIM) a = m; else c = m; }
    F.out[W_(i)] = F.place(i, c); lifted++;
  }
  // heel lift may only grow until toe-off (no flutter)
  for (let i = F.s + 1; i <= F.e; i++) { const p = F.out[W_(i - 1)], o = F.out[W_(i)]; if (o.st === 3 && p.st === 3 && o.roll < p.roll) F.out[W_(i)] = F.place(i, p.roll); }
  swing(k);
  for (let i = 0; i < M; i++) {
    const o = F.out[i]; if (o.st !== 0) continue;
    const r = need(k, i, dyArr[i]); if (r <= RMAX) continue;
    const h = hipLocal[k].clone().applyQuaternion(pq[i]).add(new THREE.Vector3(pelX[i], pelY[i] + dyArr[i], pelZ[i]));
    const t = RMAX / r;
    o.x = h.x + (o.x - h.x) * t; o.y = h.y + (o.y - h.y) * t; o.g = h.z + (hz(o) - h.z) * t + ds * o.i + zShift; pulled++;
  }
}
const py = pelY.map((y, i) => y + dyArr[i]);
console.log(`pelvis shift over left stance ${(DY.baseL * 100).toFixed(1)} cm, over right stance ${(DY.baseR * 100).toFixed(1)} cm, rise at the strikes L ${(DY.L * 100).toFixed(1)} cm, R ${(DY.R * 100).toFixed(1)} cm; rear heel lifted on ${lifted} samples, swing pulled in on ${pulled}`);
console.log('pelvis y', Math.min(...py).toFixed(3), Math.max(...py).toFixed(3), 'bob cm', ((Math.max(...py) - Math.min(...py)) * 100).toFixed(1), 'sway cm', ((Math.max(...pelX) - Math.min(...pelX)) * 100).toFixed(1), 'pelvis z cm', ((Math.max(...pelZ) - Math.min(...pelZ)) * 100).toFixed(1));

if (process.env.DBG) for (let i = 0; i < M; i += 4) console.log(i, 'py', py[i].toFixed(3), 'px', pelX[i].toFixed(3), 'roll', (eul(pq[i]).z * R2D).toFixed(1), 'yaw', (eul(pq[i]).y * R2D).toFixed(1), ...['L', 'R'].flatMap((k) => { const o = foot[k].out[i]; return [k, o.st, 'x', o.x.toFixed(3), 'y', o.y.toFixed(3), 'z', hz(o).toFixed(3), 'need', need(k, i, dyArr[i]).toFixed(4)]; }));
console.log('flat spots: L z', foot.L.zf.toFixed(3), 'x', foot.L.xf.toFixed(3), ' R z', foot.R.zf.toFixed(3), 'x', foot.R.xf.toFixed(3), ' half stride', (stride / 2).toFixed(3));
const legs = { L: [], R: [] };
for (const k of ['L', 'R']) for (let i = 0; i < M; i++) { const o = foot[k].out[i]; legs[k].push([o.x, o.y, hz(o), o.roll, o.toe, o.lag, o.st]); }
const pelvis = [], body = [];
for (let i = 0; i < M; i++) {
  pelvis.push([pelX[i], py[i], pelZ[i], ...pq[i].toArray()]);
  body.push([sp[0][i] * R2D, sp[1][i] * R2D, sp[2][i] * R2D, hd[0][i] * R2D, hd[1][i] * R2D, hd[2][i] * R2D]);
}

// ---- knee angle the rig will show (two-bone, our lengths), and the key samples of each step
const a1 = V(ANCHORS.hipL).distanceTo(V(ANCHORS.kneeL)), a2 = V(ANCHORS.kneeL).distanceTo(V(ANCHORS.ankleL));
const knee = (k, i) => { const d = Math.min(0.999, need(k, i, dyArr[i])) * LEG; return 180 - Math.acos(clamp((a1 * a1 + a2 * a2 - d * d) / (2 * a1 * a2), -1, 1)) * R2D; };
const keys = {};
for (const k of ['L', 'R']) {
  const F = foot[k], o = k === 'L' ? 'R' : 'L', strike = straight[k], next = straight[o];
  const span = (W_(next - strike) || M); // samples in this step
  const idx = Array.from({ length: span }, (_, j) => W_(strike + j));
  const down = idx.slice(0, Math.round(span * 0.5)).reduce((m, i) => (py[i] < py[m] ? i : m), strike);
  const up = idx.reduce((m, i) => (py[i] > py[m] ? i : m), strike);
  const pass = idx.find((i) => legs[o][i][6] === 0 && legs[o][i][2] >= legs[k][i][2]) ?? W_(strike + span / 2);
  keys[k] = { strike, down, pass, up, span, toeOff: W_(F.e) };
  console.log(`step on ${k}: strike ${strike}, down ${down}, passing ${pass}, up ${up}, toe-off ${W_(F.e)}, ${span} samples. Knee at strike ${knee(k, strike).toFixed(1)}, at down ${knee(k, down).toFixed(1)}, at passing ${knee(k, pass).toFixed(1)} degrees`);
}

// ---- arms: bone directions in chest space at every sample (with a margin on both sides for the solver's small smoothing)
const AP = Math.round(M * 0.25);
const track = [];
for (let i = -AP; i < M + AP; i++) {
  const x = clamp(at(i), lo, hi - 1e-6), fa = Math.floor(x), u = x - fa;
  const fr = {};
  for (const k of ['L', 'R']) {
    const one = (f) => {
      const r = raw[f], m = r[k], inv = r.qc.clone().invert();
      const flip = (v) => { v.applyQuaternion(inv); if (k === 'R') v.x = -v.x; return v.normalize(); };
      return [flip(m.E.clone().sub(m.S)), flip(m.W.clone().sub(m.E)), flip(m.fin.clone()), flip(m.thumb.clone())];
    };
    const p = one(fa), q = one(fa + 1);
    const [dU, dF, f, a] = p.map((v, j) => v.lerp(q[j], u).normalize());
    fr[k] = { dU, dF, f, a };
  }
  track.push(fr);
}
const SH = V(ANCHORS.shoulderL), EL = V(ANCHORS.elbowL), WR = V(ANCHORS.wristL);
const REST_DU = EL.clone().sub(SH).normalize(), REST_DF = WR.clone().sub(EL).normalize();
// A fuller, confident swing from the shoulder: the capture's upper arm swings 14 to 16 degrees (timid on a strong lead, and with
// small hands the trunk's bob reads as the moving thing: rulebook A3, V4). Only the fore-aft part is widened; timing is the capture's.
// The forearm follows the upper arm a little late and bends a little more at the front of the swing than at the back (rulebook A6, A7:
// the hand drags and arrives last). The capture's left arm did the reverse (29 degrees in front, 34 behind).
const FRONT_BEND = 7 / R2D, HAND_LAG = Math.round(M * 0.06);
const SHOULDER_SWING = +(process.env.SWING ?? 1.9);
const swingZ = { L: [], R: [] }; let shapeSide = 'L';
function shape(u) {
  { const z = REST_DU.z + (u.z - REST_DU.z) * SHOULDER_SWING, r = Math.sqrt((1 - z * z) / (u.x * u.x + u.y * u.y)); u.set(u.x * r, u.y * r, z); swingZ[shapeSide].push(clamp((z - REST_DU.z) / 0.25, -1, 1)); }
}
const arms = {};
for (const k of ['L', 'R']) {
  // "arms down" = the mean upper arm over this cycle: the swing stays centred on our rest arm, at its full captured size
  const m = new THREE.Vector3(), mf = new THREE.Vector3();
  for (let i = AP; i < AP + M; i++) { m.add(track[i][k].dU); mf.add(track[i][k].dF); }
  m.normalize(); mf.normalize();
  const C = new THREE.Quaternion().setFromUnitVectors(m, REST_DU);
  const g0 = mf.clone().applyQuaternion(C), g1 = g0.clone(); g1.x = REST_DF.x; g1.normalize();
  shapeSide = k;
  const res = solveSide(track, k, { C, Cf: new THREE.Quaternion().setFromUnitVectors(g0, g1), win: AP, shape, rate: SR / 24 }); // rate: the solver's smoothing widths are in 24 fps frames, this track has SR samples a second
  arms[k] = Array.from({ length: M }, (_, i) => {
    const w = sstep((i - (M - CF)) / CF), A = res[AP + i], B = w > 0 ? res[AP + i - M] : A;
    const lead = (j) => FRONT_BEND * swingZ[k][clamp(j - HAND_LAG, 0, swingZ[k].length - 1)];
    return [...A.Fu.clone().slerp(B.Fu, w).toArray(), A.theta + lead(AP + i) + (B.theta + lead(AP + i - M) - A.theta - lead(AP + i)) * w, A.twist + (B.twist - A.twist) * w, ...A.wrist.clone().slerp(B.wrist, w).toArray()];
  });
}

{ // even arms: each row becomes the mean of itself and the other arm half a cycle away (both tables are in left-arm space)
  const q = (r, o) => new THREE.Quaternion(r[o], r[o + 1], r[o + 2], r[o + 3]);
  const mix = (a, b) => [...q(a, 0).slerp(q(b, 0), 0.5).toArray(), (a[4] + b[4]) / 2, (a[5] + b[5]) / 2, ...q(a, 6).slerp(q(b, 6), 0.5).toArray()];
  const L = arms.L, R = arms.R;
  arms.L = L.map((r, i) => mix(r, R[(i + HALF) % M])); arms.R = R.map((r, i) => mix(r, L[(i + HALF) % M]));
  for (const k of ['L', 'R']) { const th = arms[k].map((r) => r[4] * R2D); console.log(k, 'elbow bend', Math.min(...th).toFixed(0), 'to', Math.max(...th).toFixed(0), 'degrees'); }
}
const r5 = (rows) => rows.map((r) => r.map((x) => +x.toFixed(5)));
const out = {
  source: `CMU 35_02 frames ${f0} to ${f1}, cleaned (tools/mocap/walk-bake-clean.mjs)`,
  credit: 'CMU Graphics Lab Motion Capture Database, mocap.cs.cmu.edu (NSF EIA-0196217), not for resale even converted; BVH conversion by Bruce Hahne',
  M, T: +T.toFixed(4), stride: +stride.toFixed(5), keys,
  pelvis: r5(pelvis), body: body.map((r) => r.map((x) => +x.toFixed(3))), arms: { L: r5(arms.L), R: r5(arms.R) }, legs: { L: r5(legs.L), R: r5(legs.R) },
};
fs.writeFileSync('src/walk/walkClean.json', JSON.stringify(out));
console.log('wrote src/walk/walkClean.json', (fs.statSync('src/walk/walkClean.json').size / 1024).toFixed(0), 'KB');
