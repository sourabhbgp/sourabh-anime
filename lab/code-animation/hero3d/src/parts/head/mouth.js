// OWNER: mouth agent. Mouth placement, patch, drawing ("atlas" cells drawn in code) and mouth/viseme state.
// head.js only calls buildMouth(); expressions.js picks a cell from MOUTH_CELLS and calls mouth.userData.set().
//
// Units: every shape below is in MASTER PIXELS (master-face-phase2.png, 623 px; 1 px = U metres), measured from
// the mouth origin O = master (320, 381), the middle of the closed mouth line. x right, y DOWN (canvas style).
import * as THREE from 'three';
import { COLORS, FACE } from '../../spec.js';
import { matchFrame } from '../../refAlign.js';
import { makeCanvasTex, conformPatch, decal, toLocalY, hex, INK, SKIN_SH } from './decal.js';

const U = matchFrame().mPerPx; // metres per master pixel (about 0.69 mm)

// ---------------------------------------------------------------- placement (edit these to move the mouth)
export const MOUTH_PLACE = {
  x: 0.0024,                        // master: mouth centre x 320 (eye midpoint 316.5)
  y: toLocalY(FACE.eyeY) - 99 * U,  // head-local y of the mouth line (master y 381, eyes 282)
};
// Patch: 144 x 80 master px, centred 8 px below the line so open mouths have room to drop.
const PATCH_DROP = 8; // master px
export const MOUTH_PATCH = { w: 144 * U, h: 80 * U };
const CV_W = 576, CV_H = 320;           // canvas: 4 canvas px per master px, square pixels
const S = CV_W / 144;

// Colours (anime mouth: one dark interior, one tongue tone, plain white teeth band; no tooth lines)
const C_IN = '#3b1513';                  // interior (darker than COLORS.mouth so it reads at phone size)
const C_TONGUE = '#a8473d';                // tongue (lighter than COLORS.mouth[0] so it separates from the interior)
const C_TEETH = '#f7f1ea';
const LIP_EDGE = '#7e432a';             // lower lip shadow's darker top edge (master about #8f5b3f..#713f27)
const LIP_HI = '#efb07f';               // lip highlight dash (master about #ecad7d)

// The master's closed half smile: centre line of the ink stroke, measured column by column (dark core).
// Left end level, low middle, right side rising: the calm half smile. Clean curve, no painterly breaks.
const MASTER_LINE = [
  [-49, -2.0], [-46, -0.8], [-40, 0.3], [-30, 1.1], [-15, 1.5], [0, 1.3], [10, 0.8],
  [20, -0.1], [29, -1.0], [38, -2.5], [44, -4.1], [47, -5.4], [49.5, -7.0],
];

