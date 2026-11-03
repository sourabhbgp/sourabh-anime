// OWNER: eyes agent. Everything for the eyes and lids: placement, patch size, front drawing (ball + lid),
// side-view (profile) eye, eye expression state (open, gaze), and the camera swap front <-> profile.
// head.js only calls buildEye(side) and updateEyeForCamera(eye, yaw). eyeShader.js (experimental) is also yours.
// R = character's right = -X = picture LEFT in the front view (gold eye). L = +X (brown eye).
import * as THREE from 'three';
import { COLORS, FACE } from '../../spec.js';
import { makeCanvasTex, conformPatch, sidePatch, decal, toLocalY, hex, INK, SKIN, SKIN_SH, smooth } from './decal.js';
import { eyeMaterial } from './eyeShader.js';

// ---------------------------------------------------------------- placement (edit these to move the eyes)
export const EYE_PLACE = {
  x: FACE.eyeX,            // |x| of the eye centres (head-local = world x)
  y: toLocalY(FACE.eyeY),  // head-local y of the eye centres
};
// Canvas space: S x S px covering the eye patch (EYE_PATCH metres square). Eye is drawn with its OUTER corner on
// the canvas LEFT; the picture-right eye (character's left) is drawn mirrored (mirror = true).
export const EYE_PATCH = { w: 0.072, h: 0.072 };
// Side-view eye patch (z range and height, metres) and the camera yaw (deg) where the profile drawing takes over.
export const PROFILE_PATCH = { z0: 0.045, z1: 0.112, h: 0.06 };
export const PROFILE_SWAP_DEG = 60;

const EYE_MODE = (typeof location !== 'undefined' && new URLSearchParams(location.search).get('eyes')) || 'canvas'; // ?eyes=shader: experimental AnimuEyes port
const S = 512;

function lerp(a, b, t) { return a + (b - a) * t; }

// Eye outline in canvas px (unmirrored). open: 0..1 moves the upper lid down to the lower lid.
// Round 3: traced from the master (public/ref/master.png) through the match view. Units: w = eye width, h = 0.0285 m;
// origin = iris centre. Flat heavy top lid, flat bottom, outer corner a little higher than the inner corner.
function eyeShape(open = 1) {
  const pxPerM = S / EYE_PATCH.w;
  const w = 0.048 * pxPerM, h = 0.0285 * pxPerM;
  const cx = S / 2, cy = S / 2;
  const P = (x, y) => [cx + x * w, cy + y * h];
  const O = P(-0.5, 0.1); // outer corner
  const I = P(0.46, 0.2); // inner corner
  const up = [P(-0.66, -0.6), P(0.4, -0.62)]; // blunt outer end of the white, tucked under the band // flat top at about -0.44 h
  const lo = [P(0.3, 0.6), P(-0.33, 0.6)]; // flat bottom at about +0.49 h (I -> O)
  const closedUp = [P(-0.32, 0.62), P(0.3, 0.63)]; // where the upper lid goes when closed (just above the lower lid)
  const u = up.map((p, i) => [lerp(closedUp[i][0], p[0], open), lerp(closedUp[i][1], p[1], open)]);
  return { O, I, up: u, upOpen: up, lo, w, h, cx, cy, P };
}

function pathEye(ctx, sh) {
  ctx.beginPath();
  ctx.moveTo(...sh.O);
  ctx.bezierCurveTo(...sh.upOpen[0], ...sh.upOpen[1], ...sh.I);
  ctx.bezierCurveTo(...sh.lo[0], ...sh.lo[1], ...sh.O);
  ctx.closePath();
}

