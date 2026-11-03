// OWNER: nose agent. Everything for the nose: its geometry term in the head SDF (bridge + tip + underside,
// used by sdf.js), the region where the skull's ink is switched off around it, the front-view drawing (decals)
// and how both change with the camera angle. head.js calls buildNose() and updateNoseForCamera(); sdf.js calls
// noseSDF(); head.js's skull build calls noseInkMask().
import * as THREE from 'three';
import { makeCanvasTex, hex, SKIN, SKIN_SH, smooth } from './decal.js';
import { COLORS } from '../../spec.js';
import { smin, ellipsoid, capsule, sdfHead, rayHit } from './sdf.js';

const NO_NOSE = typeof location !== 'undefined' && location.search.includes('nonose'); // debug: ?nonose

// ---------------------------------------------------------------- geometry (head-local metres, +Z = front)
// Small anime nose: the bridge capsule starts INSIDE the face just under the brows, so it rises out of the face
// smoothly (no step at the top), runs straight down to a small pointed tip, and a short underside capsule goes
// back into the face above the lip (pointed profile). Tip stands ~19 mm off the face at y -0.050 (round 4: 3.5 mm
// further forward and sharper, so the side profile reads).
export const NOSE_SHAPE = {
  a: [0, -0.004, 0.0885], b: [0, -0.0488, 0.1036], r: 0.0034,
  tip: [0, -0.0503, 0.1062], tipR: [0.0026, 0.0019, 0.0017],
  under: [0, -0.0578, 0.0912], underR: 0.0016, k: 0.009,
};

/** Signed distance to the nose alone; sdf.js blends it into the face with smin(d, noseSDF, NOSE_SHAPE.k). */
export function noseSDF(x, y, z) {
  if (NO_NOSE) return 1;
  const N = NOSE_SHAPE;
  let dn = smin(capsule(x, y, z, ...N.a, ...N.b, N.r), ellipsoid(x, y, z, ...N.tip, ...N.tipR), 0.003);
  dn = smin(dn, capsule(x, y, z, ...N.tip, ...N.under, N.underR), 0.003);
  return dn;
}

// ---------------------------------------------------------------- ink around the nose
// Region (head-local) where the skull's ink is OFF in the front view and comes back as the head turns. Centred
// on the nose itself (bridge top to the underside crease above the lip) so no ink pokes out of the crease.
export const NOSE_INK_REGION = { c: [0, -0.033, 0.0995], r: [0.019, 0.046, 0.0185] };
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
const NOSE_SH2 = hex(0x8c4f31); // darker wedge tone at the tip end of the ramp
const BRIDGE_INK = hex(0x472613); // mid bridge: dark brown (top of the line is COLORS.lineSkin), never black on skin
const HOOK_INK = hex(0x1c0e08); // the bold tip hook: near black, like the master

