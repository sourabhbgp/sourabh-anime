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

function drawEarFront(ctx) {
  const W = ctx.canvas.width, H = ctx.canvas.height;
  const P = (x, y) => [x * W, y * H];
  ctx.clearRect(0, 0, W, H);
  const outline = earPath(W, H);
  const fill = new Path2D(outline); fill.lineTo(...P(-0.05, 0.8)); fill.lineTo(...P(-0.05, 0.16)); fill.closePath();
  ctx.fillStyle = SKIN; ctx.fill(fill);
  ctx.save(); ctx.clip(fill);
  // inner ear (master): one soft shaded area inside the rim (no isolated disc), then a darker crescent at the
  // ear opening near the root, then the rim fold line
  ctx.fillStyle = SKIN_SH;
  ctx.beginPath();
  ctx.moveTo(...P(0.1, 0.3));
  ctx.bezierCurveTo(...P(0.3, 0.14), ...P(0.74, 0.16), ...P(0.76, 0.36));
  ctx.bezierCurveTo(...P(0.78, 0.56), ...P(0.6, 0.76), ...P(0.36, 0.8));
  ctx.bezierCurveTo(...P(0.2, 0.82), ...P(0.08, 0.74), ...P(0.06, 0.62));
  ctx.closePath(); ctx.fill();
  // concha crescent: darker, opening toward the root (front), not round
  ctx.fillStyle = hex(0x93512f);
  ctx.beginPath();
  ctx.moveTo(...P(0.06, 0.42));
  ctx.bezierCurveTo(...P(0.2, 0.36), ...P(0.42, 0.44), ...P(0.42, 0.56));
  ctx.bezierCurveTo(...P(0.42, 0.68), ...P(0.22, 0.72), ...P(0.06, 0.66));
  ctx.bezierCurveTo(...P(0.18, 0.62), ...P(0.26, 0.58), ...P(0.24, 0.53));
  ctx.bezierCurveTo(...P(0.22, 0.47), ...P(0.14, 0.45), ...P(0.06, 0.42));
  ctx.closePath(); ctx.fill();
  ctx.restore();
  // helix fold: thin brown line just inside the rim (the C)
  ctx.strokeStyle = LINE_SKIN; ctx.lineCap = 'round'; ctx.lineWidth = W * 0.026;
  ctx.beginPath(); ctx.moveTo(...P(0.22, 0.13));
  ctx.bezierCurveTo(...P(0.45, 0.05), ...P(0.8, 0.08), ...P(0.86, 0.26));
  ctx.bezierCurveTo(...P(0.92, 0.42), ...P(0.84, 0.58), ...P(0.72, 0.68));
  ctx.stroke();
  // antihelix fold: one brown line, a Y that starts under the rim and curves down behind the bowl
  ctx.strokeStyle = LINE_SKIN; ctx.lineCap = 'round'; ctx.lineWidth = W * 0.026;
  ctx.beginPath(); ctx.moveTo(...P(0.3, 0.24));
  ctx.bezierCurveTo(...P(0.55, 0.2), ...P(0.68, 0.34), ...P(0.62, 0.55));
  ctx.quadraticCurveTo(...P(0.56, 0.72), ...P(0.4, 0.8));
  ctx.stroke();
  ctx.beginPath(); ctx.moveTo(...P(0.62, 0.36)); ctx.quadraticCurveTo(...P(0.72, 0.3), ...P(0.74, 0.22)); ctx.stroke();
  // outer ink line (not along the root)
  ctx.strokeStyle = LINE_OUT; ctx.lineWidth = W * 0.04; ctx.lineJoin = 'round';
  ctx.stroke(outline);
}

function drawEarBack(ctx) {
  const W = ctx.canvas.width, H = ctx.canvas.height;
  ctx.clearRect(0, 0, W, H);
  const outline = earPath(W, H);
  const fill = new Path2D(outline); fill.lineTo(-0.05 * W, 0.8 * H); fill.lineTo(-0.05 * W, 0.16 * H); fill.closePath();
  ctx.fillStyle = SKIN_SH; ctx.fill(fill);
  ctx.strokeStyle = LINE_OUT; ctx.lineWidth = W * 0.04; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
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

let texFront = null, texBack = null;
function textures() {
  if (!texFront) {
    const f = makeCanvasTex(256, 336); drawEarFront(f.ctx); texFront = f.tex;
    const b = makeCanvasTex(256, 336); drawEarBack(b.ctx); texBack = b.tex;
  }
  return [texFront, texBack];
}

/** side 'L' (+X) or 'R' (-X). Group origin = ear root; updateEarForCamera() sets the flare. */
export function buildEar(side) {
  const s = side === 'L' ? 1 : -1;
  const g = new THREE.Group();
  g.name = 'ear' + side;
  g.position.set(s * EAR.root[0], EAR.root[1], EAR.root[2]);
  const [tf, tb] = textures();
  const geo = plateGeometry();
  const front = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tf, alphaTest: 0.5, side: THREE.FrontSide }));
  const back = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tb, alphaTest: 0.5, side: THREE.BackSide }));
  front.name = 'ear' + side + 'Front'; back.name = 'ear' + side + 'Back';
  const plate = new THREE.Group();
  plate.add(front, back);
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
}
