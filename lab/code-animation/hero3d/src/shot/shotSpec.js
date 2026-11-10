// Every number of the anime-walk shot in one place. Distances in metres, angles in degrees.
// Landscape 16:9 (YouTube long-form film), the walk only: no cut to a close-up.
export const SHOT = {
  w: 1920, h: 1080,
  walkFrames: 72,
  // timing: which samples of the baked cycle become drawings, and how many frames each drawing is held.
  // perStep = drawings in the step that starts on the right heel strike, then the left one. ?timing=<name> overrides.
  timing: 'twos',
  timings: {
    twos: { hold: 2, perStep: [7, 7] },      // 28 frame cycle, the captured tempo (1.16 s), as the old walk was shown
    threes: { hold: 3, perStep: [5, 5] },    // 30 frame cycle, 5 drawings a step, a touch slower
  },
  startShare: 0.5,     // share of the walk that happens before he reaches the world origin
  // camera: fixed place, 3/4 to his path. It only turns and zooms, on ones. It is DERIVED from the plate (animeWalk.js):
  // the path's two edges meet on the horizon at plate x = pathVP, so that is the vanishing point of his walk line; the
  // angle between the plate's axis and his path is atan((pathVP - plateW / 2) / plateFocal), and the slope of the path's
  // centre line on the plate fixes side distance = camH * cos(angle) / pathSlope. Free numbers: plateFocal, camH, camZ.
  camH: 1.4, camZ: 9.2,   // eye height; how far down his line (+z, ahead of him) the camera stands
  fov: 17.3, fovEnd: 16.7, // vertical. 17.3 shows the plate 1:1 (1080 of its rows); he is 44% of the frame at the start, 53% at the end
  lookH: 1.02, lookHEnd: 1.0,
  lead: 0.5, leadEnd: -0.15, // the look-at point runs ahead of him at the start, he catches it up
  // plate: painted fantasy village (Job 4), 2:1. Numbers in plate pixels, y from the top (JOB4.md).
  plate: '/shot/plate-fantasy.jpg', plateRev: 5, plateW: 4096, plateH: 2048,
  plateFocal: 3547,   // px: the full plate read as 60 degrees wide (a judgement, the plate was not drawn from a 3D guide)
  plateHorizon: 1122, // the plate is shifted, not pitched, so this row sits at eye height
  pathVP: 5960,       // where the path's far and near edges meet (on the horizon row)
  pathSlope: 0.126,   // centre line of the path: px down per px left of pathVP
  wallX: 3.2,         // layout guide only
  // light. The plate's sun is upper left and a little BEHIND the scene. Two directions (world; he walks along +z):
  // castShear: his cast shadow, laid in as a compositor does: a point H px above the ground line lands H * [x, y] px to the
  //   right and down. Direction from the plate's own well and tree shadows; length from look 07 (about 0.55 of his height).
  // light: the cel key. A cheat, as in TV anime: the same sun brought round to his front-left so the face stays lit.
  castShear: [0.52, 0.16], castFat: 0.05, // castFat: the shadow is thickened across its fall by this share of the point's height (look 07 paints it with body)
  light: [-0.2, 0.62, 0.76],
  // acting: chest up, head level, hands closed loosely (a strong lead, never slumped)
  lean: -2.5, headYaw: 0, headPitch: 1.5, gazeX: 0, brow: -0.0006, browBend: 0, blinkAt: [40],
  hand: { fist: 0.6 },
  // finish: look 07, "coloured lines with tinted shadows" (public/looks/07-coloured-line-tinted-shadow.png; NOTES.md, Job 10).
  // Colours are display values, measured on that image by row scans.
  // The look per fill: lit tone, shadow tone (shifted toward violet), ink (a dark tone of the fill, never black), optional light strip.
  // Skin has no lit entry on purpose: the locked skin colour stays as built, its warmth comes from charTint.
  look: {
    skin: { shade: [0.82, 0.70, 0.90], ink: 0x4e1c0a, hi: 0xffd9a6, hiAmt: 1, hiEdge: 0.52 }, // 07: lit fda568, shadow c8705d, strip fcd098, ink 571b04
    tee: { lit: 0x36457f, shadow: 0x2a2e6e, ink: 0x1d2352, thresh: 0.3 },                      // 07: 344279 / 2c3074, lines 222e69
    trim: { lit: 0xf6b733, shadow: 0xd08425, ink: 0x4a2f28 },                                  // 07: fdc036 / d38726, lines 3a292d
    hair: { lit: 0x413d4b, shadow: 0x25212d, ink: 0x15121b, band: 0x625d6f, bandEl: 0.78, bandW: 0.09, bandTeeth: 9, thresh: 0.05 },      // 07: 3e3841 / 2c2a36, band 5b585b
    shorts: { lit: 0x453a44, shadow: 0x2d2538, ink: 0x221820 },                                // 07: 443840 / 2e2538, lines 2c1c21
    sole: { lit: 0xf3f0fa, shadow: 0xa9a4d8, ink: 0x4f58a4 },                                  // 07: d8cfee / 9e9cd3, lines 505aa7
    strap: { lit: 0x2c3486, shadow: 0x1a2168, ink: 0x161a4e },                                 // 07: 2a2c74 / 172173
  },
  ink: 1.6, inkLightThin: 0.25, inkUnder: 0.6,       // line weight against the lab default (07: about 2 px at 1080), thinner toward the key, heavier underneath
  charSoft: 0.35,                                    // px: his edges softened a touch (07 is crisp)
  charTint: [1.12, 1.06, 0.99], charSat: 1.05,       // warm peach key on his lit tones only (split tone); his saturation
  charLift: [0.60, 0.58, 0.80], charLiftAmt: 0,      // no milky lift: 07's darks are deep violet-charcoal set per fill above, not greyed in the comp
  plateSat: 1.32, plateGamma: 1.12,                   // the plate brought toward 07's richer village (07 path e8bbb5, grass d1cf60, sky 73a0ee)
  rimCol: [1.0, 0.86, 0.66], rimAmt: 0, rimDir: [-2.0, -1.4], // the comp rim is off: it painted over the key-side line. The light strip is in the cel now (look.skin.hi)
  // cast shadow: 07's is a hard-edged, saturated violet shape, short and attached at the feet (07: path e8bbb5 -> 6860b0)
  shadowCol: [0.43, 0.42, 0.80], shadowAmt: 1.0,
  contactAmt: 0.35,                                  // the tight dark under each planted foot
  shadowBlur: 0.5,
  diffusion: 0.05, grain: 0.012, vignette: 0.06,
};
