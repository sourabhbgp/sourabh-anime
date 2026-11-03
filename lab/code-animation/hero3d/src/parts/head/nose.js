// OWNER: nose agent. Everything for the nose: its geometry term in the head SDF (bridge + tip + underside,
// used by sdf.js), the region where the skull's ink is switched off around it, the front-view drawing (decal)
// and how both change with the camera angle. head.js calls buildNose() and updateNoseForCamera(); sdf.js calls
// noseSDF(); head.js's skull build calls noseInkMask().
import { makeCanvasTex, conformPatch, decal, hex, SKIN_SH, smooth } from './decal.js';
import { smin, ellipsoid, capsule } from './sdf.js';

// ---------------------------------------------------------------- geometry (head-local metres, +Z = front)
// anime nose: a thin bridge capsule down to a small pointed tip, plus an underside capsule back to the lip
// (pointed profile). k = how softly it blends into the face.
export const NOSE_SHAPE = {
  a: [0, -0.006, 0.0995], b: [0, -0.0485, 0.1115], r: 0.0024,
  tip: [0, -0.0495, 0.1105], tipR: [0.0028, 0.0028, 0.0034],
  under: [0, -0.0565, 0.1015], underR: 0.0022, k: 0.0045,
};

/** Signed distance to the nose alone; sdf.js blends it into the face with smin(d, noseSDF, NOSE_SHAPE.k). */
export function noseSDF(x, y, z) {
  const N = NOSE_SHAPE;
  let dn = smin(capsule(x, y, z, ...N.a, ...N.b, N.r), ellipsoid(x, y, z, ...N.tip, ...N.tipR), 0.003);
  dn = smin(dn, capsule(x, y, z, ...N.tip, ...N.under, N.underR), 0.003);
  return dn;
}

// ---------------------------------------------------------------- ink around the nose
// Region (head-local) where the skull's ink is OFF in the front view and fades in as the head turns.
export const NOSE_INK_REGION = { c: [0, -0.029, 0.108], r: [0.02, 0.042, 0.016] };
/** 0..1 mask per skull vertex position p (flat-topped: fully off over the whole nose, quick falloff). */
export function noseInkMask(p) {
  const { c, r } = NOSE_INK_REGION;
  const dn = Math.hypot((p[0] - c[0]) / r[0], (p[1] - c[1]) / r[1], (p[2] - c[2]) / r[2]);
  return Math.exp(-Math.pow(dn, 8));
}

// ---------------------------------------------------------------- front-view drawing
export const NOSE_PATCH = { w: 0.03, h: 0.04, cy: -0.035 }; // head-local centre y; covers -0.055..-0.015
/** Front nose (master): a shadow wedge down the picture-left side of the bridge, widening to the tip, and one
 *  short warm-brown nostril tick right of the tip. No outlines. */
export function drawNose(ctx) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  ctx.clearRect(0, 0, W, Hh);
  const P = (u, v) => [u * W, v * Hh];
  ctx.fillStyle = SKIN_SH;
  ctx.beginPath();
  ctx.moveTo(...P(0.31, 0.2));
  ctx.quadraticCurveTo(...P(0.2, 0.5), ...P(0.07, 0.74));
  ctx.quadraticCurveTo(...P(0.22, 0.9), ...P(0.44, 0.9));
  ctx.quadraticCurveTo(...P(0.33, 0.6), ...P(0.31, 0.2));
  ctx.fill();
  ctx.strokeStyle = hex(0x8a4f33); ctx.lineCap = 'round'; ctx.lineWidth = Hh * 0.035;
  ctx.beginPath(); ctx.moveTo(...P(0.62, 0.885)); ctx.quadraticCurveTo(...P(0.72, 0.85), ...P(0.8, 0.9)); ctx.stroke();
}

/** Front-view nose decal (fades out with yaw; the ink line takes over). */
export function buildNose() {
  const t = makeCanvasTex(192, 256);
  drawNose(t.ctx);
  const geo = conformPatch(0, NOSE_PATCH.cy, NOSE_PATCH.w, NOSE_PATCH.h, 16, 22, 0.0006);
  return decal('nose', geo, t.tex, 0);
}

/** Per frame. yaw in deg (head space). Fades the decal and returns the nose ink amount 0..1 for the skull shader
 *  (the skull draws the nose ink at 0.55 of the normal line width when this is 1). */
export function updateNoseForCamera(nose, yaw) {
  const ay = Math.abs(yaw);
  nose.material.opacity = 1 - smooth(18, 38, ay); // front nose shadow fades out
  return smooth(22, 48, ay);                      // nose line appears as the head turns
}
