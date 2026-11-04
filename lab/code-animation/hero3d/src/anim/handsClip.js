// The hands test: one continuous performance, waist up. Everything is a pure function of time, like clip.js.
// He is strong and calm: pose to pose, power from the shoulder, firm stops. Each joint has its own timing: upper arm first,
// elbow 2 frames later, forearm turn and hand 2.5 frames later, fingers last. Wrists stay in line with the forearm unless a pose needs otherwise.
// Poses are in own-arm space: world metres, +x away from the body on that arm's side; the right arm is the mirror.
import * as THREE from 'three';
import { FPS, clamp, smooth, move, beat, keys } from './clip.js';
import { solvePose } from './armSolve.js';

export { FPS };
export const DUR = 18.25;
export const FRAMES = Math.round(FPS * DUR);
const f = (n) => n / FPS;
const D = Math.PI / 180;
const wave = (t, cycles, phase = 0) => Math.sin(2 * Math.PI * (cycles * t / DUR + phase));

const P = (hand, spec) => ({ ...solvePose(spec), hand });
export const POSES = {
  rest: P({ relaxed: 1 }, { w: [0.235, 0.855, 0], pole: [0.1, 0, -1], n: [-1, 0.08, 0] }),
  wave: P({ open: 0.75, relaxed: 0.25 }, { w: [0.2, 1.33, 0.2], pole: [0.06, -0.98, 0.16], n: [0.05, 0, 1] }),
  point: P({ point: 1 }, { w: [0.235, 1.2, 0.3], pole: [0.2, -0.95, -0.2], f: [0.52, 0.12, 0.85], n: [-0.5, -0.82, 0.2] }),
  thumb: P({ thumbsUp: 1 }, { w: [0.125, 1.19, 0.25], pole: [0.2, -0.95, -0.2], n: [-0.85, 0, -0.5] }),
  chin: P({ grip: 1 }, { w: [0.07, 1.36, 0.2], pole: [0.08, -0.98, 0.1], f: [-0.2, 0.8, -0.56], n: [-0.35, -0.5, -0.8] }),
  talkA: P({ relaxed: 0.85, open: 0.15 }, { w: [0.185, 1.08, 0.28], pole: [0.15, -0.97, -0.2], n: [-0.9, 0.4, 0.1] }),
  talkB: P({ relaxed: 0.85, open: 0.15 }, { w: [0.16, 1.11, 0.29], pole: [0.15, -0.97, -0.2], n: [-0.9, 0.4, 0.1] }),
  shrug: P({ relaxed: 0.6, open: 0.4 }, { w: [0.265, 1.05, 0.2], pole: [0.1, -0.97, -0.2], n: [-0.35, 0.9, 0.25] }),
};

// [start, duration, pose]. Raises take 0.36 s (9 frames at the upper arm).
const MOVES = {
  R: [[1.3, 0.36, 'wave'], [2.98, 0.42, 'rest'], [6.5, 0.36, 'thumb'], [7.8, 0.42, 'rest'], [11.5, 0.36, 'talkA'], [13.7, 0.26, 'talkB'], [15.85, 0.42, 'rest'],
    [16.6, 0.3, 'shrug'], [17.3, 0.42, 'rest']],
  L: [[4.2, 0.36, 'point'], [5.6, 0.42, 'rest'], [8.7, 0.42, 'chin'], [10.6, 0.42, 'rest'], [11.5, 0.36, 'talkB'], [13.7, 0.26, 'talkA'], [15.85, 0.42, 'rest'],
    [16.6, 0.3, 'shrug'], [17.3, 0.42, 'rest']],
};

