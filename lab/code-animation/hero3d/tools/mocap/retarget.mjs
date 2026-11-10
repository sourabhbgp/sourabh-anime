// Direction-based retarget: performer bone directions in chest space -> our joints, through solvePose, so the result is
// exactly what armRig.apply eats ({Fu, theta, twist, wrist}). Bone lengths are ours; only directions come from the performer.
// Own-arm space: world axes of the rig (x = performer's left, y up, z forward), the right arm mirrored in x.
import * as THREE from 'three';
import { readBVH, fk } from './bvh.mjs';
import { solvePose } from '../../src/anim/armSolve.js';
import { ANCHORS } from '../../src/spec.js';

const V = (a) => new THREE.Vector3(...a);
const S = V(ANCHORS.shoulderL), EL = V(ANCHORS.elbowL), WR = V(ANCHORS.wristL);
const LU = S.distanceTo(EL), LF = EL.distanceTo(WR);
const REST_DU = EL.clone().sub(S).normalize();
const REST_DF = WR.clone().sub(EL).normalize();
const D = Math.PI / 180;
const ID = new THREE.Quaternion();
export const FPS = 24;

const WRIST_MAX = 28 * D;   // firm wrist: the hand never folds further than this from the forearm line
const WRIST_GAIN = 0.7;     // and keeps only part of what the data says (CMU has two wrist markers, no hand detail)
const TWIST_MAX = 100 * D;
// Torso as an elliptic cylinder, chest space, measured on the tee; a little margin for the sleeve and forearm radius.
const TORSO = { ax: 0.215, az: 0.15, cz: -0.01, y0: 0.86, y1: 1.4 };
const HEAD = { c: new THREE.Vector3(0, 1.56, 0), r: 0.135 };

const smoothstep = (x, a, b) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };

/** Gaussian smoothing with per-sample weights; `prior` fills where there is no weight. */
function wsmooth(x, w, sigma, prior = 0, eps = 1e-3) {
  const r = Math.ceil(sigma * 3), k = [];
  for (let i = -r; i <= r; i++) k.push(Math.exp(-0.5 * (i / sigma) ** 2));
  return x.map((_, t) => {
    let a = eps * prior, b = eps;
    for (let i = -r; i <= r; i++) {
      const j = Math.min(x.length - 1, Math.max(0, t + i));
      a += k[i + r] * w[j] * x[j]; b += k[i + r] * w[j];
    }
    return a / b;
  });
}

/** Bone directions and body angles of a BVH clip at 24 fps (each sample averages the source frames it covers). */
export function tracksFromBVH(file) {
  const b = readBVH(file);
  const j = (n) => b.byName[n];
  const per = Math.max(1, Math.round(1 / (FPS * b.dt)));
  const n = Math.floor(b.n / per);
  const side = (pre) => ({ S: j(pre + 'Arm'), E: j(pre + 'ForeArm'), W: j(pre + 'Hand'), F: j(pre + 'HandIndex1'), H: j(pre + 'FingerBase') });
  const sides = { L: side('Left'), R: side('Right') };
  const out = [];
  const q = new THREE.Quaternion(), rel = new THREE.Quaternion(), e = new THREE.Euler();
  for (let i = 0; i < n; i++) {
    const acc = { L: [0, 0, 0, 0].map(() => new THREE.Vector3()), R: [0, 0, 0, 0].map(() => new THREE.Vector3()) };
    let spine = [0, 0, 0], head = [0, 0, 0];
    for (let s = 0; s < per; s++) {
      const { P, Q } = fk(b, i * per + s);
      const qc = Q[j('Spine1')], inv = qc.clone().invert();
      for (const k of ['L', 'R']) {
        const m = sides[k];
        const flip = (v) => { v.applyQuaternion(inv); if (k === 'R') v.x = -v.x; return v.normalize(); };
        acc[k][0].add(flip(P[m.E].clone().sub(P[m.S])));
        acc[k][1].add(flip(P[m.W].clone().sub(P[m.E])));
        acc[k][2].add(flip(P[m.F].clone().sub(P[m.W])));
        acc[k][3].add(flip(new THREE.Vector3(0, 0, 1).applyQuaternion(Q[m.H]))); // thumb side: the skeleton's thumb bones have no length, so it comes from the hand's rotation (T pose: palm down, thumb forward)
      }
      e.setFromQuaternion(rel.copy(Q[j('Hips')]).invert().multiply(qc), 'YXZ');
      spine = [spine[0] + e.y, spine[1] + e.x, spine[2] + e.z];
      e.setFromQuaternion(rel.copy(inv).multiply(Q[j('Head')]), 'YXZ');
      head = [head[0] + e.y, head[1] + e.x, head[2] + e.z];
    }
    const fr = { spine: spine.map((v) => v / per / D), head: head.map((v) => v / per / D) };
    for (const k of ['L', 'R']) { const [dU, dF, f, a] = acc[k].map((v) => v.normalize()); fr[k] = { dU, dF, f, a }; }
    out.push(fr);
  }
  return out;
}

