// Code-drawn face features (CanvasTextures) for decal patches that sit on the head surface.
// Every feature has a redraw function with parameters so Phase 2 can animate by redrawing the canvas
// (cheap at these sizes) or by moving/scaling the named objects.
import * as THREE from 'three';
import { COLORS } from '../../spec.js';

const hex = (n) => '#' + n.toString(16).padStart(6, '0');
const INK = hex(COLORS.line);
const SKIN = hex(COLORS.skin[0]);
const SKIN_SH = hex(COLORS.skin[1]);

export function makeCanvasTex(w, h) {
  const cv = document.createElement('canvas');
  cv.width = w; cv.height = h;
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  tex.generateMipmaps = true;
  tex.minFilter = THREE.LinearMipmapLinearFilter;
  return { cv, ctx: cv.getContext('2d'), tex };
}

// ---------------------------------------------------------------- eye
// Canvas space: S x S px covering the eye patch (EYE_PATCH metres square). Eye is drawn with its OUTER corner on
// the canvas LEFT; the picture-right eye (character's left) is drawn mirrored (mirror = true).
export const EYE_PATCH = { w: 0.072, h: 0.072 };
const S = 512;

function lerp(a, b, t) { return a + (b - a) * t; }

// Eye outline in canvas px (unmirrored). open: 0..1 moves the upper lid down to the lower lid.
function eyeShape(open = 1) {
  const pxPerM = S / EYE_PATCH.w;
  const w = 0.05 * pxPerM, h = 0.04 * pxPerM;
  const cx = S / 2, cy = S / 2;
  const P = (x, y) => [cx + x * w, cy + y * h];
  const O = P(-0.5, 0.02); // outer corner
  const I = P(0.47, 0.16); // inner corner
  // upper lid (open) and lower lid control points
  const up = [P(-0.36, -0.52), P(0.2, -0.62)];
  const lo = [P(0.3, 0.6), P(-0.28, 0.66)];
  const closedUp = [P(-0.3, 0.42), P(0.25, 0.46)]; // where the upper lid goes when closed (just above the lower lid)
  const u = up.map((p, i) => [lerp(closedUp[i][0], p[0], open), lerp(closedUp[i][1], p[1], open)]);
  return { O, I, up: u, upOpen: up, lo, w, h, cx, cy };
}

function pathEye(ctx, sh) {
  ctx.beginPath();
  ctx.moveTo(...sh.O);
  ctx.bezierCurveTo(...sh.upOpen[0], ...sh.upOpen[1], ...sh.I);
  ctx.bezierCurveTo(...sh.lo[0], ...sh.lo[1], ...sh.O);
  ctx.closePath();
}

