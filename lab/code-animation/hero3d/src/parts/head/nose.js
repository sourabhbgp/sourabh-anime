// OWNER: nose agent. Everything for the nose: its geometry term in the head SDF (bridge + tip + underside,
// used by sdf.js), the region where the skull's ink is switched off around it, the front-view drawing (decals)
// and how both change with the camera angle. head.js calls buildNose() and updateNoseForCamera(); sdf.js calls
// noseSDF(); head.js's skull build calls noseInkMask().
import * as THREE from 'three';
import { makeCanvasTex, conformPatch, decal, hex, SKIN, SKIN_SH, smooth } from './decal.js';
import { smin, ellipsoid, capsule } from './sdf.js';

const NO_NOSE = typeof location !== 'undefined' && location.search.includes('nonose'); // debug: ?nonose

// ---------------------------------------------------------------- geometry (head-local metres, +Z = front)
// Small anime nose: the bridge capsule starts INSIDE the face just under the brows, so it rises out of the face
// smoothly (no step at the top), runs straight down to a small pointed tip, and a short underside capsule goes
// back into the face above the lip (pointed profile). Tip stands ~15 mm off the face at y -0.050.
export const NOSE_SHAPE = {
  a: [0, -0.004, 0.0885], b: [0, -0.0495, 0.0994], r: 0.004,
  tip: [0, -0.0505, 0.1016], tipR: [0.003, 0.0022, 0.0024],
  under: [0, -0.0575, 0.0905], underR: 0.0018, k: 0.009,
};

/** Signed distance to the nose alone; sdf.js blends it into the face with smin(d, noseSDF, NOSE_SHAPE.k). */
export function noseSDF(x, y, z) {
  if (NO_NOSE) return 1;
  const N = NOSE_SHAPE;
  let dn = smin(capsule(x, y, z, ...N.a, ...N.b, N.r), ellipsoid(x, y, z, ...N.tip, ...N.tipR), 0.004);
  dn = smin(dn, capsule(x, y, z, ...N.tip, ...N.under, N.underR), 0.0035);
  return dn;
}

// ---------------------------------------------------------------- ink around the nose
// Region (head-local) where the skull's ink is OFF in the front view and comes back as the head turns. Centred
// on the nose itself (bridge top to the underside crease above the lip) so no ink pokes out of the crease.
export const NOSE_INK_REGION = { c: [0, -0.032, 0.097], r: [0.018, 0.044, 0.014] };
/** 0..1 mask per skull vertex position p (flat-topped: fully off over the whole nose, soft falloff). */
export function noseInkMask(p) {
  const { c, r } = NOSE_INK_REGION;
  const dn = Math.hypot((p[0] - c[0]) / r[0], (p[1] - c[1]) / r[1], (p[2] - c[2]) / r[2]);
  return Math.exp(-Math.pow(dn, 6));
}

// ---------------------------------------------------------------- front-view drawing
// The drawing is traced in MASTER IMAGE pixels (brand/characters/lead/master-face-phase2.png, 623 px; see
// src/refAlign.js) and mapped to head-local metres with the scale the match camera uses, so the front view lands
// where the master's nose is. Clean anime shapes only: one shadow wedge, one tapered edge line ending in a small
// hook at the tip, one nostril tick, one tiny tip highlight.
const M_PER_PX = 0.096 / 139;                      // 2 * FACE.eyeX / master eye spacing (px)
const MX = (px) => (px - 316.5) * M_PER_PX;        // master px -> head-local x (eye midpoint = x 0)
const MY = (py) => -0.007 - (py - 282) * M_PER_PX; // master px -> head-local y (eye line = -0.007)
export const NOSE_PATCH = { w: 0.036, h: 0.052, cy: -0.0375 }; // covers x -0.018..0.018, y -0.0635..-0.0115
const PX_W = 216, PX_H = Math.round((PX_W * NOSE_PATCH.h) / NOSE_PATCH.w);
const PXS = PX_W / (NOSE_PATCH.w / M_PER_PX); // canvas px per master px
const NOSE_INK = hex(0x2c170c); // master edge line ~ (68,38,20) with a near-black core
const NOSE_HI = hex(0xf2c6a0);  // master tip highlight ~ (245,200,163)

/** Canvas point for a master-image pixel. */
function cp(px, py) {
  const { w, h, cy } = NOSE_PATCH;
  return [((MX(px) + w / 2) / w) * PX_W, ((cy + h / 2 - MY(py)) / h) * PX_H];
}
/** Quadratic bezier through master px points p0, c, p1, sampled n times. */
function quad(p0, c, p1, n = 18) {
  const out = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, a = (1 - t) * (1 - t), b = 2 * (1 - t) * t, d = t * t;
    out.push([a * p0[0] + b * c[0] + d * p1[0], a * p0[1] + b * c[1] + d * p1[1]]);
  }
  return out;
}
/** Filled tapered stroke along master-px points; wf(t) = width in master px at t (0..1). */
function taper(ctx, pts, wf, color) {
  const P = pts.map((q) => cp(...q)), n = P.length, L = [], R = [];
  for (let i = 0; i < n; i++) {
    const a = P[Math.max(0, i - 1)], b = P[Math.min(n - 1, i + 1)];
    let tx = b[0] - a[0], ty = b[1] - a[1];
    const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l;
    const hw = (wf(i / (n - 1)) * PXS) / 2;
    L.push([P[i][0] - ty * hw, P[i][1] + tx * hw]);
    R.push([P[i][0] + ty * hw, P[i][1] - tx * hw]);
  }
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(...L[0]);
  for (const q of L.slice(1)) ctx.lineTo(...q);
  for (const q of R.reverse()) ctx.lineTo(...q);
  ctx.closePath();
  ctx.fill();
}