/** The 1 s where the arms hang lowest: its mean upper arm direction is this performer's "arms down". */
export function calibrate(track, side) {
  const W = FPS, h = track.map((fr) => fr[side].dU.y + fr[side].dF.y);
  let best = 0, bv = 1e9;
  for (let i = 0; i + W <= h.length; i += 4) {
    const v = h.slice(i, i + W).reduce((a, b) => a + b, 0);
    if (v < bv) { bv = v; best = i; }
  }
  const m = new THREE.Vector3(), mf = new THREE.Vector3();
  for (let i = best; i < best + W; i++) { m.add(track[i][side].dU); mf.add(track[i][side].dF); }
  m.normalize(); mf.normalize();
  const C = new THREE.Quaternion().setFromUnitVectors(m, REST_DU);
  // The human carrying angle (forearm flares out when hanging) would throw his hands wide of the tee. Take the sideways part of
  // the hanging forearm off, keep its forward bend. Applied in full only with a low elbow: a raised forearm keeps its true line.
  const f0 = mf.clone().applyQuaternion(C), f1 = f0.clone();
  f1.x = REST_DF.x; f1.normalize();
  return { C, Cf: new THREE.Quaternion().setFromUnitVectors(f0, f1), win: best };
}

// Where the elbow points when the data cannot say (arm nearly straight): a fixed field, down and back. No history, so it
// cannot drift, and it only fails for an arm pointing straight behind him.
const POLE_FIELD = new THREE.Vector3(0.15, -0.25, -1).normalize();
const fieldPole = (dW) => POLE_FIELD.clone().addScaledVector(dW, -POLE_FIELD.dot(dW)).normalize();

function pushOut(p) {
  if (p.y < TORSO.y0 || p.y > TORSO.y1) return false;
  const x = p.x / TORSO.ax, z = (p.z - TORSO.cz) / TORSO.az, r = Math.hypot(x, z);
  if (r >= 1) return false;
  p.x = (x / (r || 1)) * TORSO.ax; p.z = TORSO.cz + (z / (r || 1)) * TORSO.az;
  return true;
}
function pushHead(p) {
  const d = p.clone().sub(HEAD.c), l = d.length();
  if (l >= HEAD.r) return false;
  p.copy(HEAD.c).addScaledVector(d.normalize(), HEAD.r);
  return true;
}

/** Keeps a side's bones out of the torso and head. Returns new {dU, dF}. */
function collide(dU, dF) {
  const u = dU.clone(), f = dF.clone();
  const E = S.clone().addScaledVector(u, LU);
  if (pushOut(E)) u.copy(E).sub(S).normalize();
  E.copy(S).addScaledVector(u, LU);
  for (let it = 0; it < 3; it++) {
    for (const s of [0.35, 0.7, 1, 1.45, 1.8]) { // along the forearm, on to the palm and the fingertips
      const P = E.clone().addScaledVector(f, s * LF);
      if (pushOut(P) || pushHead(P)) f.copy(P).sub(E).normalize();
    }
  }
  return { dU: u, dF: f };
}

