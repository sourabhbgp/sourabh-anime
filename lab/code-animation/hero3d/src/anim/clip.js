// The test clip as data and pure functions of time. No Three.js here, no state: poseAt(t) is the whole performance.
// Angles in degrees. Signs: yaw + = face turns to picture right, pitch + = chin down, roll + = top of the head to
// picture left. Gaze x + = picture right, y + = up.
export const FPS = 24;
export const DUR = 13.5; // seconds; every curve ends where it starts, so the loop has no jump
export const FRAMES = FPS * DUR;

export const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
export const smooth = (u) => { u = clamp(u, 0, 1); return u * u * (3 - 2 * u); };
const ease = (u) => { u = clamp(u, 0, 1); return u * u * u * (u * (6 * u - 15) + 10); }; // slow out, slow in
const f = (n) => n / FPS;

/** One move: 0 before t0, amount after. Goes a little past the target and settles (over = fraction of amount). */
export function move(t, t0, dur, amount, over = 0.05) {
  const u = (t - t0) / dur;
  if (u <= 0) return 0;
  const settle = u > 0.72 && u < 1.7 ? Math.sin(Math.PI * smooth((u - 0.72) / 0.98)) : 0;
  return amount * (ease(u) + over * settle);
}
/** A there-and-back bump: 0 at t0, peak in the middle, 0 at t0 + dur. */
export function bump(t, t0, dur, amount) {
  const u = (t - t0) / dur;
  return u <= 0 || u >= 1 ? 0 : amount * Math.sin(Math.PI * u) ** 2;
}
/** Quick hit, slower decay (speech beats). */
export function beat(t, t0, rise, fall, amount) {
  if (t <= t0) return 0;
  const a = t - t0;
  return a < rise ? amount * smooth(a / rise) : amount * (1 - smooth((a - rise) / fall));
}
/** Smooth curve through [t, v] keys. */
export function keys(t, ks) {
  for (let i = 1; i < ks.length; i++) {
    if (t <= ks[i][0]) {
      const [t0, v0] = ks[i - 1], [t1, v1] = ks[i];
      return v0 + (v1 - v0) * (0.5 - 0.5 * Math.cos(Math.PI * (t - t0) / (t1 - t0)));
    }
  }
  return ks[ks.length - 1][1];
}
const wave = (t, cycles, phase = 0) => Math.sin(2 * Math.PI * (cycles * t / DUR + phase)); // whole cycles: loops

// ---------------------------------------------------------------- head moves
const EYE_LEAD = f(3); // eyes go 3 frames before the head
const TURNS = [ // start, duration, yaw change
  [2.25, 0.54, 28],   // look picture right
  [3.34, 0.5, -28],   // back
  [4.02, 0.54, -23],  // look picture left (less than the other side: more and the fringe crosses the gold iris)
  [4.98, 0.5, 23],    // back
];
const NOD = 5.62;
const TILT_ON = 6.0, TILT_OFF = 9.42;

// ---------------------------------------------------------------- talking
const TALK_F = 152; // first talking frame (even, so ?twos=1 keeps every mouth)
// [cell, frames, stress]. A made-up Hinglish line for rhythm only: phrases, then a real pause on the closed mouth.
const SPEECH = [
  ['ee', 4, 1], ['oh', 4], ['neutral', 8],
  ['aa', 4], ['neutral', 2], ['ee', 4, 1], ['oh', 4], ['aa', 4], ['ih', 4], ['neutral', 2], ['ou', 6], ['neutral', 12],
  ['aa', 4, 1], ['ee', 4], ['aa', 4], ['neutral', 2], ['aa', 4, 0.7], ['ih', 2], ['aa', 4],
];
const TIMELINE = []; // { f0, f1, cell, stress }
{ let fr = TALK_F; for (const [cell, n, stress] of SPEECH) { TIMELINE.push({ f0: fr, f1: fr + n, cell, stress: stress || 0 }); fr += n; } }
const TALK_END = TIMELINE[TIMELINE.length - 1].f1;

