// OWNER: head (face structure) agent. Anime ears (round 4).
// Each ear is a thin, slightly cupped plate with a code-drawn texture: C-shaped helix rim, antihelix fold, dark
// concha bowl opening forward, ink outline on the outer edge only (no seam where it meets the head). The cut-out
// comes from the texture alpha. A second (back-facing) plate shows the plain back of the ear.
// The flare angle (how far the ear opens out from the head) is a camera cheat: wide in the front view so the
// silhouette matches the master, easing back as the camera turns so 3/4 and side views do not show paddles.
import * as THREE from 'three';
import { makeCanvasTex, hex, INK, SKIN, SKIN_SH, smooth } from './decal.js';
import { COLORS } from '../../spec.js';
const LINE_SKIN = hex(COLORS.lineSkin), LINE_OUT = hex(COLORS.lineSkinOuter);

// ---------------------------------------------------------------- placement and size (head-local metres)
export const EAR = {
  root: [0.071, -0.033, -0.012], // where the ear's front edge meets the head (L side; R is mirrored)
  depth: 0.05,                   // root -> back edge
  height: 0.066,                 // top (about brow-line) to lobe
  cup: 0.005,                    // how much the rim curls toward the front
  flareFront: 0.66,              // rad: front view (master: outer edge ~115 mm from the centre)
  flareSide: 0.34,               // rad: from about 75 deg of yaw on (side view)
  tiltTop: 0.2,                  // rad: top of the ear tilts outward (master)
};

// Ear outline in canvas units: X 0 = root (face side) .. 1 = back edge; Y 0 = top .. 1 = lobe.
function earPath(W, H) {
  const P = (x, y) => [x * W, y * H];
  const p = new Path2D();
  p.moveTo(...P(0.04, 0.16));
  p.bezierCurveTo(...P(0.2, 0.0), ...P(0.72, -0.02), ...P(0.93, 0.14)); // helix top
  p.bezierCurveTo(...P(1.04, 0.26), ...P(1.0, 0.5), ...P(0.86, 0.66));  // back edge
  p.bezierCurveTo(...P(0.74, 0.8), ...P(0.66, 0.98), ...P(0.42, 0.99)); // down to the lobe
  p.bezierCurveTo(...P(0.24, 1.0), ...P(0.12, 0.92), ...P(0.04, 0.8));  // lobe -> root bottom
  return p; // open at the root (x = 0.04): that edge goes into the head
}

// Round 6: layers on the same plate. Base (skin + ink), then a soft dark bowl (front view) or the comma (3/4, side),
// then the thin lines on top. The bowl and comma crossfade with the camera in updateEarForCamera().
function earFill(W, H) {
  const fill = new Path2D(earPath(W, H));
  fill.lineTo(-0.05 * W, 0.8 * H); fill.lineTo(-0.05 * W, 0.16 * H); fill.closePath();
  return fill;
}

function drawEarBase(ctx) {
  const W = ctx.canvas.width, H = ctx.canvas.height;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = SKIN; ctx.fill(earFill(W, H));
  ctx.strokeStyle = LINE_OUT; ctx.lineWidth = W * 0.035; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.stroke(earPath(W, H));
}

function drawEarBowl(ctx) {
  // one dark inner bowl filling the inside of the ear, soft edge (master front view)
  const W = ctx.canvas.width, H = ctx.canvas.height;
  const P = (x, y) => [x * W, y * H];
  ctx.clearRect(0, 0, W, H);
  ctx.save(); ctx.clip(earFill(W, H));
  ctx.filter = `blur(${Math.round(W * 0.035)}px)`;
  ctx.fillStyle = hex(0x8f5635);
  ctx.beginPath();
  ctx.moveTo(...P(-0.05, 0.26));
  ctx.bezierCurveTo(...P(0.25, 0.14), ...P(0.72, 0.16), ...P(0.76, 0.36));
  ctx.bezierCurveTo(...P(0.8, 0.56), ...P(0.6, 0.76), ...P(0.36, 0.8));
  ctx.bezierCurveTo(...P(0.2, 0.82), ...P(0.05, 0.76), ...P(-0.05, 0.7));
  ctx.closePath(); ctx.fill();
  ctx.filter = 'none';
  // crisp darker fold inside the bowl, with a clear edge (master)
  ctx.fillStyle = hex(0x6b3a22);
  ctx.beginPath();
  ctx.moveTo(...P(0.02, 0.4));
  ctx.bezierCurveTo(...P(0.2, 0.3), ...P(0.46, 0.38), ...P(0.46, 0.52));
  ctx.bezierCurveTo(...P(0.46, 0.64), ...P(0.26, 0.7), ...P(0.02, 0.66));
  ctx.bezierCurveTo(...P(0.16, 0.6), ...P(0.26, 0.56), ...P(0.24, 0.5));
  ctx.bezierCurveTo(...P(0.22, 0.45), ...P(0.12, 0.42), ...P(0.02, 0.4));
  ctx.closePath(); ctx.fill();
  ctx.restore();
}