// Mouth cells (the "atlas"), keyed by VRM preset name. kind:
//   line: closed mouth. w = half width, bend = corner lift vs centre (+ up), master = 0..1 blend to the master
//         curve, lip = lower lip shadow 0..1, t = line thickness scale.
//   open: corners at (+-w, -corner). top = upper lip rise at centre (+ up), depth = drop of the lower edge,
//         sq = 0 lens .. 1 boxy, teeth / tongue = 0..1.
//   oval: rx, ry, teeth, tongue (round vowels).
export const MOUTH_CELLS = {
  neutral: { kind: 'line', w: 50, master: 1, bend: 0, lip: 1, t: 1 },
  // visemes (Phase 2 lip sync: strongest wins, held on 2s). 5 open shapes + neutral = 6 distinct silhouettes.
  aa: { kind: 'open', w: 26, corner: 1, top: 2, depth: 27, sq: 0.35, teeth: 0.18, tongue: 1 },   // tall, wide-ish
  ih: { kind: 'open', w: 24, corner: 1, top: 0.5, depth: 8, sq: 0.2, teeth: 0.5, tongue: 0 },   // small slit
  ee: { kind: 'open', w: 40, corner: 3, top: 0, depth: 12, sq: 0.6, teeth: 0.5, tongue: 0 },  // wide grin box
  ou: { kind: 'oval', rx: 8.5, ry: 9.5, teeth: 0, tongue: 0 },                                   // small round
  oh: { kind: 'oval', rx: 15, ry: 20, teeth: 0.13, tongue: 1 },                                  // tall oval
  // emotions
  happy: { kind: 'open', w: 36, corner: 6, top: -4, depth: 19, sq: 0.1, teeth: 0.24, tongue: 1, lift: 1 },
  // the big laugh (Phase 2): clearly bigger than aa and happy; laughMid is the mouth between two ha's
  laugh: { kind: 'open', w: 50, corner: 7, top: -5, depth: 43, sq: 0.24, teeth: 0.14, tongue: 1, lift: 1 },
  laughMid: { kind: 'open', w: 46, corner: 7, top: -4.5, depth: 34, sq: 0.2, teeth: 0.17, tongue: 1, lift: 1 },
  relaxed: { kind: 'line', w: 47, master: 0.5, bend: 5, lip: 1, t: 1 },
  sad: { kind: 'line', w: 32, master: 0, bend: -8, lip: 0.5, t: 0.9 },
  angry: { kind: 'line', w: 30, master: 0, bend: -3.5, lip: 0.7, t: 1.45, flat: 1 },
  surprised: { kind: 'oval', rx: 11, ry: 14, teeth: 0, tongue: 0.6 },
};

// ---------------------------------------------------------------- drawing helpers
const cx0 = CV_W / 2, cy0 = CV_H / 2 - PATCH_DROP * S; // canvas position of O
// View cheat (anime 3D: the drawing changes with the camera). VIEW.far shortens the half of the mouth that turns
// away (it ran into the cheek outline at 3/4); VIEW.near stretches the half that faces a profile camera so the side
// mouth is a short line back from the lips, not a tick. VIEW.sign = which half is near (+1 = +X, the character's left).
const VIEW = { sign: 1, far: 1, near: 1, side: 0 }; // side 0..1 (profile-ness); near is set per cell in drawMouth
/** Ellipse as a polyline through X/Y so the view cheat warps it like the other shapes (master px). */
function ellPath(P, cx, cy, rx, ry, a0 = 0, a1 = Math.PI * 2, n = 48) {
  for (let i = 0; i <= n; i++) { const a = a0 + ((a1 - a0) * i) / n, x = X(cx + rx * Math.cos(a)), y = Y(cy + ry * Math.sin(a)); i ? P.lineTo(x, y) : P.moveTo(x, y); }
  return P;
}
const X = (x) => cx0 + x * (Math.sign(x) === VIEW.sign ? VIEW.near : VIEW.far) * S, Y = (y) => cy0 + y * S;

function catmull(pts, x) {
  if (x <= pts[0][0]) return pts[0][1];
  for (let i = 0; i < pts.length - 1; i++) {
    const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
    if (x > x2) continue;
    const y0 = (pts[i - 1] || pts[i])[1], y3 = (pts[i + 2] || pts[i + 1])[1];
    const t = (x - x1) / (x2 - x1), t2 = t * t, t3 = t2 * t;
    return 0.5 * (2 * y1 + (-y0 + y2) * t + (2 * y0 - 5 * y1 + 4 * y2 - y3) * t2 + (-y0 + 3 * y1 - 3 * y2 + y3) * t3);
  }
  return pts[pts.length - 1][1];
}
const SIDE_STRETCH = 0.4; // profile: near half of the mouth drawn this much longer
const smoothV = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

/** A tapered ink stroke along y = f(x), x in [x0, x1] (master px). Thick toward the ends, thinner in the middle,
 *  round caps: the clean anime version of the master's line. */