// ---------------------------------------------------------------- the big laugh
const LAUGH_F = 238; // anticipation starts here
export const LAUGH_T = f(LAUGH_F - 2);
const LAUGH_BACK = 244; // the head starts to tip back
const LAUGH_END = 270;  // the head starts to come down
const ARC_ON = 246, ARC_OFF = 284; // eyes squeezed into happy arcs
// The ha-ha-ha: frame, strength. Spacing 4 and 6 frames = about 5 per second, on even frames so ?twos=1 keeps them.
const HA = [[248, 1], [252, 0.9], [258, 0.72], [262, 0.52], [268, 0.34]];
// Mouth: opens to the laugh on each ha, a little less between them, then closes into the warm smile.
const LAUGH_MOUTH = [
  ['relaxed', 240, 244], ['happy', 244, 248], ['laugh', 248, 250], ['laughMid', 250, 252], ['laugh', 252, 256], ['laughMid', 256, 258],
  ['laugh', 258, 260], ['laughMid', 260, 262], ['laugh', 262, 266], ['laughMid', 266, 272], ['happy', 272, 284], ['relaxed', 284, 318],
];
for (const [cell, f0, f1] of LAUGH_MOUTH) TIMELINE.push({ f0, f1, cell, stress: 0 });
// Lids around the arcs: narrowing before, softly opening after. [frame, open]
const LAUGH_LIDS = [[LAUGH_F, 1], [243, 0.68], [244, 0.36], [245, 0.12], [ARC_ON, 0], [ARC_OFF - 1, 0], [ARC_OFF, 0.5], [286, 0.8], [290, 0.92], [298, 1]];
function lids(fr) {
  for (let i = 1; i < LAUGH_LIDS.length; i++) {
    const [a, va] = LAUGH_LIDS[i - 1], [b, vb] = LAUGH_LIDS[i];
    if (fr >= a && fr <= b) return va + (vb - va) * (fr - a) / (b - a);
  }
  return 1;
}
function laughPitch(t) { return move(t, f(LAUGH_F), 0.24, 5, 0) + move(t, f(LAUGH_BACK), 0.3, -23, 0.06) + move(t, f(LAUGH_END), 0.7, 18, 0.04); }
function bounce(t) { let b = 0; for (const [fr, a] of HA) b += beat(t, f(fr), f(1.6), f(3.2), a); return b; }
const STRESSES = TIMELINE.filter((s) => s.stress).map((s) => ({ t: f(s.f0), a: s.stress }));

// ---------------------------------------------------------------- blinks (start frame; irregular on purpose)
const BLINK_SHAPE = [0.62, 0.22, 0, 0, 0.34, 0.72, 0.93]; // 2 closing, 2 closed, 3 opening
const BLINKS = [20, 41, 49, 55, 99, 124, 172, 201, 305];       // 41 + 49 double blink; 55 and 99 ride the big turns

// ---------------------------------------------------------------- eye darts: [time, yaw target change, up change]
const SACCADES = [
  [0.95, 5, 1], [1.42, -8, -1.5], [1.86, 3, 0.5],                 // alive
  [TURNS[0][0] - EYE_LEAD, 33, 0], [3.02, -5, 2], [TURNS[1][0] - EYE_LEAD, -28, -2], // right and back
  [TURNS[2][0] - EYE_LEAD, -28, 0], [4.62, 4, -2], [TURNS[3][0] - EYE_LEAD, 24, 2],  // left and back
  [7.25, 2.5, 0], [7.7, -2.5, 0], [8.75, -2, 0.8], [9.5, 2, -0.8],                   // small darts while talking
];

const BREATH = [ // 0 empty, 1 full. A quick breath before he talks, a catch breath in the pause.
  [0, 0], [1.45, 1], [3.2, 0.06], [4.55, 0.95], [5.75, 0.12], [6.22, 1], [7.82, 0.42], [8.1, 0.82], [9.72, 0.15],
  [10.12, 1], [11.9, 0.2], [12.5, 0.55], [DUR, 0], // a big breath in, the laugh empties it, one sigh after
];

function yawMoves(t) {
  let y = 0;
  for (const [t0, d, a] of TURNS) y += move(t, t0, d, a);
  return y + move(t, f(LAUGH_BACK), 0.35, 5) + move(t, f(LAUGH_END + 2), 0.7, -5, 0);
}
function rollMoves(t) {
  return move(t, TILT_ON, 0.5, 5) + move(t, TILT_OFF, 0.5, -5) + move(t, f(LAUGH_BACK + 2), 0.35, -3.5) + move(t, f(LAUGH_END + 2), 0.7, 3.5, 0);
}
function nod(t) { return move(t, NOD, 0.2, 8, 0) + move(t, NOD + 0.2, 0.34, -8, 0.14); }
function arcDip(t) { let p = 0; for (const [t0, d, a] of TURNS) p += bump(t, t0, d, Math.abs(a) * 0.12); return p; } // the head dips through a turn
/** Follow with lag: the mean of the curve over the last `win` seconds, `lag` seconds ago. */
function follow(fn, t, lag, win) {
  let s = 0;
  for (let i = 0; i < 6; i++) s += fn(t - lag - win * i / 5);
  return s / 6;
}

