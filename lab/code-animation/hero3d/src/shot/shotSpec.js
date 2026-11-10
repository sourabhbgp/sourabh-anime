// Every number of the anime-walk shot in one place. Distances in metres, angles in degrees.
// Landscape 16:9 (YouTube long-form film), the walk only: no cut to a close-up.
export const SHOT = {
  w: 1920, h: 1080,
  walkFrames: 72,
  // timing: which samples of the baked cycle become drawings, and how many frames each drawing is held.
  // perStep = drawings in the step that starts on the right heel strike, then the left one. ?timing=<name> overrides.
  timing: 'threes',
  timings: {
    twos: { hold: 2, perStep: [7, 8] },      // 30 frame cycle, the captured tempo (1.25 s)
    threes: { hold: 3, perStep: [5, 5] },    // 30 frame cycle, 5 drawings a step
    twos6: { hold: 2, perStep: [6, 6] },     // 24 frame cycle, 1.25 times faster than performed
    threes6: { hold: 3, perStep: [6, 6] },   // 36 frame cycle, a slower stroll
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
  //   right and down. Measured off the plate's own well and tree shadows (they fall right, a little toward the camera).
  // light: the cel key. A cheat, as in TV anime: the same sun brought round to his front-left so the face stays lit.
  castShear: [0.66, 0.2],
  light: [-0.2, 0.62, 0.76],
  // acting: chest up, head level, hands closed loosely (a strong lead, never slumped)
  lean: -2.5, headYaw: 0, headPitch: 1.5, gazeX: 0, brow: -0.0006, browBend: 0, blinkAt: [40],
  hand: { fist: 0.6 },
  // finish. Colours are display values. Everything here was sampled from the plate (NOTES.md, Job 5).
  shadowCol: [0.50, 0.50, 0.82], shadowAmt: 0.8,   // cast shadow: the plate's violet, mixed in (grass 200,210,127 -> 141,147,177)
  contactAmt: 0.55,                                  // the tight dark under each planted foot
  shadowBlur: 1.2,
  rimCol: [1.0, 0.94, 0.80], rimAmt: 0.5, rimDir: [-2.0, -1.4],
  charTint: [1.0, 0.975, 0.93],                      // warm evening key on the lit tones
  charLift: [0.60, 0.58, 0.80], charLiftAmt: 0.28,   // the plate has no near-black (darkest about 85,85,110): his darks lift toward its violet air
  ink: 1.0,                                          // line weight against the lab default (about 1.5 px here; the plate's lines are about 2 px)
  inkTone: 0.8,                                      // ink = the fill's shadow tone times this (plate: line is the fill at about 0.74)
  charSoft: 0.8,                                     // px: his edges softened to the plate's (a 2.3x upscale, edges about 2 px wide)
  celShade: [0.80, 0.72, 0.92],                      // shadow tone = lit tone times this (the plate's violet shade), blended with the built shadow
  celShadeMix: 0.8,
  teeCel: 0.3,                                      // the tee gets a form shadow on the side away from the key (as built it is always lit, with painted folds)
  diffusion: 0.16, grain: 0.02, vignette: 0.12,
};
