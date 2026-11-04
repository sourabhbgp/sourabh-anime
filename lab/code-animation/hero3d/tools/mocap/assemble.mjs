#!/usr/bin/env node
// Builds a baked clip from CMU BVH segments, per the timeline in timeline.mjs:
//   node tools/mocap/assemble.mjs                     -> src/mocap/clips/assembled.json
//   node tools/mocap/assemble.mjs --preview 19_08 [--from 0 --to 17]  -> clips/_preview.json, the raw clip, both arms
import fs from 'node:fs';
import * as THREE from 'three';
import { FPS, tracksFromBVH, calibrate, solveSide } from './retarget.mjs';
import { parseArgs } from './capture.mjs';
import { TIMELINE } from './timeline.mjs';
import { lowpass, lowpassQuats } from './filters.mjs';

const D = 180 / Math.PI;
const HAND_POSES = ['relaxed', 'open', 'fist', 'point', 'thumbsUp', 'grip'];
const SPINE_K = 0.55, HEAD_K = 0.6; // chest and head follow at reduced strength
const LIM = { spineYaw: 9, spinePitch: 5, spineRoll: 4, yaw: [-23, 28], pitch: 12, roll: 6 };
// low-pass cutoffs in Hz: [still, moving] where a joint has both. Zero phase, -6 dB at the cutoff.
const HZ = { spine: 2, head: 3.5, shoulder: [2.2, 6], forearm: [3, 8], hand: [2.5, 6] };
const FAST = [1.5, 6]; // degrees per frame: below the first a joint counts as still, above the second as moving
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const smoother = (u) => { u = clamp(u, 0, 1); return u * u * u * (u * (6 * u - 15) + 10); };
const median = (a) => [...a].sort((x, y) => x - y)[a.length >> 1];

const loaded = new Map();
function load(id) {
  if (loaded.has(id)) return loaded.get(id);
  const tr = tracksFromBVH(`data/cmu/${id}.bvh`);
  const c = { n: tr.length };
  for (const k of ['L', 'R']) c[k] = solveSide(tr, k, calibrate(tr, k));
  // body is relative to this clip's own usual stance: performers stand and look their own way
  const m = [0, 1, 2].map((i) => [median(tr.map((f) => f.spine[i])), median(tr.map((f) => f.head[i]))]);
  c.body = tr.map((f) => ({ spine: f.spine.map((v, i) => v - m[i][0]), head: f.head.map((v, i) => v - m[i][1]) }));
  loaded.set(id, c);
  return c;
}

/** Sample a clip at a time in seconds, between frames too (rounding to a frame repeats and skips frames, which reads as buzz). mirror swaps the arms. */
function sample(seg, t) {
  const c = load(seg.clip);
  const x = clamp(t * FPS, 0, c.n - 1), f = Math.floor(x), g = Math.min(c.n - 1, f + 1), u = x - f;
  const sgn = seg.mirror ? -1 : 1, L = seg.mirror ? 'R' : 'L', R = seg.mirror ? 'L' : 'R';
  const sp = lerp3(c.body[f].spine, c.body[g].spine, u), hd = lerp3(c.body[f].head, c.body[g].head, u);
  return {
    L: blendArm(c[L][f], c[L][g], u), R: blendArm(c[R][f], c[R][g], u),
    spine: [sgn * sp[0], sp[1], sgn * sp[2]], head: [sgn * hd[0], hd[1], sgn * hd[2]],
  };
}
/** The forearm roll that brings the thumb (hand +Z) as near world up as the arm allows: the data has no thumbs-up, only the arm. */
function thumbUpTwist(p) {
  const Ff = p.Fu.clone().multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -p.theta));
  const u = new THREE.Vector3(0, 1, 0).applyQuaternion(Ff.invert());
  return clamp(Math.atan2(u.x, u.z), -1.75, 1.75);
}
const blendArm = (a, b, w) => ({
  Fu: a.Fu.clone().slerp(b.Fu, w), theta: a.theta + (b.theta - a.theta) * w, twist: a.twist + (b.twist - a.twist) * w, wrist: a.wrist.clone().slerp(b.wrist, w),
});
const lerp3 = (a, b, w) => a.map((v, i) => v + (b[i] - v) * w);

