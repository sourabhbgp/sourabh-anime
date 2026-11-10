#!/usr/bin/env node
// The anime-walk rebake: one captured gait cycle of 100STYLE Proud_FW (CC BY 4.0, "The 100STYLE Dataset, Ian Mason") on the hero,
// at full strength -> src/walk/walkAnime.json (adapted material: keep the credit).
//   node tools/mocap/walk-bake-anime.mjs [firstFrame=636] [lastFrame=840] [cycleIndex=0]
// Differs from walk-bake.mjs (the old calm CMU walk):
// - No gains and no low-pass on pelvis, spine, head or arms: the capture as performed. Head is not cancelled, so it bobs and turns.
// - M samples per cycle instead of 24 fps frames: the shot picks which samples become drawings (keys) and how long each is held.
//   Travel is per sample (stride / M), so any choice of drawings keeps the planted foot on its ground spot.
// - Pelvis height is the capture's, shifted once so the straightest loaded leg sits at RMAX of full length: the front knee is
//   nearly straight at the heel strike. A rear foot that cannot reach lifts its heel more; a swing foot is pulled in.
// - Stance feet are still solved from a fixed ground spot (heel pivot, flat, ball pivot), as in walk-bake.mjs.
import fs from 'node:fs';
import * as THREE from 'three';
import { readBVH, fk } from './bvh.mjs';
import { solveSide } from './retarget.mjs';
import { lowpass } from './filters.mjs';
import { ANCHORS } from '../../src/spec.js';
import { footAnkleHeight, TURN_OUT } from '../../src/parts/body/foot.js';
import { BALL, GROUND } from '../../src/parts/body/foot/shape.js';

const FILE = 'shots/anime-walk/refs/100style_Proud_FW.bvh';
const A0 = +(process.argv[2] || 636), A1 = +(process.argv[3] || 840), CYC = +(process.argv[4] || 0);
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
// A calm upper body (Sourabh, 2026-11-11): the legs carry the walk and the arms swing; head, chest and shoulders stay quiet.
// The performer rocks his chest 8.5 degrees fore and aft every step and sways the head 6.4 cm. These gains turn down only that:
// fore-aft pitch of the pelvis, the world tilt (pitch and roll) of chest and head, side sway. Hip yaw, the chest's counter-turn, bob and legs are as captured.
// tools/walk-calm.mjs measures the result per body part.
const CALM = { pelPitch: 0.4, chest: 0.4, head: 0.5, sway: 0.7 };

// ---- source at full rate, only the stretch needed
const b = readBVH(FILE);
const J = (n) => b.byName[n];
const PAD = 40;
const lo = A0 - PAD, hi = Math.min(b.n - 1, A1 + PAD);
const raw = [];
for (let f = lo; f <= hi; f++) {
  const { P, Q } = fk(b, f);
  const side = (pre) => ({ a: P[J(pre + 'Ankle')], t: P[J(pre + 'Toe')], S: P[J(pre + 'Shoulder')], E: P[J(pre + 'Elbow')], W: P[J(pre + 'Wrist')], qw: Q[J(pre + 'Wrist')].clone() });
  raw[f] = { hipL: P[J('LeftHip')], hipR: P[J('RightHip')], kneeL: P[J('LeftKnee')], L: side('Left'), R: side('Right'), qh: Q[J('Hips')].clone(), qc: Q[J('Chest4')].clone(), qd: Q[J('Head')].clone() };
}
const legLen = raw[A0].hipL.distanceTo(raw[A0].kneeL) + raw[A0].kneeL.distanceTo(raw[A0].L.a);
const S = LEG / legLen;
const mid = (r) => r.hipL.clone().add(r.hipR).multiplyScalar(0.5);