function drawEarComma(ctx) {
  // small crisp comma at the ear opening, tail curling under the fold (3/4 and side)
  const W = ctx.canvas.width, H = ctx.canvas.height;
  const P = (x, y) => [x * W, y * H];
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = SKIN_SH;
  ctx.beginPath();
  ctx.moveTo(...P(0.07, 0.47));
  ctx.bezierCurveTo(...P(0.16, 0.4), ...P(0.36, 0.42), ...P(0.4, 0.52));
  ctx.bezierCurveTo(...P(0.44, 0.62), ...P(0.3, 0.7), ...P(0.12, 0.68));
  ctx.bezierCurveTo(...P(0.22, 0.62), ...P(0.24, 0.55), ...P(0.07, 0.47));
  ctx.closePath(); ctx.fill();
}

function drawEarLines(ctx) {
  const W = ctx.canvas.width, H = ctx.canvas.height;
  const P = (x, y) => [x * W, y * H];
  ctx.clearRect(0, 0, W, H);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  // rim line (helix): thin, follows the outer edge just inside it, top and back
  ctx.strokeStyle = LINE_SKIN; ctx.lineWidth = W * 0.022;
  ctx.beginPath(); ctx.moveTo(...P(0.2, 0.14));
  ctx.bezierCurveTo(...P(0.42, 0.06), ...P(0.78, 0.08), ...P(0.85, 0.25));
  ctx.bezierCurveTo(...P(0.91, 0.4), ...P(0.84, 0.58), ...P(0.7, 0.7));
  ctx.stroke();
  // one inner fold (antihelix): from under the rim top, curving down behind the bowl
  ctx.lineWidth = W * 0.02;
  ctx.beginPath(); ctx.moveTo(...P(0.34, 0.24));
  ctx.bezierCurveTo(...P(0.58, 0.2), ...P(0.68, 0.36), ...P(0.6, 0.55));
  ctx.quadraticCurveTo(...P(0.54, 0.7), ...P(0.4, 0.78));
  ctx.stroke();
}

function drawEarBack(ctx) {
  const W = ctx.canvas.width, H = ctx.canvas.height;
  ctx.clearRect(0, 0, W, H);
  const outline = earPath(W, H);
  const fill = new Path2D(outline); fill.lineTo(-0.05 * W, 0.8 * H); fill.lineTo(-0.05 * W, 0.16 * H); fill.closePath();
  ctx.fillStyle = SKIN_SH; ctx.fill(fill);
  ctx.strokeStyle = LINE_OUT; ctx.lineWidth = W * 0.035; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  ctx.stroke(outline);
}

function plateGeometry() {
  const { depth: D, height: Hh, cup } = EAR;
  const geo = new THREE.PlaneGeometry(D, Hh, 18, 24);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const u = pos.getX(i) / D + 0.5;          // 0 root .. 1 back
    const v = pos.getY(i) / Hh;               // -0.5 .. 0.5
    const r2 = ((u - 0.55) / 0.55) ** 2 + (v / 0.5) ** 2;
    // local frame: ear extends along -z, normal +x (front face), rim curls toward +x
    pos.setXYZ(i, cup * Math.min(1, r2), pos.getY(i), -u * D);
  }
  geo.computeVertexNormals();
  return geo;
}

let TEX = null;
function textures() {
  if (!TEX) {
    const make = (fn) => { const t = makeCanvasTex(512, 672); fn(t.ctx); return t.tex; };
    TEX = { base: make(drawEarBase), bowl: make(drawEarBowl), comma: make(drawEarComma), lines: make(drawEarLines), back: make(drawEarBack) };
  }
  return TEX;
}

/** side 'L' (+X) or 'R' (-X). Group origin = ear root; updateEarForCamera() sets the flare. */
export function buildEar(side) {
  const s = side === 'L' ? 1 : -1;
  const g = new THREE.Group();
  g.name = 'ear' + side;
  g.position.set(s * EAR.root[0], EAR.root[1], EAR.root[2]);
  const T = textures();
  const geo = plateGeometry();
  const front = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: T.base, alphaTest: 0.5, side: THREE.FrontSide }));
  const back = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: T.back, alphaTest: 0.5, side: THREE.BackSide }));
  front.name = 'ear' + side + 'Front'; back.name = 'ear' + side + 'Back';
  const layer = (name, map, order) => {
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map, transparent: true, depthWrite: false, side: THREE.FrontSide }));
    m.name = 'ear' + side + name; m.renderOrder = order;
    return m;
  };
  const bowl = layer('Bowl', T.bowl, 5), comma = layer('Comma', T.comma, 6), lines = layer('Lines', T.lines, 7);
  g.userData.bowl = bowl; g.userData.comma = comma;
  const plate = new THREE.Group();
  plate.add(front, back, bowl, comma, lines);
  if (s < 0) plate.scale.x = -1; // mirror for the right ear
  g.add(plate);
  g.userData.side = s;
  updateEarForCamera(g, 0);
  return g;
}

/** yaw: camera yaw in head space (deg). Front: wide flare (master silhouette); side: ear eases toward the head. */
export function updateEarForCamera(ear, yaw) {
  const s = ear.userData.side;
  const flare = EAR.flareFront + (EAR.flareSide - EAR.flareFront) * smooth(25, 75, Math.abs(yaw));
  ear.rotation.set(0, -s * flare, -s * EAR.tiltTop, 'YZX');
  const side = smooth(14, 38, Math.abs(yaw)); // front: soft bowl; 3/4 and side: the comma
  ear.userData.bowl.material.opacity = 1 - side;
  ear.userData.comma.material.opacity = side;
}