/** Front nose, part 1 (fades first as the head turns): a skin cover over the bump's own cel-shading slivers, the
 *  shadow wedge down the picture-left side of the bridge, the edge line with its hook, the tip highlight. */
export function drawNoseFront(ctx) {
  ctx.clearRect(0, 0, PX_W, PX_H);
  // 1. skin cover (lit skin, soft edge)
  const c = cp(312, 340);
  const g = ctx.createRadialGradient(0, 0, 0, 0, 0, 20 * PXS);
  g.addColorStop(0, SKIN); g.addColorStop(0.7, SKIN); g.addColorStop(1, 'rgba(214,148,103,0)');
  ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(0.8, 1.2);
  ctx.fillStyle = g; ctx.fillRect(-PX_W, -PX_H, 2 * PX_W, 2 * PX_H); ctx.restore();
  // 2. shadow wedge: a sliver under the brows, widest at the nostril wing, closing into the hook
  ctx.fillStyle = SKIN_SH;
  ctx.beginPath();
  ctx.moveTo(...cp(310.6, 303));
  ctx.quadraticCurveTo(...cp(300.5, 319), ...cp(297.6, 334));
  ctx.quadraticCurveTo(...cp(297.8, 344), ...cp(305.2, 346.2));
  ctx.quadraticCurveTo(...cp(306.5, 342.3), ...cp(310.5, 339.6));
  ctx.quadraticCurveTo(...cp(311.5, 320), ...cp(310.6, 303));
  ctx.fill();
  // 3. edge line: hairline at the top, firmer down the bridge, then the hook (nostril wing) at the tip
  taper(ctx, quad([310.9, 309], [311.3, 326], [310.5, 340]), (t) => 0.6 + 1.3 * Math.sqrt(t), NOSE_INK);
  taper(ctx, quad([310.6, 339.4], [306.5, 342.5], [305.2, 346]), () => 1.9, NOSE_INK);
  taper(ctx, quad([305.3, 345.5], [308, 349.5], [312.6, 352.6]), (t) => 2.3 - 1.4 * t, NOSE_INK);
  // 4. tip highlight
  const h = cp(317.2, 332);
  ctx.fillStyle = NOSE_HI;
  ctx.beginPath(); ctx.ellipse(h[0], h[1], 1.45 * PXS, 3.1 * PXS, 0.12, 0, Math.PI * 2); ctx.fill();
}

/** Front nose, part 2 (stays longer on the near side at 3/4): the nostril tick right of the tip. */
export function drawNoseTip(ctx) {
  ctx.clearRect(0, 0, PX_W, PX_H);
  taper(ctx, quad([322.3, 348.3], [325.5, 343.6], [330, 347.6]), (t) => 0.5 + 1.9 * Math.sin(Math.PI * t), NOSE_INK);
}

/** Front-view nose: a group of two decals on the nose surface ('nose:front' and 'nose:tip'). */
export function buildNose() {
  const g = new THREE.Group();
  g.name = 'nose';
  if (NO_NOSE || (typeof location !== 'undefined' && location.search.includes('nodecal'))) return g; // debug flags
  const geo = conformPatch(0, NOSE_PATCH.cy, NOSE_PATCH.w, NOSE_PATCH.h, 54, 78, 0.001);
  const tf = makeCanvasTex(PX_W, PX_H); drawNoseFront(tf.ctx);
  const tt = makeCanvasTex(PX_W, PX_H); drawNoseTip(tt.ctx);
  g.add(premult(decal('nose:front', geo, tf.tex, 0)), premult(decal('nose:tip', geo, tt.tex, 1)));
  return g;
}

/** Premultiplied-alpha decal: no dark fringe where the drawing fades to transparent (mipmaps of a straight-alpha
 *  canvas mix in the black of empty texels). Fade with setFade(), not material.opacity. */
function premult(m) {
  const mat = m.material;
  mat.map.premultiplyAlpha = true;
  mat.map.needsUpdate = true;
  mat.blending = THREE.CustomBlending;
  mat.blendSrc = THREE.OneFactor;
  mat.blendDst = THREE.OneMinusSrcAlphaFactor;
  mat.blendSrcAlpha = THREE.OneFactor;
  mat.blendDstAlpha = THREE.OneMinusSrcAlphaFactor;
  m.userData.setFade = (f) => { mat.color.setRGB(f, f, f, THREE.SRGBColorSpace); mat.opacity = f; }; // sRGB: blending happens on sRGB output
  return m;
}

/** Per frame. yaw in deg (head space; + = camera on the character's left, the nostril-tick side). Fades the decals
 *  and returns the uniform head.js uses for the nose ink. head.js draws the nose region's ink at width
 *  1 - (1 - 0.55 * u): u = 0 no ink (front), u = 1 is 0.55 of the head line, u = 1 / 0.55 the full head line
 *  (profile: the nose outline matches the face outline). */
const FORCE_FADE = typeof location !== 'undefined' ? new URLSearchParams(location.search).get('nosefade') : null; // debug
export function updateNoseForCamera(nose, yaw) {
  const ay = Math.abs(yaw);
  if (FORCE_FADE !== null) { for (const d of nose.children) d.userData.setFade(parseFloat(FORCE_FADE)); return 0; }
  for (const d of nose.children) {
    if (d.name === 'nose:front') d.userData.setFade(1 - smooth(16, 34, ay));
    else d.userData.setFade(yaw >= 0 ? 1 - smooth(48, 62, ay) : 1 - smooth(12, 26, ay));
  }
  return 1.25 * smooth(16, 36, ay) + (1 / 0.55 - 1.25) * smooth(45, 80, ay);
}
