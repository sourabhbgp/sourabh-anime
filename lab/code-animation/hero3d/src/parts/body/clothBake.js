// Cloth signals baked per frame from the clip, so nothing driven by the arm reads a raw angle and nothing keeps state at seek
// time: the same frame always gives the same cloth. Everything here runs once at load, over the whole loop.
//   - fades and lifts: arm angle through a zero-phase, wrapped Gaussian, then the shape function, then smoothed again
//   - lag: a damped spring on the arm rotation, run round the loop twice so the loop closes; cloth trails and settles
// body.js has no clock, so frames are found by exact match on the shoulder pose (armRig writes Fu * up0Inv). A pose that is not
// in the table (debug ?pose, still views) falls back to the plain formulas and no lag.
import * as THREE from 'three';
import { makeMocapClip } from '../../mocap/mocapClip.js';
import { HANDS_CLIP } from '../../anim/handsClip.js';
import { WALK_CYCLE } from '../../walk/walkClip.js';

const DOWN = new THREE.Vector3(0, -1, 0);
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

function gauss(x, sigma) {
  const r = Math.ceil(sigma * 3), n = x.length, k = [];
  for (let i = -r; i <= r; i++) k.push(Math.exp(-(i * i) / (2 * sigma * sigma)));
  const sum = k.reduce((a, v) => a + v, 0);
  return x.map((_, f) => { let s = 0; for (let i = -r; i <= r; i++) s += k[i + r] * x[(f + i + n * 8) % n]; return s / sum; });
}

// Damped spring on a quaternion track (components, hemisphere aligned), two passes so the state at frame 0 is the loop's own.
function springTrack(Q, fps, omega, zeta) {
  const n = Q.length, sub = 4, dt = 1 / fps / sub;
  const x = Q[n - 1].toArray(), v = [0, 0, 0, 0], out = new Array(n);
  for (let pass = 0; pass < 2; pass++) {
    for (let f = 0; f < n; f++) {
      const t = Q[f].toArray();
      if (t[0] * x[0] + t[1] * x[1] + t[2] * x[2] + t[3] * x[3] < 0) for (let i = 0; i < 4; i++) t[i] = -t[i];
      for (let s = 0; s < sub; s++) for (let i = 0; i < 4; i++) {
        v[i] += (omega * omega * (t[i] - x[i]) - 2 * zeta * omega * v[i]) * dt;
        x[i] += v[i] * dt;
      }
      out[f] = new THREE.Quaternion(x[0], x[1], x[2], x[3]).normalize();
    }
  }
  return out;
}

// Rotation that takes the arm to its lagged pose, softly limited so the cloth can trail but never leave the arm.
function limitedDelta(arm, lag, limit) {
  const d = lag.clone().multiply(arm.clone().invert());
  if (d.w < 0) d.set(-d.x, -d.y, -d.z, -d.w);
  const ang = 2 * Math.acos(Math.min(1, d.w));
  if (ang < 1e-5) return new THREE.Quaternion();
  const axis = new THREE.Vector3(d.x, d.y, d.z).normalize();
  return new THREE.Quaternion().setFromAxisAngle(axis, limit * Math.tanh(ang / limit));
}

const keyOf = (l, r) => [l.x, l.y, l.z, l.w, r.x, r.y, r.z, r.w].map((v) => v.toFixed(5)).join();

/** Returns null when this view has no arm clip. up0Inv: inverse of upperArmL's rest rotation; rest: its rest direction. */
export function bakeCloth(up0Inv, rest) {
  if (typeof location === 'undefined') return null;
  const q = new URLSearchParams(location.search), view = q.get('view');
  if (q.has('noclothbake')) return null;
  const clip = view === 'mocap' ? makeMocapClip(q) : view === 'hands' ? HANDS_CLIP : view === 'walk' ? WALK_CYCLE : null;
  if (!clip) return null;
  const { FPS, FRAMES, poseAt } = clip;
  const S = { L: [], R: [] }, frameOf = new Map();
  for (let f = 0; f < FRAMES; f++) {
    const arms = poseAt(f / FPS, f).arms;
    if (!arms) return null;
    const l = arms.L.Fu.clone().multiply(up0Inv), r0 = arms.R.Fu.clone().multiply(up0Inv);
    const r = new THREE.Quaternion(r0.x, -r0.y, -r0.z, r0.w);
    S.L.push(l); S.R.push(r);
    frameOf.set(keyOf(l, r), f);
  }
  // Held poses (the hands clip) repeat, so a pose no longer names one frame: such a clip keeps the plain formulas.
  if (frameOf.size < FRAMES) return null;
  const T = { frameOf, side: {} };
  const v = new THREE.Vector3();
  const raises = {};
  for (const k of ['L', 'R']) {
    const own = k === 'L' ? S.L : S.R.map((q2) => new THREE.Quaternion(q2.x, -q2.y, -q2.z, q2.w));
    const angle = gauss(own.map((qq) => v.copy(rest).applyQuaternion(qq).angleTo(DOWN)), 4);
    const raise = gauss(angle.map((a) => sstep(1.05, 1.75, a)), 4);
    const lag = springTrack(S[k], FPS, 16, 0.75);
    raises[k] = raise;
    T.side[k] = {
      raise,
      lift: gauss(angle.map((a) => sstep(0.9, 1.6, a)), 4),
      down: gauss(angle.map((a) => 1 - sstep(0.45, 0.75, a)), 4),
      up: gauss(angle.map((a) => sstep(0.85, 1.15, a)), 4),
      helperDelta: S[k].map((a, f) => limitedDelta(a, lag[f], 0.12)),
      sleeveDelta: S[k].map((a, f) => limitedDelta(a, lag[f], 0.06)),
    };
  }
  T.top = gauss(raises.L.map((a, f) => Math.max(a, raises.R[f])), 4);
  T.find = (l, r) => frameOf.get(keyOf(l, r));
  return T;
}