function talking(t) { return smooth((t - f(TALK_F) + 0.2) / 0.3) * (1 - smooth((t - f(TALK_END)) / 0.3)); }

/** Whole pose at time t (seconds). frame = the 24 fps frame index the drawn cells use. */
export function poseAt(t, frame) {
  t = ((t % DUR) + DUR) % DUR;
  const fr = frame ?? Math.round(t * FPS);
  const talk = talking(t);

  // speech beats: chin dips on a stress, a small alternating sideways motion, brows lift
  let beatPitch = 0, beatYaw = 0, brow = 0;
  STRESSES.forEach((s, i) => {
    beatPitch += beat(t, s.t - f(1), f(3), f(9), 2.6 * s.a);
    beatYaw += beat(t, s.t - f(1), f(4), f(12), (i % 2 ? -1.8 : 1.8) * s.a);
    brow += beat(t, s.t - f(2), f(2), f(10), 0.0019 * s.a);
  });

  const sway = 1 + 0.6 * talk;
  const yaw = yawMoves(t) + beatYaw + sway * (0.7 * wave(t, 2, 0.1) + 0.35 * wave(t, 5, 0.3));
  const ha = bounce(t);
  const pitch = nod(t) + arcDip(t) + beatPitch + laughPitch(t) + 3.2 * ha + 0.5 * wave(t, 3, 0.6) + 0.6 * talk * wave(t, 7, 0.2);
  const roll = rollMoves(t) + 0.45 * wave(t, 2, 0.7) + 0.3 * talk * wave(t, 6, 0.1);

  // body follows: shoulders about 20% of the head, a few frames late, lower and slower than the head
  const spineYaw = 0.21 * follow(yawMoves, t, f(2), f(5)) + 0.12 * wave(t, 2, 0.02);
  const spinePitch = 0.1 * follow(nod, t, f(2), f(3)) + 0.22 * follow(laughPitch, t, f(2), f(3));
  const spineRoll = 0.14 * follow(rollMoves, t, f(3), f(5)) - 0.035 * follow(yawMoves, t, f(2), f(5));

  const breath = keys(t, BREATH);

  // gaze: the eye holds a target in the world; what the iris shows is target minus where the head points
  let eyeYaw = 0, eyeUp = 0;
  for (const [t0, a, b] of SACCADES) { eyeYaw += move(t, t0, f(2), a, 0); eyeUp += move(t, t0, f(2), b, 0); }
  const gazeX = clamp((eyeYaw - yawMoves(t)) / 38, -0.9, 0.9);
  const gazeY = clamp((eyeUp + (nod(t) + arcDip(t)) * 0.8) / 22, -0.6, 0.6); // eyes stay up when the chin dips

  // blink: frame based, so ?twos=1 and the smooth cut both pass through the closed lid
  let open = 1;
  for (const b of BLINKS) {
    const i = fr - b;
    if (i >= 0 && i < BLINK_SHAPE.length) open = BLINK_SHAPE[i];
  }

  open = Math.min(open, lids(fr));
  const arc = fr >= ARC_ON && fr < ARC_OFF ? 1 : 0;
  brow += 0.0032 * smooth((fr - LAUGH_BACK + 2) / 4) * (1 - smooth((fr - ARC_OFF + 4) / 20)) + 0.0006 * ha;
  const browBend = 0.25 * smooth((fr - LAUGH_BACK + 2) / 4) * (1 - smooth((fr - ARC_OFF + 4) / 20));

  let cell = 'neutral';
  for (const s of TIMELINE) if (fr >= s.f0 && fr < s.f1) cell = s.cell;

  return { yaw, pitch, roll, spineYaw, spinePitch, spineRoll, breath, gazeX, gazeY, open, arc, cell, brow, browBend, ha };
}

export const ANIM_CLIP = { FPS, DUR, FRAMES, poseAt, buttons: [['laugh', LAUGH_T]] };