// left heel strikes in the stretch: the ankle's forward speed falling through 30% of walking speed
function strikesFor(head, vSrc) {
  const z = (f) => raw[f].L.a.clone().applyQuaternion(head).z;
  const spd = (f) => (z(Math.min(hi, f + 3)) - z(Math.max(lo, f - 3))) / (6 * b.dt);
  const out = [];
  for (let f = lo + 4; f < hi - 4; f++) if (spd(f) < 0.3 * vSrc && spd(f - 1) >= 0.3 * vSrc && (!out.length || f - out[out.length - 1] > 30)) out.push(f);
  return out;
}
const headingOf = (f0, f1) => { const d = mid(raw[f1]).sub(mid(raw[f0])); d.y = 0; const len = d.length(); d.normalize(); return { head: new THREE.Quaternion().setFromUnitVectors(d, new THREE.Vector3(0, 0, 1)), vSrc: len / ((f1 - f0) * b.dt) }; };
let { head, vSrc } = headingOf(A0, A1);
const strikes = strikesFor(head, vSrc);
const f0 = strikes[CYC], f1 = strikes[CYC + 1];
if (!f1) throw new Error('no full cycle: strikes ' + strikes);
({ head, vSrc } = headingOf(f0, f1)); // heading and speed of this very cycle
const T = (f1 - f0) * b.dt;
const stride = S * vSrc * T, ds = stride / M, SR = M / T; // metres per cycle, per sample; samples per second of performance
console.log(`Proud_FW frames ${f0} to ${f1} (strikes ${strikes}): scale ${S.toFixed(5)}, cycle ${T.toFixed(3)} s, stride ${stride.toFixed(3)} m, captured speed ${(stride / T).toFixed(2)} m/s`);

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

// ---- pelvis, spine, head: the capture, about its own mean
const pelZraw = cyc((f) => P3(mid(raw[f])).z - line(f)), pelZm = mean(pelZraw);
const pelZ = pelZraw.map((z) => S * (z - pelZm));
const pelXraw = cyc((f) => P3(mid(raw[f])).x), pelXm = mean(pelXraw);
const pelX = pelXraw.map((x) => S * (x - pelXm) * CALM.sway);
const pelY = cyc((f) => mid(raw[f]).y).map((y) => S * y);
const pel = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(hq(raw[f].qh))[c])));
const sp = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(raw[f].qh.clone().invert().multiply(raw[f].qc))[c])));
const hd = ['y', 'x', 'z'].map((c) => demean(cyc((f) => eul(raw[f].qh.clone().invert().multiply(raw[f].qd))[c])));
{ // calm upper body: gains on the WORLD tilt of chest and head (pelvis + own), so a hip drop is taken up by the spine, not passed to the head
  const pP = pel[1].slice(), pR = pel[2];
  pel[1] = pP.map((x) => x * CALM.pelPitch);
  sp[1] = sp[1].map((x, i) => CALM.chest * (pP[i] + x) - pel[1][i]);
  sp[2] = sp[2].map((x, i) => CALM.chest * (pR[i] + x) - pR[i]);
  hd[1] = hd[1].map((x, i) => CALM.head * (pP[i] + x) - pel[1][i]);
  hd[2] = hd[2].map((x, i) => CALM.head * (pR[i] + x) - pR[i]);
}