/** Canvas point for a master-image pixel. */
function cp(px, py) {
  const { w, h, cy } = NOSE_PATCH;
  return [((MX(px) + w / 2) / w) * PX_W, ((cy + h / 2 - MY(py)) / h) * PX_H];
}
/** Canvas linear gradient between two master-px points; stops = [[offset, colour], ...]. */
function ramp(ctx, p0, p1, stops) {
  const g = ctx.createLinearGradient(...cp(...p0), ...cp(...p1));
  for (const [o, c] of stops) g.addColorStop(o, c);
  return g;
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

/** Lit-skin cover over the nose bump's own cel-shading slivers (front view only, fades first). */
export function drawNoseCover(ctx) {
  ctx.clearRect(0, 0, PX_W, PX_H);
  const c = cp(312, 340);
  const g = ctx.createRadialGradient(0, 0, 0, 0, 0, 26 * PXS);
  g.addColorStop(0, SKIN); g.addColorStop(0.85, SKIN); g.addColorStop(1, 'rgba(214,148,103,0)');
  ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(0.8, 1.2);
  ctx.fillStyle = g; ctx.fillRect(-PX_W, -PX_H, 2 * PX_W, 2 * PX_H); ctx.restore();
}

/** Front nose: the 2-tone shadow wedge down the picture-left side of the bridge, the edge line with its short bold
 *  hook, the tip highlight. */
export function drawNoseFront(ctx) {
  ctx.clearRect(0, 0, PX_W, PX_H);
  // 2. shadow wedge: a thin point starting below the brow line, widest at the nostril wing, closing into the hook;
  //    one soft ramp from skin shadow to the darker tone at the tip.
  const wedge = () => {
    ctx.beginPath();
    ctx.moveTo(...cp(310.8, 307));
    ctx.quadraticCurveTo(...cp(301.5, 321), ...cp(297.6, 335));
    ctx.quadraticCurveTo(...cp(297.8, 344), ...cp(305.2, 346.2));
    ctx.quadraticCurveTo(...cp(306.5, 342.3), ...cp(310.5, 339.6));
    ctx.quadraticCurveTo(...cp(311.5, 322), ...cp(310.8, 307));
  };
  ctx.fillStyle = ramp(ctx, [307, 320], [305, 346], [[0, SKIN_SH], [1, NOSE_SH2]]); wedge(); ctx.fill();
  // 3. edge line: hairline at the top, firmer down the bridge, then a short bold hook at the tip with a soft tail
  const bridgeInk = ramp(ctx, [311, 313], [311, 340], [[0, hex(COLORS.lineSkin)], [0.55, BRIDGE_INK], [1, NOSE_INK]]);
  taper(ctx, quad([310.9, 313], [311.3, 328], [310.5, 340]), (t) => 0.7 + 1.6 * Math.sqrt(t), bridgeInk);
  taper(ctx, quad([310.6, 339.4], [306.8, 342.4], [305.4, 345.6]), (t) => 1.9 + 0.9 * t, HOOK_INK);
  taper(ctx, quad([305.3, 345.4], [307.2, 348.6], [310.6, 350.8]), (t) => 2.9 - 2.3 * t * t, HOOK_INK);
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

/** 3/4 view from the tick side (+yaw): the far side of the nose (where the front wedge lives) is hidden behind the
 *  ridge, so the nose would vanish. This draws the nose's side plane as a 2-tone shadow strip just inside the
 *  ridge on the near side, widening to the tip, plus a shadow under the tip. Clean anime cheat, 3/4 only. */
export function drawNoseQ34(ctx) {
  ctx.clearRect(0, 0, PX_W, PX_H);
  // stays on the front-facing bridge side: below y ~347 the patch lands on the tip's underside, which a front
  // projection smears into streaks at 3/4
  const strip = () => {
    ctx.beginPath();
    ctx.moveTo(...cp(316.4, 312));
    ctx.quadraticCurveTo(...cp(318.6, 328), ...cp(321.6, 339.5));
    ctx.quadraticCurveTo(...cp(322.4, 345), ...cp(317, 346.5));
    ctx.quadraticCurveTo(...cp(315.6, 332), ...cp(316.4, 312));
  };
  ctx.fillStyle = ramp(ctx, [317, 322], [318, 346], [[0, SKIN_SH], [1, NOSE_SH2]]); strip(); ctx.fill();
}

/** Front-view nose: decals on the nose surface ('nose:cover', 'nose:front', 'nose:tip', 'nose:q34'). */
export function buildNose() {
  const g = new THREE.Group();
  g.name = 'nose';
  if (NO_NOSE || (typeof location !== 'undefined' && location.search.includes('nodecal'))) return g; // debug flags
  const geo = frontPatch(NOSE_PATCH.cy, NOSE_PATCH.w, NOSE_PATCH.h, 60, 88, 0.001);
  const parts = [['nose:cover', drawNoseCover], ['nose:q34', drawNoseQ34], ['nose:front', drawNoseFront], ['nose:tip', drawNoseTip]];
  parts.forEach(([name, draw], i) => {
    const t = makeCanvasTex(PX_W, PX_H); draw(t.ctx);
    // Front drawings get a 12 mm depth-only bias: the skull's triangles and the hair cap bulge above the true surface
    // beside the bridge and cut a thin light seam into the drawing. Depth only, so nothing slides at any yaw, and a
    // hand in front of the face still hides the nose. The 3/4 strip has none: the ridge must hide its far part.
    const m = new THREE.Mesh(geo, decalShader(t.tex, i, name === 'nose:q34' ? 0 : 0.012));
    m.name = name;
    m.renderOrder = 10 + i;
    m.userData.setFade = (f) => { m.material.uniforms.uFade.value = f; m.visible = f > 0.001; };
    g.add(m);
  });
  return g;
}

/** Like decal.js conformPatch, but offset along +Z (the view axis) instead of the normal: on the steep bridge sides a
 *  normal lift slides the drawing sideways in the front view. */
function frontPatch(cy, w, h, segX, segY, lift) {
  const geo = new THREE.PlaneGeometry(w, h, segX, segY);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = cy + pos.getY(i);
    const hit = rayHit(sdfHead, [x, y, 0.25], [0, 0, -1], 0.5, 0.0005);
    pos.setXYZ(i, x, y, hit ? hit[2] + lift : 0);
  }
  geo.computeVertexNormals();
  return geo;
}

/** Decal material that composites exactly like the canvas: the texture stays in sRGB and premultiplied (no
 *  colour-space round trip), the shader writes it straight to the sRGB canvas with premultiplied blending. Fixes
 *  both the dark fringe of straight alpha mipmaps and the bright rim of decoding premultiplied sRGB. uFade fades it.
 *  The page renders straight to the canvas (no post pass), so raw sRGB output is right. */
function decalShader(tex, order, bias) {
  tex.colorSpace = THREE.NoColorSpace;
  tex.premultiplyAlpha = true;
  tex.needsUpdate = true;
  return new THREE.ShaderMaterial({
    uniforms: { map: { value: tex }, uFade: { value: 1 }, uBias: { value: bias } },
    vertexShader: `varying vec2 vUv; uniform float uBias;
      void main() {
        vUv = uv;
        vec4 mv = modelViewMatrix * vec4(position, 1.0);
        gl_Position = projectionMatrix * mv;
        vec4 near = projectionMatrix * (mv + vec4(0.0, 0.0, uBias, 0.0)); // same point uBias closer: take its depth only
        gl_Position.z = near.z / near.w * gl_Position.w;
      }`,
    fragmentShader: 'uniform sampler2D map; uniform float uFade; varying vec2 vUv; void main() { gl_FragColor = texture2D(map, vUv) * uFade; }',
    transparent: true, depthWrite: false,
    blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    polygonOffset: true, polygonOffsetFactor: -2 - order, polygonOffsetUnits: -2 - order,
  });
}

/** Per frame. yaw in deg (head space; + = camera on the character's left, the nostril-tick side). Fades the decals
 *  and returns the uniform head.js uses for the nose ink. head.js draws the nose region's ink at width
 *  1 - (1 - 0.55 * u): u = 0 no ink (front), u = 1 is 0.55 of the head line, u = 1 / 0.55 the full head line
 *  (profile: the nose outline matches the face outline). */
const FORCE_FADE = typeof location !== 'undefined' ? new URLSearchParams(location.search).get('nosefade') : null; // debug
export function updateNoseForCamera(nose, yaw) {
  const ay = Math.abs(yaw);
  if (FORCE_FADE !== null) { for (const d of nose.children) d.userData.setFade(parseFloat(FORCE_FADE)); return 0; }
  const pos = yaw >= 0;
  const fade = {
    'nose:cover': 1 - smooth(14, 30, ay),
    // +yaw: the wedge side turns away, so the front drawing hands over to the q34 strip; -yaw: the wedge faces the
    // camera, keep it until the profile
    'nose:front': pos ? 1 - smooth(18, 34, ay) : 1 - smooth(32, 48, ay),
    'nose:q34': pos ? smooth(16, 32, ay) * (1 - smooth(58, 72, ay)) : 0,
    'nose:tip': pos ? 1 - smooth(52, 66, ay) : 1 - smooth(12, 26, ay),
  };
  for (const d of nose.children) d.userData.setFade(fade[d.name]);
  // nose ink: none in front; at 3/4 ~1.25x the head line (the nose line carries the 3/4 nose); exactly the head
  // line in profile so the nose outline matches the face outline
  const u34 = 1.25 / 0.55, uSide = 1 / 0.55;
  return u34 * smooth(12, 32, ay) + (uSide - u34) * smooth(55, 80, ay);
}
