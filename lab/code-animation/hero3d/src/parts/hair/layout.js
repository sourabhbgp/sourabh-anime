// Clump layout. az: 0 = front, +90 = character's LEFT (+X, picture right). el: 90 = top.
// flow: 0 = down the head; at +X side +flow goes toward the back, at -X side -flow goes toward the back.
// The gold eye is the character's RIGHT eye (x < 0, picture left): the fringe sweeps AWAY from it
// toward +X, and the part sits on the gold side so the brow and eye stay clear.

// Hair surface = the real skull (head agent's SDF) pushed out by this volume offset (head-local metres):
// thin at the nape, a little puff at the narrow sides, thickest on top (anime hair has volume).
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export function hairOffset(x, y, z) {
  return 0.006 + 0.022 * sstep(-0.01, 0.1, y) * (1 - 0.45 * sstep(0.03, 0.1, z))
    + 0.01 * sstep(0.04, 0.085, Math.abs(x)) * sstep(-0.04, 0.03, y);
}
// star centre for projections (world)
export const SHELL = { center: [0, 1.56, -0.006] };

// Hairline height (world y) by azimuth: high at the forehead, above the ears, low at the nape.
export function hairlineY(azDeg) {
  const a = Math.abs(azDeg);
  const keys = [[0, 1.66], [35, 1.645], [60, 1.61], [80, 1.585], [100, 1.578], [125, 1.54], [150, 1.505], [180, 1.495]];
  for (let i = 1; i < keys.length; i++) {
    if (a <= keys[i][0]) {
      const [a0, y0] = keys[i - 1], [a1, y1] = keys[i];
      const k = sstep(0, 1, (a - a0) / (a1 - a0));
      return y0 + (y1 - y0) * k;
    }
  }
  return keys[keys.length - 1][1];
}

// Every clump: tapered arched blade. wPow > 1 = triangular taper, t close to w = round cone (spike).
const F = { wPow: 1.25, belly: 0.12, t: 0.007, arch: 0.3 };
const fringe = [
  // part on the gold side: this clump falls out over the gold temple, away from the eye
  { name: 'fringe_goldTemple', az: -40, el: 72, flow: -28, len: 0.12, w: 0.03, lift: 0.016, curl: -12 },
  // main sweep toward +X across the forehead, shingled, ragged tip lengths
  { name: 'fringe_1', az: -20, el: 78, flow: 16, len: 0.13, w: 0.032, lift: 0.008, curl: 8 },
  { name: 'fringe_1b', az: -8, el: 74, flow: 22, len: 0.115, w: 0.022, lift: 0.007, curl: 10 },
  { name: 'fringe_1c', az: -1, el: 72, flow: 22, len: 0.105, w: 0.02, lift: 0.007, curl: 10 },
  { name: 'fringe_2', az: 4, el: 78, flow: 24, len: 0.155, w: 0.034, lift: 0.008, curl: 12 },
  { name: 'fringe_2b', az: 16, el: 74, flow: 26, len: 0.125, w: 0.024, lift: 0.009, curl: 14 },
  { name: 'fringe_3', az: 26, el: 76, flow: 28, len: 0.15, w: 0.033, lift: 0.011, curl: 16 },
  { name: 'fringe_4', az: 46, el: 70, flow: 24, len: 0.13, w: 0.03, lift: 0.016, curl: 16 },
  // the one strand that falls between the eyes
  { name: 'fringe_betweenEyes', az: -10, el: 68, flow: 4, len: 0.14, w: 0.011, t: 0.005, lift: 0.01, liftPow: 3, curl: 10, curlEnd: -10, wPow: 1.0 },
].map((c) => ({ ...F, ...c }));