function inkStroke(ctx, f, x0, x1, tMid, tEnd, thFn = null) {
  const n = 96, top = [], bot = [];
  const mid = (x0 + x1) / 2, half = (x1 - x0) / 2;
  const th = thFn ? (x) => thFn((x - mid) / half) : (x) => {
    const u = Math.abs(x - mid) / half;
    return (tMid + (tEnd - tMid) * sstep(0.25, 0.8, u)) * (1 - 0.35 * sstep(0.9, 1, u));
  };
  for (let i = 0; i <= n; i++) {
    const x = x0 + ((x1 - x0) * i) / n, y = f(x);
    const dy = (f(x + 0.5) - f(x - 0.5)); // slope -> offset along the normal
    const len = Math.hypot(1, dy), nx = -dy / len, ny = 1 / len, h = th(x) / 2;
    top.push([x - nx * h, y - ny * h]); bot.push([x + nx * h, y + ny * h]);
  }
  ctx.fillStyle = INK;
  ctx.beginPath();
  top.forEach(([x, y], i) => (i ? ctx.lineTo(X(x), Y(y)) : ctx.moveTo(X(x), Y(y))));
  for (let i = bot.length - 1; i >= 0; i--) ctx.lineTo(X(bot[i][0]), Y(bot[i][1]));
  ctx.closePath(); ctx.fill();
  for (const x of [x0, x1]) { ctx.beginPath(); ctx.arc(X(x), Y(f(x)), (th(x) / 2) * S, 0, Math.PI * 2); ctx.fill(); }
}

/** Lower lip: the master's small soft shadow under the centre (flat top, round bottom). */
function lowerLip(ctx, y0, k = 1, w = 14.2) {
  if (k <= 0) return;
  ctx.globalAlpha = Math.min(1, k);
  ctx.fillStyle = SKIN_SH;
  ctx.beginPath();
  ctx.moveTo(X(-w), Y(y0 + 0.6));
  ctx.quadraticCurveTo(X(0), Y(y0 - 0.6), X(w), Y(y0 + 0.6));
  ctx.bezierCurveTo(X(w * 0.75), Y(y0 + 10.5), X(-w * 0.75), Y(y0 + 10.5), X(-w), Y(y0 + 0.6));
  ctx.fill();
  // darker upper edge (master: the lip shadow's top line is its darkest part), thin, fading at the tips
  ctx.save(); ctx.clip();
  ctx.strokeStyle = LIP_EDGE; ctx.lineWidth = 1.6 * S;
  ctx.beginPath();
  ctx.moveTo(X(-w * 0.7), Y(y0 + 0.9));
  ctx.quadraticCurveTo(X(0), Y(y0 - 0.2), X(w * 0.7), Y(y0 + 0.9));
  ctx.stroke();
  ctx.restore();
  ctx.globalAlpha = 1;
}

/** The master's tiny light dash under the line, just right of centre (master x 326..332, y 388). */
function lipHighlight(ctx) {
  ctx.strokeStyle = LIP_HI; ctx.lineCap = 'round'; ctx.lineWidth = 1.5 * S;
  ctx.beginPath(); ctx.moveTo(X(6.5), Y(7.6)); ctx.quadraticCurveTo(X(9), Y(7.1), X(11.5), Y(7.4)); ctx.stroke();
}

/** Master line weight along u = -1..1 (measured darkness per column): small bulbous ends, a full body, a thin
 *  stretch just inside each end and a thin (not broken) middle. Right end slightly heavier (its hook). */
function masterWeight(u) {
  const g = (c, w) => Math.exp(-(((u - c) / w) ** 2));
  const body = 2.05 - 0.95 * g(-0.02, 0.13);                     // thin middle
  const dip = 0.35 * (g(-0.84, 0.05) + g(0.86, 0.05));           // thin just before the ends
  const bulb = 0.75 * g(-0.95, 0.045) + 0.95 * g(0.95, 0.05);   // bulbous ends (hook on the right)
  return body - dip + bulb;
}