/** Eye ball: white, iris, pupil, highlights. gaze in [-1,1] (x: toward picture right, y: up). */
export function drawEyeBall(ctx, { iris, mirror = false, gazeX = 0, gazeY = 0 }) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  const k = ctx.canvas.width / S; ctx.setTransform(k, 0, 0, k, 0, 0); // drawn in 512 units at any canvas size
  ctx.save();
  if (mirror) { ctx.translate(S, 0); ctx.scale(-1, 1); }
  const sh = eyeShape(1);
  const { w, h, cx, cy } = sh;
  pathEye(ctx, sh);
  ctx.save();
  ctx.clip();
  // white with a soft lid shadow band at the top
  ctx.fillStyle = hex(COLORS.eyeWhite[0]);
  ctx.fillRect(0, 0, S, S);
  ctx.fillStyle = hex(COLORS.eyeWhite[1]);
  ctx.beginPath();
  ctx.ellipse(cx, cy - h * 0.55, w * 0.62, h * 0.42, 0, 0, Math.PI * 2);
  ctx.fill();
  // iris (gaze offsets are in picture space, so undo the mirror for x)
  const gx = (mirror ? -gazeX : gazeX) * w * 0.14;
  const ix = cx + w * 0.0 + gx, iy = cy + h * 0.06 - gazeY * h * 0.12;
  const irx = w * 0.29, iry = h * 0.5;
  const col = new THREE.Color(iris);
  const dark = col.clone().multiplyScalar(0.35), mid = col.clone().multiplyScalar(0.75), lite = col.clone().lerp(new THREE.Color(0xffffff), 0.25);
  const grd = ctx.createLinearGradient(0, iy - iry, 0, iy + iry);
  grd.addColorStop(0, '#' + dark.getHexString());
  grd.addColorStop(0.45, '#' + mid.getHexString());
  grd.addColorStop(1, '#' + lite.getHexString());
  ctx.fillStyle = grd;
  ctx.beginPath(); ctx.ellipse(ix, iy, irx, iry, 0, 0, Math.PI * 2); ctx.fill();
  // iris rim
  ctx.lineWidth = w * 0.035;
  ctx.strokeStyle = '#' + col.clone().multiplyScalar(0.25).getHexString();
  ctx.stroke();
  // pupil
  ctx.fillStyle = '#' + col.clone().multiplyScalar(0.12).getHexString();
  ctx.beginPath(); ctx.ellipse(ix, iy - h * 0.02, irx * 0.42, iry * 0.46, 0, 0, Math.PI * 2); ctx.fill();
  // a lighter crescent at the bottom of the iris (anime iris glow)
  ctx.fillStyle = 'rgba(255,255,255,0.18)';
  ctx.beginPath(); ctx.ellipse(ix, iy + iry * 0.55, irx * 0.62, iry * 0.28, 0, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
  ctx.restore();
  // highlights: light comes from picture right / above, so they are NOT mirrored
  const hx = mirror ? S - ix : ix;
  ctx.fillStyle = '#ffffff';
  ctx.beginPath(); ctx.ellipse(hx + irx * 0.32, iy - iry * 0.38, w * 0.085, h * 0.11, -0.5, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.ellipse(hx - irx * 0.38, iy + iry * 0.36, w * 0.035, h * 0.045, 0, 0, Math.PI * 2); ctx.fill();
}

/** Lid layer: lash line, crease, lower lash, and skin that covers the eye as open goes to 0 (blink). */
export function drawLid(ctx, { mirror = false, open = 1 }) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  const k = ctx.canvas.width / S; ctx.setTransform(k, 0, 0, k, 0, 0); // drawn in 512 units at any canvas size
  ctx.save();
  if (mirror) { ctx.translate(S, 0); ctx.scale(-1, 1); }
  const sh = eyeShape(open);
  const { O, I, up, lo, w, h } = sh;
  if (open < 0.999) {
    // skin above the moving lid, clipped to the eye opening (a bit enlarged)
    ctx.save();
    pathEye(ctx, sh);
    ctx.lineWidth = w * 0.06; ctx.strokeStyle = SKIN; ctx.stroke();
    ctx.clip();
    ctx.fillStyle = SKIN;
    ctx.beginPath();
    ctx.moveTo(O[0] - 40, O[1]); ctx.lineTo(O[0] - 40, 0); ctx.lineTo(I[0] + 40, 0); ctx.lineTo(I[0] + 40, I[1]);
    ctx.lineTo(...I);
    ctx.bezierCurveTo(...up[1], ...up[0], ...O);
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  // double-lid crease (thin, skin shadow), only when fairly open
  if (open > 0.5 && false) { // crease off: it read as a second brow at phone size
    ctx.strokeStyle = SKIN_SH; ctx.lineCap = 'round';
    ctx.lineWidth = h * 0.045;
    ctx.beginPath();
    ctx.moveTo(O[0] + w * 0.18, O[1] - h * 0.62);
    ctx.bezierCurveTo(up[0][0] + w * 0.05, up[0][1] - h * 0.22, up[1][0], up[1][1] - h * 0.12, I[0] - w * 0.05, I[1] - h * 0.52);
    ctx.stroke();
  }
  // upper lash line: a filled crescent, thick at the outer end, with a small outer flick
  ctx.fillStyle = INK;
  const t = h * 0.13; // thickness
  ctx.beginPath();
  ctx.moveTo(O[0] - w * 0.07, O[1] + h * 0.14); // flick tip (outer, slightly down)
  ctx.lineTo(O[0] - w * 0.02, O[1] - t * 0.9);
  ctx.bezierCurveTo(up[0][0], up[0][1] - t * 1.0, up[1][0], up[1][1] - t * 0.7, I[0] + w * 0.01, I[1] - t * 0.25);
  ctx.lineTo(I[0] - w * 0.01, I[1] + t * 0.15);
  ctx.bezierCurveTo(up[1][0], up[1][1] + t * 0.55, up[0][0], up[0][1] + t * 0.75, O[0] + w * 0.04, O[1] + h * 0.06);
  ctx.closePath();
  ctx.fill();
  // lower lash: short thin line at the outer half
  ctx.strokeStyle = INK; ctx.lineCap = 'round';
  ctx.lineWidth = h * 0.04;
  ctx.beginPath();
  ctx.moveTo(O[0] + w * 0.04, O[1] + h * 0.12);
  ctx.quadraticCurveTo(lo[1][0] - w * 0.05, lo[1][1] - h * 0.12, lo[1][0] + w * 0.22, lo[1][1] - h * 0.13);
  ctx.stroke();
  ctx.restore();
}

// ---------------------------------------------------------------- brow
export const BROW_PATCH = { w: 0.052, h: 0.028 };
/** Thick straight brow. raise: -1..1 (whole brow up/down is done by moving the object; this bends the shape).
 *  Drawn with the OUTER end on the canvas left; mirror for the other side. */
export function drawBrow(ctx, { mirror = false, bend = 0 } = {}) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  ctx.clearRect(0, 0, W, Hh);
  ctx.save();
  if (mirror) { ctx.translate(W, 0); ctx.scale(-1, 1); }
  const y0 = Hh * 0.5;
  ctx.fillStyle = INK;
  ctx.beginPath();
  // outer end (left) thinner and a touch lower; inner end (right) thick and squared
  ctx.moveTo(W * 0.06, y0 + Hh * 0.08);
  ctx.quadraticCurveTo(W * 0.35, y0 - Hh * (0.2 + 0.1 * bend), W * 0.9, y0 - Hh * (0.15 + 0.28 * bend));
  ctx.lineTo(W * 0.94, y0 + Hh * (0.08 - 0.28 * bend));
  ctx.quadraticCurveTo(W * 0.5, y0 + Hh * (0.09 - 0.08 * bend), W * 0.1, y0 + Hh * 0.16);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

// ---------------------------------------------------------------- mouth
export const MOUTH_PATCH = { w: 0.05, h: 0.026 };
/** Mouth line. smile 0..1, open 0..1 (open draws a dark mouth shape, Phase 2). */
export function drawMouth(ctx, { smile = 0.55, open = 0, width = 1, round = 0 } = {}) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  ctx.clearRect(0, 0, W, Hh);
  const cx = W / 2, cy = Hh * 0.42;
  const hw = W * 0.24 * width;
  const lift = Hh * 0.12 * smile; // negative smile = frown
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  if (open > 0.05) {
    // open mouth: dark interior with ink rim; round > 0 morphs toward an O (ou / oh)
    const rw = hw * (1 - 0.55 * round), depth = Hh * 0.46 * open;
    const P = new Path2D();
    P.moveTo(cx - rw, cy - lift * (1 - round));
    P.bezierCurveTo(cx - rw * 0.6, cy - depth * 0.35 * round, cx + rw * 0.6, cy - depth * 0.35 * round, cx + rw, cy - lift * (1 - round));
    P.bezierCurveTo(cx + rw * (0.9 - 0.2 * round), cy + depth, cx - rw * (0.9 - 0.2 * round), cy + depth, cx - rw, cy - lift * (1 - round));
    P.closePath();
    ctx.fillStyle = hex(COLORS.mouth[1]); ctx.fill(P);
    // tongue hint at the bottom
    ctx.save(); ctx.clip(P);
    ctx.fillStyle = hex(COLORS.mouth[0]);
    ctx.beginPath(); ctx.ellipse(cx, cy + depth * 0.95, rw * 0.6, depth * 0.45, 0, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = INK; ctx.lineWidth = Hh * 0.045; ctx.stroke(P);
    return;
  }
  ctx.strokeStyle = INK;
  ctx.lineWidth = Hh * 0.055;
  ctx.beginPath();
  ctx.moveTo(cx - hw, cy - lift);
  ctx.quadraticCurveTo(cx - hw * 0.2, cy + lift * 0.9, cx + hw * 0.1, cy + lift * 0.55);
  ctx.quadraticCurveTo(cx + hw * 0.6, cy + lift * 0.1, cx + hw, cy - lift * 1.1);
  ctx.stroke();
  // lower lip hint: short soft stroke below the centre
  ctx.strokeStyle = SKIN_SH;
  ctx.lineWidth = Hh * 0.05;
  ctx.beginPath();
  ctx.moveTo(cx - hw * 0.28, cy + Hh * 0.28);
  ctx.quadraticCurveTo(cx, cy + Hh * 0.34, cx + hw * 0.28, cy + Hh * 0.28);
  ctx.stroke();
}

// ---------------------------------------------------------------- nose
export const NOSE_PATCH = { w: 0.03, h: 0.036 };
/** Small anime nose: shadow on the picture-left side of the bridge and a tiny tip tick. */
export function drawNose(ctx) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  ctx.clearRect(0, 0, W, Hh);
  // One small soft cel shadow under the tip, on the shadow side (picture left). No lines, no nostrils.
  // Patch spans y -0.064..-0.028 (head-local); the nose tip sits at ~-0.0455 = canvas v ~0.49.
  ctx.fillStyle = SKIN_SH;
  ctx.beginPath();
  ctx.moveTo(W * 0.5, Hh * 0.47);                                   // just under the tip
  ctx.quadraticCurveTo(W * 0.53, Hh * 0.6, W * 0.47, Hh * 0.66);    // underside toward the lip
  ctx.quadraticCurveTo(W * 0.37, Hh * 0.66, W * 0.35, Hh * 0.6);    // soft round end on the shadow side
  ctx.quadraticCurveTo(W * 0.42, Hh * 0.56, W * 0.5, Hh * 0.47);
  ctx.closePath();
  ctx.fill();
}