// Iris palettes sampled from the master: hard dark upper band, bright saturated lower band, light radial streaks.
const IRIS_LOOK = {
  // round 4 (judge): gold deeper amber-orange on top, saturated gold below (less lemon); brown darker, warmer red-brown
  gold: { top: '#7c3500', top2: '#a8560a', low: '#f8bd14', low2: '#fdd42c', edge: '#e6a00c', streak: [255, 238, 130], rim: '#1c0d02', r: 0.285 },
  brown: { top: '#1c0c07', top2: '#2a130c', low: '#55291b', low2: '#653322', edge: '#3e1f14', streak: [138, 82, 60], rim: '#0d0705', r: 0.305 },
};
// Highlights in picture space, relative to the iris centre, in iris radii (x right, y down): [dx, dy, r, alpha].
// Master: gold eye = big spot upper-left of the pupil + small one left of it; brown eye = big spot right above the
// pupil touching the lash + a faint small one upper-left.
const HIGHLIGHTS = {
  gold: [[-0.28, -0.42, 0.25, 1], [-0.66, -0.22, 0.17, 1]],
  brown: [[0.02, -0.42, 0.26, 1], [-0.6, -0.3, 0.17, 0.3]],
};
// iris radius in eye widths: IRIS_LOOK[look].r (gold ~27 mm, brown 7% bigger as in the master)

/** Eye ball: white, iris, pupil, highlights. gaze in [-1,1] (x: toward picture right, y: up). */
// Far eye in 3/4 (round 4): anime draws the far eye narrower and nearer the nose so it never vanishes behind the
// cheek line. far = 0 (front) .. 1 (camera ~40 deg round to the other side). Applied in eye space (unmirrored).
export const FAR_EYE = { shift: 0.3, squeeze: 0.22 }; // shift toward the nose (eye widths), width squeeze
function farMap(far) {
  const pxPerM = S / EYE_PATCH.w, w = 0.048 * pxPerM;
  const X0 = S / 2 + 0.46 * w; // inner corner stays put, the outer part folds in
  return { X0, sc: 1 - FAR_EYE.squeeze * far, dx: FAR_EYE.shift * far * w };
}
function applyFar(ctx, far) {
  if (!far) return;
  const { X0, sc, dx } = farMap(far);
  ctx.translate(X0 + dx, 0); ctx.scale(sc, 1); ctx.translate(-X0, 0);
}

