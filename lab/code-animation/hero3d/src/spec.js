// Shared contract for every part. Units: metres. +Y up, character faces +Z (toward the front camera).
// Origin = ground between the feet. Every part agent builds INSIDE these anchors so the parts meet.
// Inspired by our hero (yellow-eyed 19-year-old, Bengaluru), NOT an exact copy of the master face.

export const H = 1.72; // total height to the top of the hair
export const HEAD = 0.235; // chin to crown (hair adds ~0.03 on top). Anime proportion ~7.3 heads.

export const ANCHORS = {
  // head: sphere-ish skull centred here; chin at headCenter.y - 0.125
  headCenter: [0, 1.555, 0],
  chin: [0, 1.43, 0.06],
  neckTop: [0, 1.445, -0.005],
  neckBase: [0, 1.38, -0.01],
  shoulderL: [0.175, 1.34, -0.01], // L = character's left = picture RIGHT in the front view
  shoulderR: [-0.175, 1.34, -0.01],
  elbowL: [0.215, 1.09, -0.02],
  elbowR: [-0.215, 1.09, -0.02],
  wristL: [0.235, 0.855, 0.0],
  wristR: [-0.235, 0.855, 0.0],
  hip: [0, 0.93, 0],
  hipL: [0.09, 0.9, 0],
  hipR: [-0.09, 0.9, 0],
  kneeL: [0.095, 0.5, 0.01],
  kneeR: [-0.095, 0.5, 0.01],
  ankleL: [0.095, 0.08, -0.01],
  ankleR: [-0.095, 0.08, -0.01],
};

// Face placement on the head (front of skull is +Z). Eyes sit on the face surface at these points.
export const FACE = {
  eyeY: 1.548, // eye centre height
  eyeX: 0.048, // half distance between eye centres
  eyeW: 0.05, // eye opening width (big anime eyes)
  eyeH: 0.042,
  browY: 1.59,
  noseY: 1.505,
  mouthY: 1.468,
  faceFrontZ: 0.105, // approx Z of the face surface at eye level (part agents measure the real head)
};

// Two-tone cel colours: [lit, shadow]. Hexes from brand/characters/lead/README.md.
export const COLORS = {
  skin: [0xdb9868, 0x9e5d39], // round 4: sampled from the master (lit #db9868, neck/face shade #a05f3b..#8f5635)
  skinMid: 0xb67448, // soft side shade toward the silhouette (master cheek edge #ca875a to #ac6b43)
  skinHairShade: 0x8f5635, // hair shade on the forehead under the fringe (master deepest face shade)
  hair: [0x2a2c33, 0x121216], // lighter cool black so clumps read against the ink lines
  hairShine: 0x4a4f5c,
  eyeGold: 0xeaa81a, // character's RIGHT eye (picture LEFT in the front view)
  eyeBrown: 0x663928, // character's LEFT eye
  eyeWhite: [0xffffff, 0xd9d4e6],
  line: 0x1a1210, // ink outline colour (hair, clothes, eyes; master jaw line #190f0a)
  lineSkinOuter: 0x2c160c, // ink on skin silhouettes (very dark warm brown)
  lineSkin: 0x6a3921, // interior skin lines: neck, collarbones, ear folds (master #6a3921)
  tee: [0x1f2c52, 0x141c38], // navy oversized ringer tee
  teeTrim: [0xe0a52a, 0xb07d18], // mustard collar and sleeve cuffs
  shorts: [0x1d1d22, 0x111114],
  shoe: [0xf2efe8, 0xc9c4b8], // plain white canvas shoes (our call)
  sole: [0xd8d2c4, 0xa9a294],
  slipperSole: [0xf1f0f0, 0xbcbec8], // approved chappal (training refs 39-56): white rubber, navy thong strap and thin navy base
  slipperStrap: [0x1d3268, 0x121f47],
  mouth: [0x7a2f2a, 0x5a1f1c],
  bg: 0xefe2c8,
};

// Outline thickness in metres (inverted hull). Head and hands thinner, body thicker.
// Round 4: about 60% of round 3. outline() in toon.js also scales with the shot (distExp: 0 = metres, 1 = screen
// constant, refFrameH = frame height in metres where the value is used as given), thins toward the light and adds
// weight on undersides. head.js's own skull shell uses LINE.head as plain metres.
export const LINE = { body: 0.0028, head: 0.0019, detail: 0.0012, refFrameH: 0.55, distExp: 0.3, lightThin: 0.2, underBoost: 0.75 };