// ---------------------------------------------------------------- profile eye
// Side-view anime eye ("<" wedge opening toward the front), drawn for a patch projected from the side.
// Canvas u runs along Z (back -> front = left -> right), v along Y. Geometry in metres: zf = front edge of the eye.
export const PROFILE_PATCH = { z0: 0.045, z1: 0.112, h: 0.06 };
export function drawProfileEye(ctx, { iris, open = 1, zf = 0.096 }) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  const { z0, z1, h } = PROFILE_PATCH;
  const P = (z, dy) => [((z - z0) / (z1 - z0)) * W, Hh / 2 - (dy / h) * Hh];
  const sx = W / (z1 - z0);
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, W, Hh);
  const o = Math.max(0.04, open);
  const FT = P(zf, 0.0145 * o), FB = P(zf - 0.002, -0.0125 * o), C = P(zf - 0.027, 0.0015);
  const eyePath = new Path2D();
  eyePath.moveTo(...FT);
  eyePath.quadraticCurveTo(...P(zf - 0.013, 0.0115 * o), ...C);
  eyePath.quadraticCurveTo(...P(zf - 0.012, -0.0115 * o), ...FB);
  eyePath.quadraticCurveTo(...P(zf + 0.0012, 0), ...FT);
  eyePath.closePath();
  if (open > 0.08) {
    ctx.save();
    ctx.clip(eyePath);
    ctx.fillStyle = hex(COLORS.eyeWhite[0]); ctx.fillRect(0, 0, W, Hh);
    ctx.fillStyle = hex(COLORS.eyeWhite[1]);
    ctx.fillRect(0, 0, W, P(0, 0.006 * o)[1]);
    // iris: narrow tall ellipse at the front of the eye
    const col = new THREE.Color(iris);
    const [ix, iy] = P(zf - 0.0055, -0.0005);
    const rx = 0.0058 * sx, ry = (0.0145 / h) * Hh;
    const grd = ctx.createLinearGradient(0, iy - ry, 0, iy + ry);
    grd.addColorStop(0, '#' + col.clone().multiplyScalar(0.35).getHexString());
    grd.addColorStop(0.5, '#' + col.clone().multiplyScalar(0.8).getHexString());
    grd.addColorStop(1, '#' + col.clone().lerp(new THREE.Color(0xffffff), 0.2).getHexString());
    ctx.fillStyle = grd;
    ctx.beginPath(); ctx.ellipse(ix, iy, rx, ry, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#' + col.clone().multiplyScalar(0.12).getHexString();
    ctx.beginPath(); ctx.ellipse(ix + rx * 0.15, iy - ry * 0.05, rx * 0.45, ry * 0.42, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#ffffff';
    ctx.beginPath(); ctx.ellipse(ix - rx * 0.2, iy - ry * 0.4, rx * 0.32, ry * 0.16, 0, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  // upper lash: thick wedge from the front-top back to the corner, with an outer flick
  const t = (0.0036 / h) * Hh;
  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.moveTo(FT[0] + 0.0012 * sx, FT[1] - t * 0.6);
  ctx.quadraticCurveTo(...P(zf - 0.013, 0.0115 * o + 0.0034), ...P(zf - 0.034, -0.0015)); // flick tip
  ctx.quadraticCurveTo(...P(zf - 0.013, 0.011 * o - 0.0004), FT[0] - 0.001 * sx, FT[1] + t * 0.5);
  ctx.closePath();
  ctx.fill();
  if (open > 0.08) {
    // lower line: thin, outer half
    ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.lineWidth = (0.001 / h) * Hh;
    ctx.beginPath(); ctx.moveTo(...P(zf - 0.025, -0.0002));
    ctx.quadraticCurveTo(...P(zf - 0.015, -0.011 * o), ...P(zf - 0.007, -0.0122 * o));
    ctx.stroke();
  }
}