/** Fill a mouth path: dark interior, upper teeth band, tongue, then ink rim (strong upper lip, thin rest). */
function fillInterior(ctx, path, { topY, botY, w, teeth, tongue }) {
  ctx.fillStyle = C_IN; ctx.fill(path);
  ctx.save(); ctx.clip(path);
  const h = botY - topY;
  if (teeth > 0) {
    // one plain white band following the upper lip, slightly curved bottom edge
    const tb = topY + h * teeth;
    ctx.fillStyle = C_TEETH;
    ctx.beginPath();
    ctx.moveTo(X(-w * 1.2), Y(topY - 6));
    ctx.lineTo(X(w * 1.2), Y(topY - 6));
    ctx.lineTo(X(w * 1.2), Y(tb - h * 0.08));
    ctx.quadraticCurveTo(X(0), Y(tb + h * 0.08), X(-w * 1.2), Y(tb - h * 0.08));
    ctx.fill();
  }
  if (tongue > 0) {
    ctx.fillStyle = C_TONGUE;
    ctx.beginPath();
    ctx.ellipse(X(0), Y(botY + h * 0.12), w * 0.62 * S, h * 0.42 * tongue * S, 0, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();
  ctx.strokeStyle = INK; ctx.lineJoin = 'round';
  ctx.lineWidth = 1.5 * S; ctx.stroke(path);
}

function drawLine(ctx, c) {
  const { w = 50, master = 1, bend = 0, lip = 1, t = 1, flat = 0 } = c;
  const arc = (x) => -bend * Math.pow(Math.abs(x / w), flat ? 7 : 2); // flat: straight with dropped ends
  const sx = 50 / w; // master curve is ~100 px wide; rescale to this width
  const f = (x) => (1 - master) * arc(x) + master * catmull(MASTER_LINE, x * sx) + (1 - master) * (bend > 0 ? bend * 0.35 : 0);
  const x0 = master > 0.5 ? -49 / sx : -w, x1 = master > 0.5 ? 49 / sx : w;
  inkStroke(ctx, f, x0, x1, 1.9 * t, 2.7 * t, master > 0.5 ? masterWeight : null);
  lowerLip(ctx, 17, lip);
  if (master > 0.5) lipHighlight(ctx);
}

function drawOpen(ctx, c) {
  const { w, corner = 0, top = 0, depth, sq = 0.5, teeth = 0, tongue = 0, lift = 0 } = c;
  const cy = -corner + depth * 0.15;           // corner height (open mouths drop the jaw a little)
  const p = 2 + sq * 4;                         // superellipse exponent: 2 lens .. 6 boxy
  const topF = (x) => cy - top * (1 - (x / w) ** 2) + corner * (1 - (x / w) ** 2) * 0.6;
  const botF = (x) => cy + depth * Math.pow(Math.max(0, 1 - Math.abs(x / w) ** p), 1 / p);
  const P = new Path2D(), n = 48;
  for (let i = 0; i <= n; i++) { const x = -w + (2 * w * i) / n; i ? P.lineTo(X(x), Y(topF(x))) : P.moveTo(X(x), Y(topF(x))); }
  for (let i = n; i >= 0; i--) { const x = -w + (2 * w * i) / n; P.lineTo(X(x), Y(botF(x))); }
  P.closePath();
  fillInterior(ctx, P, { topY: topF(0), botY: cy + depth, w, teeth, tongue });
  // strong upper lip line, running a hair past the corners (anime convention)
  const ext = 1.5, sl = (topF(w) - topF(w - 1)); // continue along the corner tangent (no hooks)
  const topExt = (x) => (Math.abs(x) <= w ? topF(x) : topF(Math.sign(x) * w) + (Math.abs(x) - w) * sl);
  inkStroke(ctx, topExt, -w - ext, w + ext, 2.2, 2.6);
  if (lift) lowerLip(ctx, cy + depth + 4, 0.55, 10);
}

function drawOval(ctx, c) {
  const { rx, ry, teeth = 0, tongue = 0 } = c;
  const oy = ry * 0.62; // centre: the top of the O sits just above the closed line
  const P = new Path2D();
  ellPath(P, 0, oy, rx, ry); P.closePath();
  fillInterior(ctx, P, { topY: oy - ry, botY: oy + ry, w: rx, teeth, tongue });
  // heavier ink on the upper arc
  ctx.strokeStyle = INK; ctx.lineCap = 'round';
  ctx.lineWidth = 2.3 * S;
  ctx.stroke(ellPath(new Path2D(), 0, oy, rx, ry, Math.PI * 1.08, Math.PI * 1.92));
  lowerLip(ctx, oy + ry + 3.5, 0.5, Math.min(10, rx * 0.8));
}

/** Draw a mouth cell into the canvas. Old-style params ({ smile, open, width, round }) are mapped. */
export function drawMouth(ctx, cell = MOUTH_CELLS.neutral) {
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const c = cell.kind ? cell : legacy(cell);
  // profile stretch of the near half: the line by SIDE_STRETCH; open and round mouths (narrow) more, so a profile
  // shows a small open wedge back from the lips, capped so the shape stays inside the patch (66 of 72 px)
  const half = c.kind === 'oval' ? c.rx : c.kind === 'open' ? c.w + 2 : 50;
  const maxNear = c.kind === 'line' || !c.kind ? 1 + SIDE_STRETCH : c.kind === 'oval' ? Math.min(66, Math.max(half * 3.6, 34)) / half : Math.min(2.4, 66 / half);
  VIEW.near = 1 + (maxNear - 1) * VIEW.side;
  if (c.kind === 'open') drawOpen(ctx, c);
  else if (c.kind === 'oval') drawOval(ctx, c);
  else drawLine(ctx, c);
}

// Phase 1 API compatibility: { smile, open, width, round } -> a cell.
function legacy({ smile = 0.55, open = 0, width = 1, round = 0 }) {
  if (open <= 0.05) {
    const near = Math.abs(smile - 0.55) < 0.05 && Math.abs(width - 1) < 0.05;
    return near ? MOUTH_CELLS.neutral : { kind: 'line', w: 50 * width, master: 0, bend: smile * 9, lip: 1, t: 1 };
  }
  if (round > 0.5) return { kind: 'oval', rx: 8 + 7 * open * width, ry: 9 + 12 * open, teeth: 0, tongue: open };
  return { kind: 'open', w: 40 * width, corner: smile * 4, top: 1, depth: 28 * open, sq: 0.5, teeth: 0.3, tongue: 1 };
}

/** The mouth decal. userData.set(cell) replaces the shape (a MOUTH_CELLS entry, or { smile, open, width, round }
 *  merged onto the current legacy state). */
export function buildMouth() {
  const t = makeCanvasTex(CV_W, CV_H);
  let st = MOUTH_CELLS.neutral;
  drawMouth(t.ctx, st);
  const geo = conformPatch(MOUTH_PLACE.x, MOUTH_PLACE.y - PATCH_DROP * U, MOUTH_PATCH.w, MOUTH_PATCH.h, 36, 20, 0.0007);
  const m = decal('mouth', geo, t.tex, 0);
  const redraw = () => { drawMouth(t.ctx, st); t.tex.needsUpdate = true; };
  m.userData.set = (o = {}) => { st = o.kind ? o : { ...(st.kind ? {} : st), ...o }; redraw(); };
  // Per-camera cheat, stateless (a pure function of the camera in head space). Redraws only when the view changes.
  const cam = new THREE.Vector3();
  let lastKey = '';
  m.onBeforeRender = (r, sc, camera) => {
    cam.setFromMatrixPosition(camera.matrixWorld);
    m.parent.worldToLocal(cam);
    const yaw = THREE.MathUtils.radToDeg(Math.atan2(cam.x, cam.z)); // +: camera on the character's left (+X)
    const ay = Math.abs(yaw);
    const sign = yaw >= 0 ? 1 : -1;
    const far = 1 - 0.3 * smoothV(15, 50, ay);
    const side = smoothV(50, 80, ay);
    const key = sign + ':' + far.toFixed(3) + ':' + side.toFixed(3);
    if (key === lastKey) return;
    lastKey = key;
    Object.assign(VIEW, { sign, far, side });
    redraw();
  };
  m.userData.yawCheat = VIEW;
  m.userData.cells = MOUTH_CELLS;
  return m;
}
