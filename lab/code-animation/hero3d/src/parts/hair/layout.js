// Clump layout. az: 0 = front, +90 = character's LEFT (+X, picture right). el: 90 = top.
// flow: 0 = down the head; at +X side +flow goes toward the back, at -X side -flow goes toward the back.
// The gold eye is the character's RIGHT eye (x < 0, picture left): the fringe sweeps AWAY from it
// toward +X, and the part sits on the gold side so the brow and eye stay clear.

// Hair surface = the real skull (head agent's SDF) pushed out by this volume offset (head-local metres):
// thin at the nape, a little puff at the narrow sides, thickest on top (anime hair has volume).
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export function hairOffset(x, y, z) {
  // crown dome: thickest over the top-back, less over the forehead, little at the sides (narrow head)
  return 0.006 + 0.03 * sstep(0.0, 0.11, y) * (1 - 0.5 * sstep(0.03, 0.1, z))
    + 0.004 * sstep(0.04, 0.085, Math.abs(x)) * sstep(-0.04, 0.03, y);
}
// star centre for projections (world)
export const SHELL = { center: [0, 1.56, -0.006] };

// Hairline height (world y) by azimuth: high at the forehead, above the ears, low at the nape.
export function hairlineY(azDeg) {
  const a = Math.abs(azDeg);
  const keys = [[0, 1.668], [35, 1.655], [60, 1.61], [80, 1.585], [100, 1.578], [125, 1.54], [150, 1.505], [180, 1.495]];
  for (let i = 1; i < keys.length; i++) {
    if (a <= keys[i][0]) {
      const [a0, y0] = keys[i - 1], [a1, y1] = keys[i];
      const k = sstep(0, 1, (a - a0) / (a1 - a0));
      return y0 + (y1 - y0) * k;
    }
  }
  return keys[keys.length - 1][1];
}

// Every clump: a broad arched blade with a bold pointed tip. wPow > 1 = triangular taper.
// Round 2: ~21 chunky clumps instead of 35 thin ones (anime hair = few big shapes).
const F = { wPow: 1.45, belly: 0.1, t: 0.011, arch: 0.28 };
const fringe = [
  // part on the gold side: this clump falls out over the gold temple, away from the eye
  { name: 'fringe_goldTemple', az: -44, el: 74, flow: -14, len: 0.11, w: 0.04, lift: 0.008, curl: -6 },
  // four broad pointed wedges falling DOWN over the forehead with a slight sweep toward +X;
  // tips spaced so skin shows between them
  { name: 'fringe_1', az: -24, el: 80, flow: 4, len: 0.15, w: 0.044, lift: 0.006, curl: 4 },
  { name: 'fringe_2', az: 0, el: 80, flow: 10, len: 0.165, w: 0.048, lift: 0.007, curl: 6 },
  { name: 'fringe_3', az: 25, el: 78, flow: 16, len: 0.15, w: 0.046, lift: 0.009, curl: 8 },
  { name: 'fringe_4', az: 50, el: 72, flow: 20, len: 0.125, w: 0.042, lift: 0.012, curl: 10 },
  // the one strand that falls between the eyes, ends at eye level
  { name: 'fringe_betweenEyes', az: -9, el: 70, flow: 2, len: 0.175, w: 0.014, t: 0.006, lift: 0.01, liftPow: 3, curl: 6, curlEnd: -8, wPow: 1.0 },
].map((c) => ({ ...F, ...c }));

// crown dome: broad clumps rooted near the top that lift off and point outward and up in different
// directions, so the top reads as a rounded messy dome with spikes
const K = { wPow: 1.4, belly: 0.15, liftPow: 1.25, arch: 0.25 };
const crown = [
  // [name, az, el, flow, len, w, lift, curl]
  // [name, az, el, flow, len, w, lift, curl, liftPow]
  ['crown_front', -5, 86, 8, 0.07, 0.05, 0.024, 8, 1.2],
  // two short spikes poking up out of the dome so the top outline is messy, not smooth
  ['crown_spikeL', 70, 84, 175, 0.06, 0.034, 0.03, 10, 0.9],
  ['crown_spikeR', -75, 82, -170, 0.06, 0.034, 0.03, -10, 0.9],
  ['crown_frontL', 40, 80, 150, 0.075, 0.046, 0.032, 14, 1.0],
  ['crown_frontR', -50, 80, -150, 0.075, 0.046, 0.032, -14, 1.0],
  ['crown_top', 180, 86, 0, 0.085, 0.054, 0.036, 6, 1.1],
  ['crown_backL', 135, 74, -12, 0.09, 0.05, 0.024, -10, 1.3],
  ['crown_backR', -135, 74, 12, 0.09, 0.05, 0.024, 10, 1.3],
].map(([name, az, el, flow, len, w, lift, curl, liftPow]) => ({ ...K, name, az, el, flow, len, w, t: w * 0.32, lift, curl, liftPow }));

// sides: swept DOWN and BACK, close to the head (narrow silhouette), tips stop above the ears
const S = { wPow: 1.4, belly: 0.12, t: 0.011, arch: 0.3 };
const sideL = [
  { name: 'side_temple', az: 70, el: 58, flow: 38, len: 0.1, w: 0.044, lift: 0.014, liftPow: 1.6, curl: 8 },
  { name: 'side_back', az: 112, el: 52, flow: 30, len: 0.1, w: 0.046, lift: 0.016, curl: 6 },
];
function mirror(c, side, tweak = {}) {
  return { ...c, az: -c.az, flow: -c.flow, curl: -(c.curl || 0), curlEnd: -(c.curlEnd || 0), name: c.name + side, ...tweak };
}
const sides = [
  ...sideL.map((c) => ({ ...c, name: c.name + '_L' })),
  mirror(sideL[0], '_R', { el: 56, len: 0.095 }),
  mirror(sideL[1], '_R', { len: 0.105 }),
].map((c) => ({ ...S, ...c }));

// back: broad clumps down to a short nape, tips flick out a little
const B = { wPow: 1.4, belly: 0.12, t: 0.012, arch: 0.3 };
const back = [
  { name: 'back_upper_1', az: 145, el: 44, flow: 8, len: 0.13, w: 0.052, lift: 0.02, curl: -6 },
  { name: 'back_upper_2', az: 180, el: 46, flow: 0, len: 0.135, w: 0.056, lift: 0.022, curl: 4 },
  { name: 'back_upper_3', az: 215, el: 44, flow: -8, len: 0.13, w: 0.052, lift: 0.02, curl: 6 },
  { name: 'back_lower_1', az: 160, el: 8, flow: 6, len: 0.075, w: 0.046, lift: 0.014, curl: -8 },
  { name: 'back_lower_2', az: 200, el: 8, flow: -6, len: 0.075, w: 0.046, lift: 0.014, curl: 8 },
].map((c) => ({ ...B, ...c }));

export const CLUMPS = [...back, ...sides, ...crown, ...fringe];

// angel-ring shine band across the front-top
export const SHINE_BAND = { az0: -62, az1: 66, el: 57, band: 2.6, teeth: 8, toothLen: 8 };