// ---- feet: pitch, stance windows
const foot = {};
for (const k of ['L', 'R']) {
  const za = cyc((f) => P3(raw[f][k].a).z - line(f)), zt = cyc((f) => P3(raw[f][k].t).z - line(f)), ya = cyc((f) => raw[f][k].a.y);
  const xa = cyc((f) => P3(raw[f][k].a).x).map((x) => S * (x - pelXm));
  const pitch = cyc((f) => { const d = P3(raw[f][k].t).sub(P3(raw[f][k].a)); return Math.atan2(-d.y, d.z); });
  const vf = vSrc * T / M; // body travel per sample, source units
  const W = Math.round(M / 30);
  const rel = (z, i) => ((z[(i + W) % M] - z[(i + M - W) % M]) / (2 * W) + vf) / vf;
  const grounded = Array.from({ length: M }, (_, i) => rel(za, i) < 0.3 || rel(zt, i) < 0.6);
  let best = -1, len = 0;
  for (let i = 0; i < M; i++) if (grounded[i] && !grounded[(i + M - 1) % M]) { let l = 0; while (l < M && grounded[(i + l) % M]) l++; if (l > len) { len = l; best = i; } }
  if (best > M / 2 && k === 'L') best -= M; // the left stance starts at the cycle start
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
  for (let i = F.s + Math.round(n * 0.3); i <= F.s + Math.round(n * 0.55); i++) { hz.push(S * F.za[W_(i)] + ds * i); hx.push(F.xa[W_(i)]); }
  F.zf = mean(hz); F.xf = mean(hx); F.n = n;
  F.place = (i, r) => { const u = stanceAt(r, n, F, i); return { g: F.zf + u.along * fwd[k][1], x: F.xf + u.along * fwd[k][0], y: u.y, roll: u.r, toe: u.toe, lag: u.lag, st: r < 0 ? 1 : r > 0 ? 3 : 2, i }; };
  const out = new Array(M);
  for (let i = F.s; i <= F.e; i++) out[W_(i)] = F.place(i, F.roll[W_(i)]);
  F.out = out;
}
function swing(k) { // the capture's ankle path, its end errors spread across the swing so it leaves and lands exactly
  const F = foot[k], n = F.n, out = F.out;
  const a = out[W_(F.e)], c = out[W_(F.s)];
  const nS = M - n + 1;
  const capG = (i) => S * F.za[W_(i)] + ds * i, capY = (i) => S * F.ya[W_(i)], capX = (i) => F.xa[W_(i)];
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
const zShift = S * pelZm; // feet and pelvis keep the capture's common frame: the foot lands as far ahead of the hips as it did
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
const bump = (k, i) => { let j = W_(i - foot[k].s - 1); if (j > M / 2) j -= M; const u = Math.abs(j) / BW; return u >= 1 ? 0 : Math.cos(u * Math.PI / 2) ** 2; };
const DY = { baseL: 0, baseR: 0, L: 0, R: 0 };
const cL = foot.L.s + foot.L.n * 0.4, wBase = (i) => 0.5 + 0.5 * Math.cos(((i - cL) / M) * 2 * Math.PI); // 1 in the middle of the left stance
const dyAt = (i) => DY.baseL * wBase(i) + DY.baseR * (1 - wBase(i)) + DY.L * bump('L', i) + DY.R * bump('R', i);
const worstIn = (k, test) => { let w = 0, at = 0; for (let i = 0; i < M; i++) if (test(k, i)) { const r = need(k, i, dyAt(i)); if (r > w) { w = r; at = i; } } return { w, at }; };
const solve = (key, test, limit, ks) => { let a = -0.4, c = 0.4; for (let it = 0; it < 40; it++) { DY[key] = (a + c) / 2; if (Math.max(...ks.map((k) => test(k).w)) > limit) c = DY[key]; else a = DY[key]; } DY[key] = a; };
for (let round = 0; round < 6; round++) for (const k of ['L', 'R']) solve('base' + k, (kk) => worstIn(kk, midSt), RLIM, [k]); // per side: the performer dips 2 cm deeper on right steps, which read as a limp
for (const k of ['L', 'R']) solve(k, (kk) => worstIn(kk, early), RMAX, [k]);
const straight = { L: worstIn('L', early).at, R: worstIn('R', early).at };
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
      return [flip(m.E.clone().sub(m.S)), flip(m.W.clone().sub(m.E)), flip(new THREE.Vector3(k === 'L' ? 1 : -1, 0, 0).applyQuaternion(m.qw)), flip(new THREE.Vector3(0, 0, 1).applyQuaternion(m.qw))];
    };
    const p = one(fa), q = one(fa + 1);
    const [dU, dF, f, a] = p.map((v, j) => v.lerp(q[j], u).normalize());
    fr[k] = { dU, dF, f, a };
  }
  track.push(fr);
}
const SH = V(ANCHORS.shoulderL), EL = V(ANCHORS.elbowL), WR = V(ANCHORS.wristL);
const REST_DU = EL.clone().sub(SH).normalize(), REST_DF = WR.clone().sub(EL).normalize();
// The one place the capture is turned down (Job 1 flagged it): the performer's "marching" forearm lifts to level across the belly
// at the end of the forward swing. Elbow bend past ELBOW_KNEE keeps only ELBOW_KEEP of the rest; the swing itself is untouched.
const ELBOW_KNEE = 25 / R2D, ELBOW_KEEP = 0.3;
// The performer's arms are NOT contralateral: the whole arm (upper arm, forearm, elbow bend alike) runs about 21 of 75 frames
// (0.28 cycle) late against the legs, in every straight stretch of the clip, so at each heel strike the hand on the SAME side
// as the front foot is the forward one (foot-hand correlation +0.2; a normal walk, e.g. CMU 35_02, is -0.99). Measured by
// tools/walk-phase.mjs on the BVH itself. The arm table is therefore played ARM_SHIFT samples early, as one piece (both arms keep
// their own relation), which puts the opposite hand forward at the strike. Value picked by sweeping it on the real rig for the
// most negative foot-hand correlation; tools/walk-phase.mjs fails if any step is same-side again.
const ARM_SHIFT = +(process.env.ARM_SHIFT ?? 32);
const elbow = (t) => (t > ELBOW_KNEE ? ELBOW_KNEE + (t - ELBOW_KNEE) * ELBOW_KEEP : t);
// Two poses of the performer that read badly on a slim hero (Job 3 notes): the hand swings in across the belly at the end of
// its forward swing, and the elbow stands out from the body. Both are sideways parts of the arm; the swing fore and aft is
// kept. Own-arm space: +x is away from the body for either arm.
const LU_ = SH.distanceTo(EL), LF_ = EL.distanceTo(WR);
const ELBOW_OUT = { from: EL.x + 0.015, keep: 0.3 }; // elbow further out than this keeps 30% of the rest
const HAND_IN = { from: WR.x - 0.035, keep: 0.25 };   // wrist further in than this keeps 25% of the rest
// A pendulum from the shoulder (Sourabh, 2026-11-11): the performer holds the upper arm nearly still (elbow travels 9 cm) and pumps
// the forearm (elbow bend to 81 degrees), which reads as marching. The upper arm's fore-aft swing is widened and the elbow
// bend turned down further (ELBOW_KNEE, ELBOW_KEEP), so the hand's travel comes from the shoulder.
const SHOULDER_SWING = 1.8;
function shape(u, f) {
  { const z = REST_DU.z + (u.z - REST_DU.z) * SHOULDER_SWING, r = Math.sqrt((1 - z * z) / (u.x * u.x + u.y * u.y)); u.set(u.x * r, u.y * r, z); }
  const ex = SH.x + u.x * LU_;
  if (ex > ELBOW_OUT.from) { u.x = (ELBOW_OUT.from + (ex - ELBOW_OUT.from) * ELBOW_OUT.keep - SH.x) / LU_; const r = Math.sqrt((1 - u.x * u.x) / (u.y * u.y + u.z * u.z)); u.y *= r; u.z *= r; }
  const e = SH.x + u.x * LU_, wx = e + f.x * LF_;
  if (wx < HAND_IN.from) { f.x = (HAND_IN.from + (wx - HAND_IN.from) * HAND_IN.keep - e) / LF_; const r = Math.sqrt((1 - f.x * f.x) / (f.y * f.y + f.z * f.z)); f.y *= r; f.z *= r; }
}
const arms = {};
for (const k of ['L', 'R']) {
  // "arms down" = the mean upper arm over this cycle: the swing stays centred on our rest arm, at its full captured size
  const m = new THREE.Vector3(), mf = new THREE.Vector3();
  for (let i = AP; i < AP + M; i++) { m.add(track[i][k].dU); mf.add(track[i][k].dF); }
  m.normalize(); mf.normalize();
  const C = new THREE.Quaternion().setFromUnitVectors(m, REST_DU);
  const g0 = mf.clone().applyQuaternion(C), g1 = g0.clone(); g1.x = REST_DF.x; g1.normalize();
  const res = solveSide(track, k, { C, Cf: new THREE.Quaternion().setFromUnitVectors(g0, g1), win: AP, shape });
  arms[k] = Array.from({ length: M }, (_, i) => {
    const w = sstep((i - (M - CF)) / CF), A = res[AP + i], B = w > 0 ? res[AP + i - M] : A;
    return [...A.Fu.clone().slerp(B.Fu, w).toArray(), elbow(A.theta + (B.theta - A.theta) * w), A.twist + (B.twist - A.twist) * w, ...A.wrist.clone().slerp(B.wrist, w).toArray()];
  });
  { const src = arms[k]; arms[k] = src.map((_, i) => src[W_(i + ARM_SHIFT)]); } // see ARM_SHIFT
  const th = arms[k].map((r) => r[4] * R2D);
  console.log(k, 'elbow bend', Math.min(...th).toFixed(0), 'to', Math.max(...th).toFixed(0), 'degrees');
}

const r5 = (rows) => rows.map((r) => r.map((x) => +x.toFixed(5)));
const out = {
  source: `100STYLE Proud_FW.bvh frames ${f0} to ${f1}`,
  credit: 'Walk motion adapted from The 100STYLE Dataset, Ian Mason (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/). Retargeted to our rig, stance feet solved.',
  M, T: +T.toFixed(4), stride: +stride.toFixed(5), keys,
  pelvis: r5(pelvis), body: body.map((r) => r.map((x) => +x.toFixed(3))), arms: { L: r5(arms.L), R: r5(arms.R) }, legs: { L: r5(legs.L), R: r5(legs.R) },
};
fs.writeFileSync(process.env.OUT || "src/walk/walkAnime.json", JSON.stringify(out));
console.log('wrote src/walk/walkAnime.json', (fs.statSync('src/walk/walkAnime.json').size / 1024).toFixed(0), 'KB');