export function drawEyeBall(ctx, { iris, mirror = false, gazeX = 0, gazeY = 0, far = 0 }) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  const k = ctx.canvas.width / S; ctx.setTransform(k, 0, 0, k, 0, 0); // drawn in 512 units at any canvas size
  const look = iris === COLORS.eyeGold ? 'gold' : 'brown';
  const L = IRIS_LOOK[look];
  ctx.save();
  if (mirror) { ctx.translate(S, 0); ctx.scale(-1, 1); }
  applyFar(ctx, far);
  const sh = eyeShape(1);
  const { w, h, cx, cy } = sh;
  // skin-coloured soft fringe under the white: where the lower line fades out, texture filtering would otherwise mix
  // the white edge with transparent black and draw a false dark line along the inner third
  pathEye(ctx, sh);
  ctx.save(); ctx.shadowColor = SKIN; ctx.shadowBlur = 10; ctx.fillStyle = SKIN; ctx.fill(); ctx.restore();
  ctx.clip();
  // white, with a thin grey shadow band right under the upper lash
  ctx.fillStyle = hex(COLORS.eyeWhite[0]);
  ctx.fillRect(0, 0, S, S);
  ctx.strokeStyle = '#c9c7cc'; ctx.lineWidth = h * 0.2;
  ctx.beginPath(); ctx.moveTo(...sh.O); ctx.bezierCurveTo(...sh.upOpen[0], ...sh.upOpen[1], ...sh.I); ctx.stroke();
  // iris (gaze offsets are in picture space, so undo the mirror for x)
  const gx = (mirror ? -gazeX : gazeX) * w * 0.14;
  const R = w * L.r;
  // iris sits a little high so the upper lash covers its top 10-15% (master), bottom just meets the lower line
  const ix = cx + gx, iy = cy - h * 0.035 - gazeY * h * 0.12;
  const grd = ctx.createLinearGradient(0, iy - R, 0, iy + R);
  grd.addColorStop(0, L.top); grd.addColorStop(0.5, L.top2);
  grd.addColorStop(0.6, L.low); grd.addColorStop(0.8, L.low2); grd.addColorStop(1, L.edge);
  ctx.fillStyle = grd;
  ctx.beginPath(); ctx.arc(ix, iy, R, 0, Math.PI * 2); ctx.fill();
  // radial streaks in the lower half (thin wedges from the pupil outward)
  // irregular soft flecks: jittered angle, width, length and strength (fixed pseudo-random, same every redraw)
  const rnd = (i, k) => { const x = Math.sin(i * 12.9898 + k * 78.233 + (look === 'gold' ? 0 : 4.1)) * 43758.5453; return x - Math.floor(x); };
  const n = 10;
  for (let i = 0; i < n; i++) {
    const a = Math.PI * (0.06 + 0.88 * ((i + 0.5 * rnd(i, 1)) / n)); // canvas y down: 0..PI = lower half
    const da = 0.05 + 0.1 * rnd(i, 2);
    const r0 = R * (0.46 + 0.08 * rnd(i, 3)), r1 = R * (0.66 + 0.22 * rnd(i, 4));
    ctx.fillStyle = `rgba(${L.streak.join(',')},${(0.25 + 0.4 * rnd(i, 5)).toFixed(2)})`;
    ctx.beginPath();
    ctx.moveTo(ix + Math.cos(a - da * 0.4) * r0, iy + Math.sin(a - da * 0.4) * r0);
    ctx.lineTo(ix + Math.cos(a - da) * r1, iy + Math.sin(a - da) * r1);
    ctx.lineTo(ix + Math.cos(a + da) * r1, iy + Math.sin(a + da) * r1);
    ctx.lineTo(ix + Math.cos(a + da * 0.4) * r0, iy + Math.sin(a + da * 0.4) * r0);
    ctx.closePath(); ctx.fill();
  }
  // hard dark rim
  ctx.strokeStyle = L.rim; ctx.lineWidth = w * 0.03;
  ctx.beginPath(); ctx.arc(ix, iy, R - w * 0.012, 0, Math.PI * 2); ctx.stroke();
  // pupil: black, a little above the iris centre
  ctx.fillStyle = '#080503';
  ctx.beginPath(); ctx.ellipse(ix, iy - R * 0.08, R * 0.41, R * 0.43, 0, 0, Math.PI * 2); ctx.fill();
  // highlights in picture space (still clipped to the eye opening)
  ctx.setTransform(k, 0, 0, k, 0, 0);
  const fm = farMap(far), ixf = far ? fm.X0 + (ix - fm.X0) * fm.sc + fm.dx : ix;
  const hx = mirror ? S - ixf : ixf;
  for (const [dx, dy, r, al] of HIGHLIGHTS[look]) {
    ctx.fillStyle = al < 1 ? `rgba(255,226,214,${al})` : '#ffffff';
    ctx.beginPath(); ctx.arc(hx + dx * R, iy + dy * R, r * R, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}

/** Lid layer: lash line, lower lid line, crease, and skin that covers the eye as open goes to 0 (blink). */
export function drawLid(ctx, { iris, mirror = false, open = 1, far = 0, near = 0, arc = 0 }) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  const k = ctx.canvas.width / S; ctx.setTransform(k, 0, 0, k, 0, 0); // drawn in 512 units at any canvas size
  ctx.save();
  if (mirror) { ctx.translate(S, 0); ctx.scale(-1, 1); }
  applyFar(ctx, far);
  const sh = eyeShape(open);
  const { O, I, up, lo, w, h, P } = sh;
  if (arc > 0.5) { // big laugh: the eye squeezed shut into an upward happy arc (^ ^). Skin over the opening, one crescent.
    ctx.fillStyle = SKIN; ctx.strokeStyle = SKIN; ctx.lineWidth = w * 0.06;
    ctx.shadowColor = SKIN; ctx.shadowBlur = 10;
    pathEye(ctx, sh); ctx.fill(); ctx.stroke();
    ctx.shadowBlur = 0;
    const a = P(-0.62, 0.42), b = P(0.58, 0.46);
    ctx.fillStyle = INK;
    ctx.beginPath();
    ctx.moveTo(...a);
    ctx.bezierCurveTo(...P(-0.38, -0.78), ...P(0.3, -0.8), ...b);   // top edge of the crescent
    ctx.bezierCurveTo(...P(0.27, -0.42), ...P(-0.3, -0.4), ...a);   // bottom edge: pointed ends, thick middle
    ctx.closePath(); ctx.fill();
    ctx.restore();
    return;
  }
  if (open < 0.999) {
    // skin above the moving lid, clipped to the eye opening (a bit enlarged)
    ctx.save();
    pathEye(ctx, sh);
    // skin-coloured soft fringe so texture filtering never mixes the skin edge with transparent black (dark ring)
    ctx.shadowColor = SKIN; ctx.shadowBlur = 10;
    ctx.lineWidth = w * 0.06; ctx.strokeStyle = SKIN; ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.clip();
    ctx.fillStyle = SKIN;
    ctx.beginPath();
    ctx.moveTo(O[0] - 40, O[1]); ctx.lineTo(O[0] - 40, 0); ctx.lineTo(I[0] + 40, 0); ctx.lineTo(I[0] + 40, I[1]);
    ctx.lineTo(...I);
    ctx.bezierCurveTo(...up[1], ...up[0], ...O);
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  // lid crease: one thin dark line close above the lash, outer two thirds only (round 4: the soft brown band read
  // as a flat bar; master has a thin crease line hugging the lash)
  if (open > 0.7) {
    ctx.strokeStyle = '#5a2e1c'; ctx.lineCap = 'round'; ctx.globalAlpha = 0.85 * Math.min(1, (open - 0.7) / 0.25);
    ctx.lineWidth = h * 0.035;
    ctx.beginPath();
    ctx.moveTo(...P(-0.4, -0.52));
    ctx.bezierCurveTo(...P(-0.28, -0.66), ...P(0.0, -0.7), ...P(0.2, -0.67));
    ctx.stroke();
    ctx.globalAlpha = 1;
  }
  // upper lash (round 6, pixel-scanned against the master): a band of near-constant thickness offset from the lid
  // curve (about 12-13 px in the 1080 match frame over the outer half), ending in a sharp point past the white.
  // The wing leaves the lid before the corner, so the outer corner of the white keeps only a thin line.
  const bez = (t, a, b, c, d) => (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d;
  const dbz = (t, a, b, c, d) => 3 * (1 - t) ** 2 * (b - a) + 6 * (1 - t) * t * (c - b) + 3 * t * t * (d - c);
  const at = (t) => [bez(t, O[0], up[0][0], up[1][0], I[0]), bez(t, O[1], up[0][1], up[1][1], I[1])];
  const tan = (t) => { const x = dbz(t, O[0], up[0][0], up[1][0], I[0]), y = dbz(t, O[1], up[0][1], up[1][1], I[1]), l = Math.hypot(x, y) || 1; return [x / l, y / l]; };
  const gold = iris === COLORS.eyeGold;
  const thick = (t) => { // lash thickness above the lid curve, in h
    const inner = gold ? 0.115 : 0.1; // gold band is a little heavier on the inner side (master)
    const body = t < 0.5 ? 0.135 : lerp(0.135, inner, Math.min(1, (t - 0.5) / 0.2));
    return (t > 0.8 ? lerp(inner, 0.045, (t - 0.8) / 0.2) : body) * h * (0.6 + 0.4 * open);
  };
  const off = (t) => { const p = at(t), d = tan(t), k = thick(t); return [p[0] + d[1] * k, p[1] - d[0] * k]; };
  // wing (round 7, column-scanned against the master): the band keeps its thickness to the end of the white, then the
  // corner wedge hangs down beside the white: F = sharp tip up and out, A = wedge bottom, then O. Everything folds onto
  // the corner as the eye closes, and the wing is shorter on the near eye in 3/4, where the patch stretches.
  const fold = Math.min(1, open * 1.6);
  const F = [O[0] - w * (0.14 * fold - 0.03 * near), O[1] - h * 0.37 * open];
  const A = [lerp(O[0], P(-0.55, -0.06)[0], fold), lerp(O[1], P(-0.55, -0.06)[1], open)];
  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.moveTo(...F);
  ctx.lineTo(...A);
  ctx.lineTo(...O);
  for (let t = 0.04; t <= 1.0001; t += 0.04) { // under-edge on the lid; overlaps the iris top, not the outer white
    const p = at(t); ctx.lineTo(p[0], p[1] + h * 0.045 * (1 - t * 0.6) * smooth(0.12, 0.3, t));
  }
  for (let t = 1; t >= 0.3; t -= 0.04) ctx.lineTo(...off(t));
  ctx.quadraticCurveTo(lerp(P(-0.5, -0.47)[0], O[0], 1 - open), lerp(P(-0.5, -0.47)[1], O[1], 1 - open), ...F);
  ctx.closePath();
  ctx.fill();
  // inner end: two clean swept strokes leaving the band and running along the lid toward the inner corner (master)
  if (open > 0.5) {
    const nrm = (t, k) => { const q = off(t), d = tan(t); return [q[0] + d[1] * k * h, q[1] - d[0] * k * h]; };
    for (const [t0, t1, tip, lift] of [[0.6, 0.72, 0.9, 0.075], [0.72, 0.82, 1.0, 0.09]]) {
      const mid = (t0 + tip) / 2, e = nrm(tip, lift);
      ctx.beginPath();
      ctx.moveTo(...nrm(t0, -0.04));
      ctx.quadraticCurveTo(...nrm(mid, lift * 1.15), ...e);
      ctx.quadraticCurveTo(...nrm((t1 + tip) / 2, lift * 0.35), ...nrm(t1, -0.04));
      ctx.closePath(); ctx.fill();
    }
  }
  // lower lid (round 4): open, not a closed outline. Thin line from the outer corner along the bottom that fades
  // out before the inner corner (gradient to transparent); no under-eye shadow band.
  ctx.lineCap = 'round';
  const lg = ctx.createLinearGradient(O[0], 0, I[0], 0);
  lg.addColorStop(0, 'rgba(26,18,16,1)'); lg.addColorStop(0.45, 'rgba(26,18,16,0.95)');
  lg.addColorStop(0.67, 'rgba(26,18,16,0.4)'); lg.addColorStop(0.8, 'rgba(26,18,16,0)');
  ctx.strokeStyle = lg; ctx.lineWidth = h * 0.04;
  ctx.beginPath(); ctx.moveTo(I[0] - w * 0.04, I[1] + h * 0.06);
  ctx.bezierCurveTo(lo[0][0], lo[0][1] + h * 0.015, lo[1][0], lo[1][1] + h * 0.015, O[0] + w * 0.03, O[1] + h * 0.04);
  ctx.stroke();
  ctx.restore();
}

// ---------------------------------------------------------------- profile eye
// Side-view anime eye ("<" wedge opening toward the front), drawn for a patch projected from the side.
// Canvas u runs along Z (back -> front = left -> right), v along Y. Geometry in metres: zf = front edge of the eye.
export function drawProfileEye(ctx, { iris, open = 1, zf = 0.096 }) {
  const W = ctx.canvas.width, Hh = ctx.canvas.height;
  const { z0, z1, h } = PROFILE_PATCH;
  const P = (z, dy) => [((z - z0) / (z1 - z0)) * W, Hh / 2 - (dy / h) * Hh];
  const sx = W / (z1 - z0), sy = Hh / h;
  const L = IRIS_LOOK[iris === COLORS.eyeGold ? 'gold' : 'brown'];
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, W, Hh);
  const o = Math.max(0.04, open);
  // Round 3: same character as the front eye: heavy, nearly straight upper lid sloping back to the corner,
  // narrow opening, flat lower lid. FT/FB = front top/bottom, C = back (outer) corner.
  const FT = P(zf, 0.0105 * o), FB = P(zf - 0.0015, -0.0115), C = P(zf - 0.026, 0.0012);
  const top0 = P(zf - 0.012, 0.0098 * o), bot0 = P(zf - 0.012, -0.0105);
  const eyePath = new Path2D();
  eyePath.moveTo(...FT);
  eyePath.quadraticCurveTo(...top0, ...C);
  eyePath.quadraticCurveTo(...bot0, ...FB);
  eyePath.quadraticCurveTo(...P(zf + 0.0012, 0), ...FT);
  eyePath.closePath();
  if (open > 0.08) {
    ctx.save();
    ctx.clip(eyePath);
    ctx.fillStyle = hex(COLORS.eyeWhite[0]); ctx.fillRect(0, 0, W, Hh);
    ctx.strokeStyle = '#c9c7cc'; ctx.lineWidth = 0.004 * sy;
    ctx.beginPath(); ctx.moveTo(...FT); ctx.quadraticCurveTo(...top0, ...C); ctx.stroke();
    // iris: narrow tall ellipse at the front, dark upper band, bright lower band, black pupil, one highlight
    const [ix, iy] = P(zf - 0.0055, -0.0005);
    const rx = 0.0058 * sx, ry = 0.0145 * sy;
    const grd = ctx.createLinearGradient(0, iy - ry, 0, iy + ry);
    grd.addColorStop(0, L.top); grd.addColorStop(0.5, L.top2); grd.addColorStop(0.6, L.low);
    grd.addColorStop(0.8, L.low2); grd.addColorStop(1, L.edge);
    ctx.fillStyle = grd;
    ctx.beginPath(); ctx.ellipse(ix, iy, rx, ry, 0, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = L.rim; ctx.lineWidth = 0.0012 * sx;
    ctx.stroke();
    ctx.fillStyle = '#080503';
    ctx.beginPath(); ctx.ellipse(ix + rx * 0.15, iy + ry * 0.05, rx * 0.42, ry * 0.4, 0, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#ffffff';
    ctx.beginPath(); ctx.ellipse(ix - rx * 0.1, iy - ry * 0.32, rx * 0.3, ry * 0.15, 0, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  } else {
    // closed: skin over the opening (ink lash on top draws the closed line)
    ctx.fillStyle = SKIN; ctx.fill(eyePath);
  }
  // upper lash: same band as the front lash (about 3.5 mm above the lid), tapering to a sharp point up and back
  const tip = P(zf - 0.033, 0.0032 * o + 0.0008);
  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.moveTo(FT[0] + 0.0012 * sx, FT[1] - 0.003 * sy);
  ctx.quadraticCurveTo(top0[0], top0[1] - 0.0042 * sy, ...tip);
  ctx.lineTo(...C);
  ctx.quadraticCurveTo(top0[0], top0[1] + 0.0005 * sy, FT[0] - 0.0008 * sx, FT[1] + 0.0005 * sy);
  ctx.closePath();
  ctx.fill();
  // lower line: thin, from the corner to the front
  ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.lineWidth = 0.0011 * sy;
  ctx.beginPath(); ctx.moveTo(...P(zf - 0.0262, 0.0012));
  ctx.quadraticCurveTo(...P(zf - 0.012, -0.0108), ...P(zf - 0.003, -0.0118));
  ctx.stroke();
}

// ---------------------------------------------------------------- build
/** One eye group: front ball + lid decals, side-view profile decal. userData.set({ open, gazeX, gazeY }). */
export function buildEye(side) {
  const R = side === 'R';
  const mirror = !R; // eyes are drawn with the outer corner on the canvas left (= picture-left eye)
  const x = (R ? -1 : 1) * EYE_PLACE.x;
  const y = EYE_PLACE.y;
  const g = new THREE.Group();
  g.name = 'eye' + side;
  const geo = conformPatch(x, y, EYE_PATCH.w, EYE_PATCH.h, 28, 28, 0.0006);

  const iris = R ? COLORS.eyeGold : COLORS.eyeBrown;
  if (EYE_MODE === 'shader') {
    const shared = { uOpen: { value: 1 }, uLook: { value: new THREE.Vector2() } };
    const opts = { iris, white: COLORS.eyeWhite[0], whiteShade: COLORS.eyeWhite[1], line: COLORS.line, flip: R ? 1 : -1, shared };
    const ballMesh = new THREE.Mesh(geo, eyeMaterial({ ...opts, layer: 0 }));
    ballMesh.name = 'eye' + side + 'Ball'; ballMesh.renderOrder = 10;
    const lidMesh = new THREE.Mesh(geo, eyeMaterial({ ...opts, layer: 1 }));
    lidMesh.name = 'lid' + side; lidMesh.renderOrder = 11;
    g.add(ballMesh, lidMesh);
    g.userData.set = ({ open, gazeX, gazeY } = {}) => {
      if (open !== undefined) shared.uOpen.value = open;
      if (gazeX !== undefined) shared.uLook.value.x = gazeX * 0.08;
      if (gazeY !== undefined) shared.uLook.value.y = gazeY * 0.05;
    };
    g.userData.lid = lidMesh;
    return g;
  }
  const ball = makeCanvasTex(1024, 1024);
  const state = { iris, mirror, gazeX: 0, gazeY: 0, open: 1, far: 0, near: 0 };
  drawEyeBall(ball.ctx, state);
  const ballMesh = decal('eye' + side + 'Ball', geo, ball.tex, 0);

  const lid = makeCanvasTex(1024, 1024);
  drawLid(lid.ctx, state);
  const lidMesh = decal('lid' + side, geo, lid.tex, 1);

  // Profile eye: a separate side-view drawing on a patch projected from the side. Swapped in (anime-style,
  // no blend) when the camera is more than PROFILE_SWAP_DEG round to this eye's side; see updateEyeForCamera().
  const prof = makeCanvasTex(512, 460);
  drawProfileEye(prof.ctx, state);
  const { z0, z1, h } = PROFILE_PATCH;
  const profMesh = decal('eye' + side + 'Profile', sidePatch(R ? -1 : 1, y, z0, z1, h), prof.tex, 1);
  profMesh.material.side = THREE.DoubleSide;
  profMesh.visible = false;

  g.add(ballMesh, lidMesh, profMesh);
  g.userData.side = side;
  g.userData.front = [ballMesh, lidMesh];
  g.userData.profile = profMesh;
  // Phase 2 API
  g.userData.set = (o = {}) => {
    Object.assign(state, o);
    drawEyeBall(ball.ctx, state); ball.tex.needsUpdate = true;
    drawLid(lid.ctx, state); lid.tex.needsUpdate = true;
    drawProfileEye(prof.ctx, state); prof.tex.needsUpdate = true;
  };
  g.userData.lid = lidMesh;
  return g;
}

/** Called every frame by head.js with the camera yaw in head space (deg, + = camera on the character's left). */
export function updateEyeForCamera(eye, yaw) {
  if (!eye.userData.profile) return;
  const sgn = eye.userData.side === 'L' ? 1 : -1;
  const prof = sgn * yaw > PROFILE_SWAP_DEG;
  eye.userData.profile.visible = prof;
  for (const m of eye.userData.front) m.visible = !prof;
  // Far eye in 3/4 (round 4): redraw it narrower and shifted toward the nose (see FAR_EYE) so it reads past the cheek.
  const far = Math.round(smooth(10, 40, -sgn * yaw) * 20) / 20; // quantized: redraw only when it changes
  const near = Math.round(smooth(10, 40, sgn * yaw) * 20) / 20;
  if (eye.userData.far !== far || eye.userData.near !== near) {
    eye.userData.far = far; eye.userData.near = near; eye.userData.set({ far, near });
  }
}
