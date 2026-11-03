// OWNER: eyes agent. Everything for the eyes and lids: placement, patch size, front drawing (ball + lid),
// side-view (profile) eye, eye expression state (open, gaze), and the camera swap front <-> profile.
// head.js only calls buildEye(side) and updateEyeForCamera(eye, yaw). eyeShader.js (experimental) is also yours.
// R = character's right = -X = picture LEFT in the front view (gold eye). L = +X (brown eye).
import * as THREE from 'three';
import { COLORS, FACE } from '../../spec.js';
import { makeCanvasTex, conformPatch, sidePatch, decal, toLocalY, hex, INK, SKIN, SKIN_SH } from './decal.js';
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
  const up = [P(-0.38, -0.67), P(0.3, -0.66)]; // flat top at about -0.44 h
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
  gold: { top: '#7a3c02', top2: '#9a5204', low: '#f7c21e', low2: '#fde050', edge: '#e39b0c', streak: 'rgba(255,246,170,0.75)', rim: '#1c0d02' },
  brown: { top: '#21110b', top2: '#2e1912', low: '#5e3829', low2: '#6f4433', edge: '#45291d', streak: 'rgba(140,96,76,0.75)', rim: '#0d0705' },
};
// Highlights in picture space, relative to the iris centre, in iris radii (x right, y down): [dx, dy, r, alpha].
// Master: gold eye = big spot upper-left of the pupil + small one left of it; brown eye = big spot right above the
// pupil touching the lash + a faint small one upper-left.
const HIGHLIGHTS = {
  gold: [[-0.28, -0.58, 0.25, 1], [-0.66, -0.36, 0.17, 1]],
  brown: [[0.02, -0.66, 0.28, 1], [-0.6, -0.5, 0.17, 0.3]],
};
const IRIS_R = 0.285; // iris radius in eye widths (~27 mm iris)