const WAVE0 = 1.85, LEG = f(5); // out, across, out, home: 2 swings from the elbow, wrist straight
const WAVE_LEGS = [[0, 1], [1, -2], [2, 2], [3, -1]];
const TAP = 4.85, BOB = 7.0;
const TALK_F = 288;
const SPEECH = [
  ['aa', 4, 1], ['neutral', 2], ['ee', 4], ['oh', 4], ['neutral', 8],
  ['ih', 4], ['aa', 4, 1], ['neutral', 2], ['oh', 4], ['ee', 4], ['aa', 4, 0.7], ['neutral', 12],
  ['ee', 4, 1], ['ou', 4], ['aa', 4], ['ih', 2], ['neutral', 2], ['aa', 4, 1], ['oh', 4], ['ih', 4], ['ou', 6],
];
const TIMELINE = [];
{ let fr = TALK_F; for (const [cell, n, s] of SPEECH) { TIMELINE.push({ f0: fr, f1: fr + n, cell, stress: s || 0 }); fr += n; } }
const STRESSES = TIMELINE.filter((s) => s.stress).map((s) => ({ t: f(s.f0), a: s.stress }));
for (const [cell, f0, f1] of [['relaxed', 30, 74], ['relaxed', 156, 192], ['relaxed', 400, 430]]) TIMELINE.push({ f0, f1, cell, stress: 0 });

const BLINK_SHAPE = [0.62, 0.22, 0, 0, 0.34, 0.72, 0.93];
const BLINKS = [14, 25, 76, 98, 130, 150, 190, 232, 262, 300, 340, 372, 398, 425];
const SACCADES = [ // [time, yaw target change, up change]
  [0.6, 3, 0.5], [1.05, -3, -0.5],
  [4.05, 28, 0], [5.5, -28, 0],
  [6.6, 0, -6], [7.2, 0, 6],
  [9.0, -13, 9], [10.5, 13, -9],
  [12.8, 2, 0], [13.3, -2, 0], [14.6, -2, 0.6], [15.2, 2, -0.6],
];
const BREATH = [[0, 0], [1.2, 0.9], [2.8, 0.15], [4.1, 0.9], [5.6, 0.2], [6.4, 0.9], [7.9, 0.15], [9.1, 0.85], [10.7, 0.2], [11.8, 1],
  [13.5, 0.45], [13.8, 0.85], [15.8, 0.15], [16.7, 0.9], [17.6, 0.15], [DUR, 0]];

/** 0 to 1 window: rises over [a, b], falls over [c, d]. */
const env = (t, a, b, c, d) => smooth((t - a) / (b - a)) * (1 - smooth((t - c) / (d - c)));

/** Fast out, firm stop: quick start, no long ease at either end, a short settle. over = overshoot as a fraction of the move. */
function fire(u, over = 0) {
  if (u <= 0) return 0;
  const e = u >= 1 ? 1 : 1 - (1 - u ** 1.35) ** 3;
  return e + (u > 0.8 && u < 1.5 ? over * Math.sin(Math.PI * (u - 0.8) / 0.7) : 0);
}

function armAt(side, t) {
  const list = MOVES[side];
  const seg = (time) => {
    let i = -1;
    for (let k = 0; k < list.length; k++) if (time >= list[k][0]) i = k;
    if (i < 0) return { a: POSES.rest, b: POSES.rest, u: 1, t0: -9, dur: 1 };
    return { a: POSES[i ? list[i - 1][2] : 'rest'], b: POSES[list[i][2]], u: (time - list[i][0]) / list[i][1], t0: list[i][0], dur: list[i][1] };
  };
  const su = seg(t), se = seg(t - f(2)), sh = seg(t - f(2.5));
  const Fu = su.a.Fu.clone().slerp(su.b.Fu, Math.min(1, fire(su.u)));
  const ang = su.a.Fu.angleTo(su.b.Fu);
  if (ang > 0.05 && su.u > 0.8 && su.u < 1.5) Fu.slerp(su.b.Fu, 1); // overshoot goes on the elbow only: the shoulder stops dead
  const theta = se.a.theta + (se.b.theta - se.a.theta) * fire(se.u, 0.018);
  const k = Math.min(1, fire(sh.u));
  const twist = sh.a.twist + (sh.b.twist - sh.a.twist) * k;
  const wrist = sh.a.wrist.clone().slerp(sh.b.wrist, k);
  // fingers: straight to relaxed as the move starts, the pose's fingers only in the last 3 frames, so nothing flares on the way
  const ks = smooth((t - su.t0) / f(3)), ke = smooth((t - (su.t0 + su.dur)) / f(3));
  const hand = {};
  const add = (w, m) => { for (const [n, v] of Object.entries(w)) hand[n] = (hand[n] || 0) + v * m; };
  add(su.a.hand, 1 - ks); add({ relaxed: 1 }, ks * (1 - ke)); add(su.b.hand, ks * ke);
  return { Fu, theta, twist, wrist, hand, swing: null };
}

