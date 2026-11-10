// Every number of the anime-walk shot in one place. Distances in metres, angles in degrees.
import data from '../walk/walkAnime.json';

export const SHOT = {
  walkFrames: 72, closeFrames: 36,
  phase: 0,            // cycle frame shown at shot frame 0
  v: () => data.v,
  startShare: 0.5,     // share of the walk that happens before he reaches the world origin
  // camera: fixed place, long lens, 3/4 to his path. It only turns and zooms.
  camDist: 15, camAz: 35, camH: 1.2,
  fov: 11.5, fovEnd: 9.8,
  lookH: 0.93, lookHEnd: 1.0,
  lead: 0.25, leadEnd: -0.2, // the look-at point runs ahead of him at the start, he catches it up
  // plate: painted from the layout guide (?shot=anime-walk&layout=1&plateview=1)
  plate: '/shot/plate.jpg', plateAspect: 1, plateFov: 13.8, plateLookH: 1.0, plateLookZ: 0,
  wallX: 3.2,
  // light: from picture left, high, a little in front of him (world; he walks along +z, camera on his +x side)
  light: [-0.42, 0.74, 0.52],
  // acting
  lean: 1.5, headYaw: 0, headPitch: -2, gazeX: 0, brow: -0.0006, browBend: 0, blinkAt: [40],
  // finish
  shadowCol: [0.62, 0.60, 0.74], shadowAmt: 0.85,
  rimCol: [1.0, 0.93, 0.78], rimAmt: 0.55, rimDir: [-2.2, -1.6],
  charTint: [1.0, 0.985, 0.96], diffusion: 0.22, grain: 0.035, vignette: 0.18,
  closeup: { src: '/shot/closeup.png', zoom: 1.0, zoomEnd: 1.06, cx: 0.5, cy: 0.5, cxEnd: 0.5, cyEnd: 0.5 },
};