/** Eye ball: white, iris, pupil, highlights. gaze in [-1,1] (x: toward picture right, y: up). */
export function drawEyeBall(ctx, { iris, mirror = false, gazeX = 0, gazeY = 0 }) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  const k = ctx.canvas.width / S; ctx.setTransform(k, 0, 0, k, 0, 0); // drawn in 512 units at any canvas size
  const look = iris === COLORS.eyeGold ? 'gold' : 'brown';
  const L = IRIS_LOOK[look];
  ctx.save();
  if (mirror) { ctx.translate(S, 0); ctx.scale(-1, 1); }
  const sh = eyeShape(1);
  const { w, h, cx, cy } = sh;
  pathEye(ctx, sh);
  ctx.clip();
  // white, with a thin grey shadow band right under the upper lash
  ctx.fillStyle = hex(COLORS.eyeWhite[0]);
  ctx.fillRect(0, 0, S, S);
  ctx.strokeStyle = '#c9c7cc'; ctx.lineWidth = h * 0.2;
  ctx.beginPath(); ctx.moveTo(...sh.O); ctx.bezierCurveTo(...sh.upOpen[0], ...sh.upOpen[1], ...sh.I); ctx.stroke();
  // iris (gaze offsets are in picture space, so undo the mirror for x)
  const gx = (mirror ? -gazeX : gazeX) * w * 0.14;
  const R = w * IRIS_R;
  const ix = cx + gx, iy = cy + h * 0.05 - gazeY * h * 0.12;
  const grd = ctx.createLinearGradient(0, iy - R, 0, iy + R);
  grd.addColorStop(0, L.top); grd.addColorStop(0.5, L.top2);
  grd.addColorStop(0.6, L.low); grd.addColorStop(0.8, L.low2); grd.addColorStop(1, L.edge);
  ctx.fillStyle = grd;
  ctx.beginPath(); ctx.arc(ix, iy, R, 0, Math.PI * 2); ctx.fill();
  // radial streaks in the lower half (thin wedges from the pupil outward)
  ctx.fillStyle = L.streak;
  const n = 9;
  for (let i = 0; i < n; i++) {
    const a = Math.PI * (0.12 + 0.76 * (i / (n - 1))); // canvas y down: 0..PI = lower half
    const da = 0.1 + 0.05 * ((i * 7) % 3) / 2;
    const r0 = R * 0.48, r1 = R * (0.8 + 0.06 * ((i * 5) % 3) / 2);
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
  const hx = mirror ? S - ix : ix;
  for (const [dx, dy, r, al] of HIGHLIGHTS[look]) {
    ctx.fillStyle = al < 1 ? `rgba(255,226,214,${al})` : '#ffffff';
    ctx.beginPath(); ctx.arc(hx + dx * R, iy + dy * R, r * R, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}

/** Lid layer: lash line, lower lid line, crease, and skin that covers the eye as open goes to 0 (blink). */
export function drawLid(ctx, { mirror = false, open = 1 }) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  const k = ctx.canvas.width / S; ctx.setTransform(k, 0, 0, k, 0, 0); // drawn in 512 units at any canvas size
  ctx.save();
  if (mirror) { ctx.translate(S, 0); ctx.scale(-1, 1); }
  const sh = eyeShape(open);
  const { O, I, up, lo, w, h, P } = sh;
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
  // lid crease: soft skin-shadow stroke above the lash (master has it; kept light so it never reads as a 2nd brow)
  if (open > 0.7) {
    ctx.strokeStyle = SKIN_SH; ctx.lineCap = 'round'; ctx.globalAlpha = 0.55 * Math.min(1, (open - 0.7) / 0.25);
    ctx.lineWidth = h * 0.07;
    ctx.beginPath();
    ctx.moveTo(...P(-0.42, -0.5));
    ctx.bezierCurveTo(...P(-0.27, -0.68), ...P(0.12, -0.72), ...P(0.32, -0.64));
    ctx.stroke();
    ctx.globalAlpha = 1;
  }
  // upper lash: one filled wedge. Bottom edge follows the lid; thick over the outer third, thin at the inner
  // corner; the outer end sweeps up and out into a pointed flick past the white.
  const tOut = h * 0.13, tIn = h * 0.055;
  const F = [O[0] - w * 0.14, O[1] - h * (0.06 + 0.24 * open)]; // flick tip (up and out)
  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.moveTo(...F);
  ctx.quadraticCurveTo(O[0] - w * 0.06, O[1] - h * 0.02, O[0] + w * 0.01, O[1] + h * 0.03); // under-edge to the corner
  ctx.bezierCurveTo(up[0][0], up[0][1] + h * 0.05, up[1][0], up[1][1] + h * 0.04, I[0] + w * 0.005, I[1] + h * 0.02);
  ctx.lineTo(I[0] + w * 0.03, I[1] - tIn * 0.6);
  ctx.bezierCurveTo(up[1][0], up[1][1] - tIn * 1.5, up[0][0] - w * 0.03, up[0][1] - tOut * 1.1, F[0] + w * 0.01, F[1] - h * 0.01);
  ctx.closePath();
  ctx.fill();
  // inner-corner point (tear duct): small dark tick
  ctx.beginPath();
  ctx.moveTo(I[0] + w * 0.02, I[1] - h * 0.02);
  ctx.lineTo(I[0] - w * 0.02, I[1] + h * 0.07);
  ctx.lineTo(I[0] - w * 0.04, I[1] + h * 0.01);
  ctx.closePath(); ctx.fill();
  // lower lid: thin dark line the whole way across, skin shadow under it
  ctx.lineCap = 'round';
  ctx.save();
  ctx.beginPath(); ctx.rect(0, 0, S, S); // clip to OUTSIDE the eye opening so the shadow never tints the white
  ctx.moveTo(...O); ctx.bezierCurveTo(...sh.upOpen[0], ...sh.upOpen[1], ...I); ctx.bezierCurveTo(...lo[0], ...lo[1], ...O);
  ctx.clip('evenodd');
  ctx.strokeStyle = SKIN_SH; ctx.globalAlpha = 0.35; ctx.lineWidth = h * 0.09;
  ctx.beginPath(); ctx.moveTo(...P(0.3, 0.6));
  ctx.bezierCurveTo(lo[0][0], lo[0][1] + h * 0.08, lo[1][0], lo[1][1] + h * 0.08, O[0] + w * 0.1, O[1] + h * 0.14);
  ctx.stroke(); ctx.globalAlpha = 1;
  ctx.restore();
  ctx.strokeStyle = INK; ctx.lineWidth = h * 0.045;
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
  // upper lash: thick wedge along the lid from the front-top back past the corner, ending in a flick up and back
  const t = 0.0048 * sy;
  const tip = P(zf - 0.034, 0.0045 * o + 0.0005);
  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.moveTo(FT[0] + 0.0012 * sx, FT[1] - t * 0.45);
  ctx.quadraticCurveTo(top0[0], top0[1] - t * 1.15, ...tip);
  ctx.quadraticCurveTo(C[0] + 0.002 * sx, C[1] - t * 0.1, C[0] + 0.004 * sx, C[1] + t * 0.15);
  ctx.quadraticCurveTo(top0[0], top0[1] + t * 0.35, FT[0] - 0.0008 * sx, FT[1] + t * 0.35);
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
  const state = { iris, mirror, gazeX: 0, gazeY: 0, open: 1 };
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
}