// spike ring: short cones rooted high, flowing outward and lifting fast, so their tips break the
// silhouette all round (the messy lifted look) instead of a smooth helmet line
const K = { wPow: 1.2, belly: 0.1, liftPow: 1.1, arch: 0.2 };
const spikes = [
  // [az, el, flow, len, w, lift, curl]  (ring round the top, tips point out and up)
  [-160, 62, -6, 0.09, 0.03, 0.024, -8],
  [-125, 62, 10, 0.085, 0.028, 0.03, 10],
  [-92, 68, -14, 0.08, 0.026, 0.044, -6],
  [-64, 74, -22, 0.08, 0.026, 0.036, -12, 0.9],
  [62, 74, 20, 0.08, 0.026, 0.036, 12, 0.9],
  [94, 68, 12, 0.085, 0.027, 0.044, 8],
  [128, 62, -10, 0.085, 0.028, 0.03, -10],
  [162, 62, 8, 0.09, 0.03, 0.024, 6],
  // crest: spikes over the top that diverge (left, right, back-left, back-right) so no single tuft
  [-40, 84, -125, 0.08, 0.028, 0.034, -10],
  [45, 82, 130, 0.08, 0.028, 0.034, 12],
  [-150, 80, 30, 0.08, 0.028, 0.026, 8],
  [150, 80, -30, 0.08, 0.028, 0.026, -8],
  // forelock: rises off the top-front before the fringe falls
  [-10, 88, 6, 0.07, 0.03, 0.014, 6],
].map(([az, el, flow, len, w, lift, curl, liftPow], i) => ({ ...K, name: 'spike_' + (i + 1), az, el, flow, len, w, t: w * 0.5, lift, curl, ...(liftPow ? { liftPow } : {}) }));

// sides: short, flaring above the ears, one spike sticking out at the temple
const S = { wPow: 1.2, belly: 0.12, t: 0.008, arch: 0.3 };
const sideL = [
  { name: 'side_temple', az: 66, el: 52, flow: 10, len: 0.09, w: 0.026, lift: 0.024, liftPow: 1.3, curl: 10 },
  { name: 'side_mid', az: 92, el: 50, flow: 14, len: 0.085, w: 0.03, lift: 0.018, curl: 8 },
  { name: 'side_back', az: 118, el: 46, flow: 16, len: 0.095, w: 0.03, lift: 0.016, curl: 6 },
];
function mirror(c, side, tweak = {}) {
  return { ...c, az: -c.az, flow: -c.flow, curl: -(c.curl || 0), curlEnd: -(c.curlEnd || 0), name: c.name + side, ...tweak };
}
const sides = [
  ...sideL.map((c) => ({ ...c, name: c.name + '_L' })),
  mirror(sideL[0], '_R', { el: 50, len: 0.085 }),
  mirror(sideL[1], '_R', { len: 0.09 }),
  mirror(sideL[2], '_R', { len: 0.09 }),
].map((c) => ({ ...S, ...c }));

// back: two rows down to the nape, tips flick out
const B = { wPow: 1.2, belly: 0.12, t: 0.009, arch: 0.3 };
const back = [];
[140, 180, 220].forEach((az, i) => {
  back.push({ name: 'back_upper_' + (i + 1), az, el: 42, flow: (az - 180) * -0.2, len: 0.13, w: 0.038, lift: 0.018, curl: [-6, 4, 6][i] });
});
[158, 202].forEach((az, i) => {
  back.push({ name: 'back_lower_' + (i + 1), az, el: 6, flow: (az - 180) * -0.3, len: 0.075, w: 0.034, lift: 0.014, curl: i ? 8 : -8 });
});
[122, 238].forEach((az, i) => {
  back.push({ name: 'back_side_' + (i + 1), az, el: 18, flow: i ? 10 : -10, len: 0.08, w: 0.026, lift: 0.014, curl: i ? 6 : -6 });
});

export const CLUMPS = [...back.map((c) => ({ ...B, ...c })), ...sides, ...spikes, ...fringe];

// angel-ring shine: a row of short strokes across the front-top crest
export const SHINE_BAND = { az0: -62, az1: 66, el: 57, band: 2.6, teeth: 10, toothLen: 7 };