/** Bone tracks of one side -> per-frame joint values. */
export function solveSide(track, side, { C, Cf, win, shape, rate = 1 }) { // rate: track samples per 24 fps frame (the smoothing widths below are in 24 fps frames) // shape(u, f): optional, reshapes the calibrated bone directions in place before the collision pass
  const n = track.length;
  const dU = [], dF = [];
  for (const fr of track) {
    const raw = { u: fr[side].dU.clone().applyQuaternion(C), f: fr[side].dF.clone().applyQuaternion(C) };
    raw.f.applyQuaternion(ID.clone().slerp(Cf, 1 - smoothstep(raw.u.angleTo(raw.f), 45 * D, 95 * D)));
    if (shape) shape(raw.u, raw.f);
    const c = collide(raw.u, raw.f);
    dU.push(c.dU); dF.push(c.dF);
  }
  // the collision push is per frame; smooth its kinks (zero phase, under 2 frames sigma: timing stays the performer's)
  const sm = (arr) => { const ws = new Array(n).fill(1); const ch = ['x', 'y', 'z'].map((a) => wsmooth(arr.map((v) => v[a]), ws, 1 * rate)); return arr.map((v, i) => new THREE.Vector3(ch[0][i], ch[1][i], ch[2][i]).normalize()); };
  const U = sm(dU), F = sm(dF);

  // swivel: signed angle of the real elbow about the shoulder-wrist line, from the fixed field. Trusted only with a bent arm.
  const phi = [], wt = [], dWs = [];
  for (let i = 0; i < n; i++) {
    const dW = U[i].clone().multiplyScalar(LU).addScaledVector(F[i], LF).normalize();
    dWs.push(dW);
    const off = U[i].clone().addScaledVector(dW, -U[i].dot(dW));
    const p0 = fieldPole(dW);
    const y = dW.clone().cross(p0).dot(off), x = p0.dot(off);
    phi.push(Math.atan2(y, x));
    wt.push(smoothstep(U[i].angleTo(F[i]), 8 * D, 30 * D));
  }
  for (let i = 1; i < n; i++) { while (phi[i] - phi[i - 1] > Math.PI) phi[i] -= 2 * Math.PI; while (phi[i] - phi[i - 1] < -Math.PI) phi[i] += 2 * Math.PI; }
  const phiS = wsmooth(phi, wt, 2 * rate);

  let prevTw = 0;
  const res = [];
  for (let i = 0; i < n; i++) {
    const pole = fieldPole(dWs[i]).applyAxisAngle(dWs[i], phiS[i]);
    const w = S.clone().addScaledVector(U[i], LU).addScaledVector(F[i], LF);
    const fFinger = F[i]; // the roll is solved against the forearm line; wrist flex comes after, from the calibrated finger direction
    const a = track[i][side].a.clone().applyQuaternion(C);
    const across = a.addScaledVector(fFinger, -a.dot(fFinger)).normalize();
    const nrm = across.clone().cross(fFinger).negate(); // palm = -(thumb x fingers) in the left hand frame
    const p = solvePose({ w: w.toArray(), pole: pole.toArray(), n: nrm.toArray() });
    let tw = p.twist;
    while (tw - prevTw > Math.PI) tw -= 2 * Math.PI;
    while (tw - prevTw < -Math.PI) tw += 2 * Math.PI;
    prevTw = tw;
    res.push({ Fu: p.Fu, theta: p.theta, twist: tw, wrist: p.wrist });
  }
  // twist: clamp, then smooth; wrist: reduce and limit
  const ones = new Array(n).fill(1);
  const tw = wsmooth(res.map((r) => Math.max(-TWIST_MAX, Math.min(TWIST_MAX, r.twist))), ones, 1.5 * rate);
  // Wrist: CMU's finger direction has a large fixed offset from the forearm at rest (48 degrees on a hanging arm), so it is read in the
  // forearm's frame and that rest offset is taken off, like the arm calibration. What is left is the real flex, then reduced and limited.
  const id = new THREE.Quaternion(), HAND_Y = new THREE.Vector3(0, -1, 0), XAX = new THREE.Vector3(1, 0, 0), YAX = new THREE.Vector3(0, 1, 0);
  const local = res.map((r, i) => {
    r.twist = tw[i];
    const Ff = r.Fu.clone().multiply(new THREE.Quaternion().setFromAxisAngle(XAX, -r.theta)).multiply(new THREE.Quaternion().setFromAxisAngle(YAX, r.twist));
    return track[i][side].f.clone().applyQuaternion(C).applyQuaternion(Ff.invert());
  });
  const rest = new THREE.Vector3();
  for (let i = win; i < Math.min(n, win + FPS * rate); i++) rest.add(local[i]);
  const toLine = new THREE.Quaternion().setFromUnitVectors(rest.normalize(), HAND_Y);
  const ch = ['x', 'y', 'z'].map((a) => wsmooth(local.map((v) => v[a]), ones, 1.5 * rate));
  res.forEach((r, i) => {
    const v = new THREE.Vector3(ch[0][i], ch[1][i], ch[2][i]).normalize().applyQuaternion(toLine);
    const q = new THREE.Quaternion().setFromUnitVectors(HAND_Y, v);
    const ang = 2 * Math.acos(Math.min(1, Math.abs(q.w)));
    r.wrist = id.clone().slerp(q, ang > 1e-5 ? Math.min(WRIST_GAIN, WRIST_MAX / ang) : 0);
  });
  return res;
}

export { LU, LF, S, TORSO, HEAD };