function idleAt(spec, t) { // the idle segment plays there and back, so it never jumps and never runs out
  const { from, to } = spec.idle, len = to - from;
  const u = (t / spec.dur) * 2 * len; // one there-and-back over the whole clip: the loop closes; a few percent slower than captured, idle only
  const s = sample(spec.idle, from + (u < len ? u : 2 * len - u));
  // centred on its own average: the performer was facing a partner, the hero faces the camera
  if (!spec.idle.mean) {
    const m = { spine: [0, 0, 0], head: [0, 0, 0] }, N = Math.round(len * FPS);
    for (let i = 0; i < N; i++) { const b = sample(spec.idle, from + i / FPS); for (const k of ['spine', 'head']) b[k].forEach((v, c) => { m[k][c] += v / N; }); }
    spec.idle.mean = m;
  }
  return { ...s, spine: s.spine.map((v, c) => v - spec.idle.mean.spine[c]), head: s.head.map((v, c) => v - spec.idle.mean.head[c]) };
}

/** Pose keys per side: [time, {weights}]; 4 frames to change, like a real hand. */
function handAt(keys, t) {
  let cur = { relaxed: 1 }, prev = cur, t0 = -9;
  for (const [kt, w] of keys) if (t >= kt) { prev = cur; cur = w; t0 = kt; }
  const u = smoother((t - t0) / (4 / FPS));
  return HAND_POSES.map((n) => (prev[n] || 0) * (1 - u) + (cur[n] || 0) * u);
}

function build(spec) {
  const frames = Math.round(spec.dur * FPS);
  const raw = { L: [], R: [], body: [] };
  for (let i = 0; i < frames; i++) {
    const t = i / FPS;
    const idle = idleAt(spec, t);
    let L = idle.L, R = idle.R, spine = idle.spine, head = idle.head, shrug = 0;
    for (const m of spec.moves) {
      const dur = m.dur ?? m.to - m.from;
      if (t < m.t || t > m.t + dur) continue;
      const w = smoother((t - m.t) / m.fi) * smoother((m.t + dur - t) / m.fo);
      let u = m.from + (t - m.t);
      if (m.pp && u > m.pp[1]) { // a living hold: drift inside the real motion, at a third of its speed
        const span = m.pp[1] - m.pp[0], x = ((u - m.pp[1]) / 3) % (2 * span);
        u = x < span ? m.pp[1] - x : m.pp[0] + (x - span);
      }
      const s = sample(m, u);
      if (m.thetaR) s.R = { ...s.R, theta: s.R.theta + m.thetaR };
      if (m.thumbUpR) s.R = { ...s.R, twist: thumbUpTwist(s.R) };
      if (m.arm !== 'L') R = blendArm(R, s.R, w);
      if (m.arm !== 'R') L = blendArm(L, s.L, w);
      spine = lerp3(spine, s.spine, w); head = lerp3(head, s.head, w);
      if (m.shrug) shrug += m.shrug * w;
    }
    for (const [k, arm] of [['L', L], ['R', R]]) {
      raw[k].push([...arm.Fu.toArray(), arm.theta, arm.twist, ...arm.wrist.toArray(), ...handAt(spec.hands?.[k] || [], t)].map((v) => +v.toFixed(5)));
    }
    const sy = clamp(spine[0] * SPINE_K, -LIM.spineYaw, LIM.spineYaw), sp = clamp(spine[1] * SPINE_K, -LIM.spinePitch, LIM.spinePitch), sr = clamp(spine[2] * SPINE_K, -LIM.spineRoll, LIM.spineRoll);
    const y = clamp(sy + head[0] * HEAD_K, ...LIM.yaw), p = clamp(sp + head[1] * HEAD_K, -LIM.pitch, LIM.pitch), r = clamp(sr + head[2] * HEAD_K, -LIM.roll, LIM.roll);
    raw.body.push([sy, sp, sr, y, p, r, shrug].map((v) => +v.toFixed(3)));
  }
  return { fps: FPS, frames, beats: spec.beats, talk: spec.talk || [-1, -1], mouth: spec.mouth, handPoses: HAND_POSES, credits: spec.credits, raw, anime: animePass(polish(raw)) };
}

