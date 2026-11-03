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
  skin: [0xd69467, 0xa96540],
  hair: [0x2a2c33, 0x121216], // lighter cool black so clumps read against the ink lines
  hairShine: 0x4a4f5c,
  eyeGold: 0xeaa81a, // character's RIGHT eye (picture LEFT in the front view)
  eyeBrown: 0x663928, // character's LEFT eye
  eyeWhite: [0xffffff, 0xd9d4e6],
  line: 0x1a1210, // ink outline colour
  tee: [0x1f2c52, 0x141c38], // navy oversized ringer tee
  teeTrim: [0xe0a52a, 0xb07d18], // mustard collar and sleeve cuffs
  shorts: [0x1d1d22, 0x111114],
  shoe: [0xf2efe8, 0xc9c4b8], // plain white canvas shoes (our call)
  sole: [0xd8d2c4, 0xa9a294],
  mouth: [0x7a2f2a, 0x5a1f1c],
  bg: 0xefe2c8,
};

// Outline thickness in metres (inverted hull). Head and hands thinner, body thicker.
export const LINE = { body: 0.0045, head: 0.003, detail: 0.0018 };