const ZAX = new THREE.Vector3(0, 0, 1);

export function poseAt(t, frame) {
  t = ((t % DUR) + DUR) % DUR;
  const fr = frame ?? Math.round(t * FPS);
  const L = armAt('L', t), R = armAt('R', t);

  // wave: firm, from the elbow, hand and forearm as one piece
  let sw = 0;
  for (const [i, d] of WAVE_LEGS) sw += d * fire((t - WAVE0 - i * LEG) / LEG);
  if (sw) R.swing = new THREE.Quaternion().setFromAxisAngle(ZAX, 10 * D * sw);

  // accents are at the elbow: one short hit each
  L.theta -= 5 * D * beat(t, TAP, f(2), f(4), 1);
  R.theta += (6 * beat(t, BOB, f(2), f(4), 1)) * D;

  let beatPitch = 0, brow = 0, hb = 0;
  STRESSES.forEach((s) => {
    beatPitch += beat(t, s.t - f(1), f(2), f(7), 1.4 * s.a);
    brow += beat(t, s.t - f(2), f(2), f(8), 0.0012 * s.a);
    hb += beat(t, s.t - f(1), f(2), f(5), s.a);
  });
  L.theta -= 5 * D * hb; R.theta -= 5 * D * hb;

  // ---- the body: chest goes first (2 frames before the arm), small, then holds. Head steady except where he looks.
  const E = { wv: [1.2, 1.42, 2.9, 3.2], pt: [4.08, 4.34, 5.52, 5.85], th: [6.4, 6.62, 7.72, 8], ch: [8.6, 8.92, 10.52, 10.85], tk: [11.4, 11.62, 15.78, 16.05], sg: [16.52, 16.76, 17.22, 17.5] };
  const wv = env(t, ...E.wv), pt = env(t, ...E.pt), th = env(t, ...E.th), ch = env(t, ...E.ch), tk = env(t, ...E.tk), sg = env(t, ...E.sg);

  const yawHead = 22 * pt + 4 * ch;
  const yaw = yawHead + 0.25 * wave(t, 3, 0.1);
  const pitch = 2 * ch + 1.5 * th + beatPitch + 0.3 * wave(t, 4, 0.6);
  const roll = -3 * ch + 0.2 * wave(t, 3, 0.7);
  const spineYaw = 1.8 * wv + 3 * pt + 1.6 * th - 1.5 * ch;
  const spineRoll = -0.5 * wv + 0.3 * pt - 0.4 * ch;
  const spinePitch = -0.6 * (wv + pt + th + tk);

  brow += 0.0026 * sg;

  let eyeYaw = 0, eyeUp = 0;
  for (const [t0, a, b] of SACCADES) { eyeYaw += move(t, t0, f(2), a, 0); eyeUp += move(t, t0, f(2), b, 0); }
  const gazeX = clamp((eyeYaw - yawHead) / 38, -0.9, 0.9);
  const gazeY = clamp((eyeUp + 2 * ch) / 22, -0.6, 0.7);

  let open = 1;
  for (const b of BLINKS) { const i = fr - b; if (i >= 0 && i < BLINK_SHAPE.length) open = BLINK_SHAPE[i]; }
  let cell = 'neutral';
  for (const s of TIMELINE) if (fr >= s.f0 && fr < s.f1) cell = s.cell;

  return {
    yaw, pitch, roll, spineYaw, spinePitch, spineRoll, breath: keys(t, BREATH), gazeX, gazeY, open, arc: 0, cell,
    brow, browBend: 0.1 * sg, ha: 0, shrug: 0.6 * sg, arms: { L, R },
  };
}

export const BEAT_T = [['wave', 1.1], ['point', 4], ['thumb', 6.3], ['chin', 8.5], ['talk', 11.3], ['shrug', 16.4]];
export const HANDS_CLIP = { FPS, DUR, FRAMES, poseAt, buttons: BEAT_T };
