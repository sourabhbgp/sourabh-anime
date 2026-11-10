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
  // camera: fixed place, long lens, 3/4 to his path. It only turns and zooms. fov is vertical: he fills about half the frame height.
  camDist: 15, camAz: 35, camH: 1.2,
  fov: 13.4, fovEnd: 12.4,
  lookH: 0.9, lookHEnd: 0.95,
  lead: 0.45, leadEnd: -0.1, // the look-at point runs ahead of him at the start, he catches it up
  // plate: painted from the layout guide (?shot=anime-walk&layout=1). PLACEHOLDER for landscape: the square portrait plate,
  // its sides padded with a mirrored, darkened copy. The plate the landscape shot needs is in NOTES.md (Job 3).
  plate: '/shot/plate.jpg', plateAspect: 1, plateFov: 13.8, plateLookH: 1.0, plateLookZ: 0,
  wallX: 3.2,
  // light: from picture left, high, a little in front of him (world; he walks along +z, camera on his +x side)
  light: [-0.42, 0.74, 0.52],
  // acting: chest up, head level, hands closed loosely (a strong lead, never slumped)
  lean: -2.5, headYaw: 0, headPitch: 1.5, gazeX: 0, brow: -0.0006, browBend: 0, blinkAt: [40],
  hand: { fist: 0.6 },
  // finish
  shadowCol: [0.62, 0.60, 0.74], shadowAmt: 0.85,
  rimCol: [1.0, 0.93, 0.78], rimAmt: 0.55, rimDir: [-2.2, -1.6],
  charTint: [1.0, 0.985, 0.96], diffusion: 0.22, grain: 0.035, vignette: 0.18,
};