const smoothOf = (x, a, b) => { const u = clamp((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u); };
const OPT = { wrap: true }; // the clip loops

/** Heavy filter while a joint is nearly still, light while it travels: kills marker buzz, keeps the snap of a gesture. All zero phase. */
function adaptiveQuats(Q, loHz, hiHz) {
  const lo = lowpassQuats(Q, loHz, FPS, OPT), hi = lowpassQuats(Q, hiHz, FPS, OPT);
  const a = new THREE.Quaternion(), b = new THREE.Quaternion();
  const speed = hi.map((q, i) => a.fromArray(hi[Math.max(0, i - 1)]).angleTo(b.fromArray(q)) * D);
  const w = lowpass(speed.map((v) => smoothOf(v, FAST[0], FAST[1])), 3, FPS, OPT).map((v) => clamp(v, 0, 1));
  return lo.map((q, i) => a.fromArray(q).slerp(b.fromArray(hi[i]), w[i]).toArray());
}
function adaptive(x, loHz, hiHz) {
  const lo = lowpass(x, loHz, FPS, OPT), hi = lowpass(x, hiHz, FPS, OPT);
  const speed = hi.map((v, i) => Math.abs(v - hi[Math.max(0, i - 1)]) * D);
  const w = lowpass(speed.map((v) => smoothOf(v, FAST[0], FAST[1])), 3, FPS, OPT).map((v) => clamp(v, 0, 1));
  return lo.map((v, i) => v + (hi[i] - v) * w[i]);
}

/** Bake-time polish on the final tables, after every blend, so it also rounds off the joins. Strongest on chest and shoulder (they drive the tee). */
function polish(raw) {
  for (const k of ['L', 'R']) {
    const T = raw[k], Fu = adaptiveQuats(T.map((r) => r.slice(0, 4)), HZ.shoulder[0], HZ.shoulder[1]);
    const th = adaptive(T.map((r) => r[4]), HZ.forearm[0], HZ.forearm[1]), tw = adaptive(T.map((r) => r[5]), HZ.forearm[0], HZ.forearm[1]);
    const wr = adaptiveQuats(T.map((r) => r.slice(6, 10)), HZ.hand[0], HZ.hand[1]);
    raw[k] = T.map((r, i) => [...Fu[i], th[i], tw[i], ...wr[i], ...r.slice(10)].map((v) => +v.toFixed(5)));
  }
  const ch = [0, 1, 2, 3, 4, 5].map((c) => lowpass(raw.body.map((b) => b[c]), c < 3 ? HZ.spine : HZ.head, FPS, OPT));
  raw.body = raw.body.map((b, i) => [...ch.map((c) => c[i]), b[6]].map((v) => +v.toFixed(3)));
  return raw;
}

/** Optional key pose version: a pure time remap of the raw tables per limb. Speed minima are the keys; the pose holds there, then
 *  moves along the same arc in the rest of the gap, with the arrival frame unchanged. Played on twos. */
function animePass(raw) {
  const n = raw.body.length;
  const q = new THREE.Quaternion(), p = new THREE.Quaternion();
  const out = {};
  for (const k of ['L', 'R']) {
    const speed = raw[k].map((r, i) => {
      if (!i) return 0;
      const a = raw[k][i - 1];
      return q.fromArray(a).angleTo(p.fromArray(r)) + Math.abs(r[4] - a[4]);
    });
    const sm = speed.map((_, i) => { let s = 0, c = 0; for (let j = -2; j <= 2; j++) if (speed[i + j] !== undefined) { s += speed[i + j]; c++; } return s / c; });
    const keys = [0];
    for (let i = 3; i < n - 3; i++) if (sm[i] <= sm[i - 1] && sm[i] < sm[i + 1] && i - keys[keys.length - 1] >= 6) keys.push(i);
    keys.push(n - 1);
    const map = new Array(n);
    for (let a = 0; a + 1 < keys.length; a++) {
      const i0 = keys[a], i1 = keys[a + 1], hold = Math.round((i1 - i0) * 0.45);
      for (let i = i0; i <= i1; i++) {
        const u = clamp((i - i0 - hold) / (i1 - i0 - hold), 0, 1);
        map[i] = Math.round(i0 + (i1 - i0) * (1 - (1 - u) ** 2.2));
      }
    }
    out[k] = map.map((m, i) => raw[k][m].map((v, c) => (c >= 10 ? raw[k][i][c] : v)));
  }
  out.body = raw.body;
  return out;
}

const { o } = parseArgs(process.argv.slice(2));
const dir = 'src/mocap/clips';
fs.mkdirSync(dir, { recursive: true });
if (o.preview) {
  const id = String(o.preview), c = load(id), from = o.from ?? 0, to = o.to ?? c.n / FPS;
  const spec = { dur: to - from, idle: { clip: id, from, to: to + 0.01 }, moves: [], beats: [], hands: {}, credits: [] };
  fs.writeFileSync(`${dir}/_preview.json`, JSON.stringify(build(spec)));
  console.log('preview', id, from, to);
} else {
  const res = build(TIMELINE);
  fs.writeFileSync(`${dir}/assembled.json`, JSON.stringify(res));
  console.log('assembled', res.frames, 'frames', (fs.statSync(`${dir}/assembled.json`).size / 1024).toFixed(0), 'KB');
}
