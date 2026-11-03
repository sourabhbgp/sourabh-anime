// Clump layout. az: 0 = front, +90 = character's LEFT (+X, picture right). el: 90 = top.
// flow: 0 = down the head; at +X side +flow goes toward the back, at -X side -flow goes toward the back.
// The gold eye is the character's RIGHT eye (x < 0, picture left): the fringe sweeps AWAY from it
// toward +X, and the part sits on the gold side so the brow and eye stay clear.

// Hair surface = the real skull (head agent's SDF) pushed out by this volume offset (head-local metres):
// thin at the nape, a little puff at the narrow sides, thickest on top (anime hair has volume).
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export function hairOffset(x, y, z) {
  // Round 3 (match the master): big hair. Thick dome on top, a wide mass at the sides above the ears
  // (the master's hair is about half his silhouette), thin over the forehead and at the nape.
  const top = 0.025 * sstep(0.0, 0.11, y) * (1 - 0.55 * sstep(0.03, 0.1, z));
  const side = 0.016 * sstep(0.03, 0.08, Math.abs(x)) * sstep(0.0, 0.05, y) * (1 - 0.6 * sstep(0.04, 0.1, z));
  return 0.006 + top + side;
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

// Round 3: clumps are AIMED: root on the scalp (az, el), tip at a world point read off the master drawing
// in the front 'match' view (x, y), with a depth z chosen so the 3/4, side and back views stay believable.
// [name, az, el, tipX, tipY, tipZ, w, bulge]
const A = { wPow: 1.35, belly: 0.12, arch: 0.25, root: 0.004 };
const aimed = (list, extra = {}) => list.map(([name, az, el, x, y, z, w, bulge = 0.18]) => ({
  ...A, name, az, el, tip: [x, y, z], w, t: w * (extra.tk ?? 0.3), bulge, ...extra,
}));

// top of the burst: spikes up and out past the crown
const top = aimed([
  ['top_upL', -30, 80, -0.09, 1.735, -0.005, 0.05, 0.2],
  ['top_up', 0, 88, -0.03, 1.757, -0.025, 0.052, 0.2],
  ['top_upR', 30, 82, 0.07, 1.752, -0.01, 0.048, 0.2],
  ['top_R', 60, 72, 0.118, 1.692, -0.005, 0.046, 0.2],
  ['top_L', -60, 72, -0.138, 1.69, -0.01, 0.046, 0.2],
], { tk: 0.36 });

// sides: spikes that burst out past the head on both sides, lower tufts drop by the ears (ears stay visible)
const sides = aimed([
  // roots low on the side mass so the spikes burst OUT (flick up), not hang down
  ['side_L1', -80, 52, -0.163, 1.665, -0.025, 0.044, 0.06],
  ['side_L2', -96, 34, -0.17, 1.622, -0.015, 0.044, 0.06],
  ['side_L3', -90, 22, -0.16, 1.584, -0.005, 0.044, 0.06],
  ['side_L4', -84, 22, -0.14, 1.56, 0.005, 0.042, 0.08],
  ['side_L5', -66, 40, -0.11, 1.556, 0.04, 0.036],
  ['side_R1', 80, 52, 0.15, 1.668, -0.025, 0.044, 0.06],
  ['side_R2', 96, 34, 0.158, 1.622, -0.015, 0.044, 0.06],
  ['side_R3', 90, 22, 0.143, 1.568, -0.005, 0.044, 0.06],
  ['side_R4', 92, 24, 0.128, 1.545, 0.0, 0.044, 0.08],
  ['side_R5', 70, 40, 0.095, 1.55, 0.05, 0.04],
], { bulgeUp: -0.12, tk: 0.32 });

// back: volume continues round the head, tips flick out at the nape
const back = aimed([
  ['back_L', -150, 40, -0.08, 1.518, -0.125, 0.05],
  ['back_C', 180, 40, 0.0, 1.505, -0.14, 0.054],
  ['back_R', 150, 40, 0.08, 1.518, -0.125, 0.05],
  ['back_upL', -128, 58, -0.16, 1.61, -0.11, 0.05],
  ['back_upR', 128, 58, 0.16, 1.61, -0.11, 0.05],
  ['back_crown', 180, 72, 0.0, 1.685, -0.165, 0.054],
]);

// fringe: big clumps from the top-front sweep DOWN and toward the gold side (picture left), as in the
// master. They frame the gold eye but never cover the iris (iris: x -0.066..-0.03, y 1.53..1.566).
const fringe = aimed([
  ['fringe_betweenEyes', 26, 72, -0.012, 1.538, 0.12, 0.03, 0.1],
  ['fringe_goldBrow', 22, 80, -0.052, 1.578, 0.114, 0.062, 0.12],
  ['fringe_goldMid', 32, 80, -0.028, 1.572, 0.118, 0.05, 0.12],
  ['fringe_goldOuter', 6, 82, -0.074, 1.542, 0.102, 0.042, 0.12],
  ['fringe_left', -18, 76, -0.124, 1.588, 0.068, 0.046, 0.14],
  // two diagonal clumps from the brown side crossing the forehead toward the gold side
  ['fringe_goldFill', 40, 74, -0.04, 1.586, 0.115, 0.05, 0.08],
  ['fringe_diag', 46, 70, 0.0, 1.566, 0.12, 0.036, 0.06],
  ['fringe_center', 22, 80, 0.008, 1.618, 0.112, 0.042, 0.12],
  ['fringe_brownTemple', 50, 66, 0.096, 1.574, 0.072, 0.04, 0.14],
]);

export const CLUMPS = [...back, ...sides, ...top, ...fringe];

// shine: the master only has soft grey sheen on the clumps; a short subtle band on the crown
export const SHINE_BAND = { az0: -50, az1: 40, el: 70, band: 1.6, teeth: 7, toothLen: 4 };
