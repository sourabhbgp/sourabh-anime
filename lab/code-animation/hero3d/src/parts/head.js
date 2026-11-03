// OWNER: head-face agent. Skull, face, ears, upper-neck blend, and the face features (eyes, lids, brows, nose, mouth).
// Structure (Phase 2 rotates/animates these):
//   head (Group, origin = ANCHORS.neckTop: the head pivot)
//     headLocal (Group, origin = ANCHORS.headCenter; everything below is in head-local coords)
//       skull (toon + ink), earL, earR (Groups at the ear root), face (Group)
//         eyeR / eyeL (Group): eyeball (CanvasTexture: white, iris, pupil, highlights), lid (lash line + blink skin)
//         browR / browL, nose, mouth
// R = character's right = -X = picture LEFT in the front view (gold eye). L = +X (brown eye).
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { inked, toon, flat, outline } from '../toon.js';
import { ANCHORS, COLORS, FACE, LINE } from '../spec.js';
import { sdfHead, sdfFace, gradient, rayHit, projectFromCentre, HEAD_SHAPE } from './head/sdf.js';
import {
  makeCanvasTex, drawEyeBall, drawLid, drawBrow, drawMouth, drawNose,
  EYE_PATCH, BROW_PATCH, MOUTH_PATCH, NOSE_PATCH,
} from './head/face.js';
import { eyeMaterial } from './head/eyeShader.js';
import { applyFaceShadow } from './head/faceShadow.js';
import { makeExpressionAPI } from './head/expressions.js';

const EYE_MODE = (typeof location !== 'undefined' && new URLSearchParams(location.search).get('eyes')) || 'canvas'; // ?eyes=shader: experimental AnimuEyes port

const HC = ANCHORS.headCenter;
const toLocalY = (y) => y - HC[1];

// ------------------------------------------------------------------ skull mesh
function buildSkullGeometry() {
  const ico = new THREE.IcosahedronGeometry(1, 48);
  ico.deleteAttribute('normal');
  ico.deleteAttribute('uv');
  const geo = mergeVertices(ico, 1e-6);
  const pos = geo.attributes.position;
  const nrm = new Float32Array(pos.count * 3);
  const lineW = new Float32Array(pos.count);
  const faceUV = new Float32Array(pos.count * 2), faceMask = new Float32Array(pos.count);
  const c0 = [0, -0.025, -0.005];
  const proxyC = [0, -0.01, -0.09];
  const v = new THREE.Vector3();
  for (let i = 0; i < pos.count; i++) {
    v.fromBufferAttribute(pos, i).normalize();
    const p = projectFromCentre(sdfHead, c0, [v.x, v.y, v.z]);
    pos.setXYZ(i, p[0], p[1], p[2]);
    const n = gradient(sdfHead, p[0], p[1], p[2]);
    // Face: blend the true normal toward a smooth proxy (squashed sphere behind the face) so the cel shadow
    // is one clean shape instead of blotches from the nose, lips and jaw edges.
    let px = p[0] - proxyC[0], py = (p[1] - proxyC[1]) * 0.35, pz = p[2] - proxyC[2];
    const pl = Math.hypot(px, py, pz); px /= pl; py /= pl; pz /= pl;
    const s = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    const w = s(0.05, 0.45, n[2]) * s(-0.75, -0.45, n[1]) * s(-0.16, -0.12, p[1]);
    let nx = n[0] + (px - n[0]) * w, ny = n[1] + (py - n[1]) * w, nz = n[2] + (pz - n[2]) * w;
    // Jaw sides and cheeks below the eyes: flatten the downward tilt so they stay lit; the real underside
    // (normal pointing well down) keeps its shadow, giving a clean shadow shape under the jaw only.
    if (p[1] < 0.0) ny *= 1 - 0.75 * s(-0.8, -0.6, n[1]) * s(0.0, -0.04, p[1]);
    // Ink: no outline around the small nose bump (it drew ticks in the front view)
    const dn = Math.hypot(p[0] / 0.016, (p[1] + 0.047) / 0.022, (p[2] - 0.1) / 0.03);
    lineW[i] = 1 - 0.85 * Math.exp(-dn * dn);
    // Face-map region (planar front projection) and its mask: front of the face, above the jaw floor.
    faceUV[i * 2] = 0.5 + p[0] / 0.16; faceUV[i * 2 + 1] = (p[1] + 0.13) / 0.21;
    faceMask[i] = s(0.2, 0.45, n[2]) * s(-0.122, -0.105, p[1]) * s(0.09, 0.06, p[1]);
    // Upper-neck stub below the jaw floor: in the head's shadow (normal turned down), no ink of its own
    // (the body's neck carries the silhouette line).
    const U = HEAD_SHAPE.under;
    const below = (U.chin[1] + (U.chin[0] - p[2]) * U.slope) - p[1]; // >0 below the jaw floor line
    const nk = s(0.0, 0.006, below) * s(-0.6, -0.3, -Math.abs(n[1]));
    if (nk > 0) {
      nx *= 1 - nk; nz *= 1 - nk; ny = ny * (1 - nk) - nk;
      lineW[i] *= 1 - nk;
    }
    const l = Math.hypot(nx, ny, nz);
    nrm[i * 3] = nx / l; nrm[i * 3 + 1] = ny / l; nrm[i * 3 + 2] = nz / l;
  }
  geo.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
  geo.setAttribute('aLine', new THREE.BufferAttribute(lineW, 1));
  geo.setAttribute('aFaceUV', new THREE.BufferAttribute(faceUV, 2));
  geo.setAttribute('aFaceMask', new THREE.BufferAttribute(faceMask, 1));
  geo.computeBoundingSphere();
  return geo;
}

// Ink shell like toon.js outline(), but the thickness is scaled per vertex by the 'aLine' attribute
// (lets the face drop ink around the nose while the silhouette keeps the full line).
function variableOutline(geo, thickness) {
  const m = new THREE.MeshBasicMaterial({ color: COLORS.line, side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uThick = { value: thickness };
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform float uThick;\nattribute float aLine;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed += normalize(normal) * uThick * aLine;');
  };
  m.customProgramCacheKey = () => 'headOutlineVar' + thickness;
  const shell = new THREE.Mesh(geo, m);
  shell.name = 'skull:outline';
  shell.renderOrder = -1;
  return shell;
}

// ------------------------------------------------------------------ decal patches
// A grid in the face's XY plane, projected along -Z onto the head surface and lifted a hair along the normal.
function conformPatch(cx, cy, w, h, segX = 24, segY = 20, lift = 0.0007) {
  const geo = new THREE.PlaneGeometry(w, h, segX, segY);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = cx + pos.getX(i), y = cy + pos.getY(i);
    const hit = rayHit(sdfHead, [x, y, 0.25], [0, 0, -1], 0.5, 0.0015);
    if (!hit) { pos.setXYZ(i, x, y, 0); continue; }
    const n = gradient(sdfHead, ...hit);
    pos.setXYZ(i, hit[0] + n[0] * lift, hit[1] + n[1] * lift, hit[2] + n[2] * lift);
  }
  geo.computeVertexNormals();
  return geo;
}

function decalMaterial(tex, order) {
  const m = new THREE.MeshBasicMaterial({
    map: tex, transparent: true, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: -2 - order, polygonOffsetUnits: -2 - order,
  });
  return m;
}

function decal(name, geo, tex, order) {
  const m = new THREE.Mesh(geo, decalMaterial(tex, order));
  m.name = name;
  m.renderOrder = 10 + order;
  return m;
}

// ------------------------------------------------------------------ eyes
function buildEye(side) {
  const R = side === 'R';
  const mirror = !R; // eyes are drawn with the outer corner on the canvas left (= picture-left eye)
  const x = (R ? -1 : 1) * FACE.eyeX;
  const y = toLocalY(FACE.eyeY);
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

  g.add(ballMesh, lidMesh);
  // Phase 2 API
  g.userData.set = (o = {}) => {
    Object.assign(state, o);
    drawEyeBall(ball.ctx, state); ball.tex.needsUpdate = true;
    drawLid(lid.ctx, state); lid.tex.needsUpdate = true;
  };
  g.userData.lid = lidMesh;
  return g;
}

function buildBrow(side) {
  const R = side === 'R';
  const x = (R ? -1 : 1) * (FACE.eyeX + 0.001);
  const y = toLocalY(FACE.browY) - 0.002;
  const t = makeCanvasTex(256, 128);
  const st = { mirror: !R, bend: 0 };
  drawBrow(t.ctx, st);
  const geo = conformPatch(x, y, BROW_PATCH.w, BROW_PATCH.h, 20, 10, 0.0008);
  const m = decal('brow' + side, geo, t.tex, 2);
  m.userData.set = (o = {}) => { Object.assign(st, o); drawBrow(t.ctx, st); t.tex.needsUpdate = true; };
  return m;
}

function buildMouth() {
  const t = makeCanvasTex(256, 128);
  const st = { smile: 0.55, open: 0, width: 1 };
  drawMouth(t.ctx, st);
  const geo = conformPatch(0.002, toLocalY(FACE.mouthY), MOUTH_PATCH.w, MOUTH_PATCH.h, 20, 10, 0.0007);
  const m = decal('mouth', geo, t.tex, 0);
  m.userData.set = (o = {}) => { Object.assign(st, o); drawMouth(t.ctx, st); t.tex.needsUpdate = true; };
  return m;
}

function buildNose() {
  const t = makeCanvasTex(128, 160);
  drawNose(t.ctx);
  const geo = conformPatch(0, toLocalY(FACE.noseY) + 0.004, NOSE_PATCH.w, NOSE_PATCH.h, 12, 14, 0.0007);
  return decal('nose', geo, t.tex, 0);
}

// ------------------------------------------------------------------ ears
function buildEar(side) {
  const s = side === 'L' ? 1 : -1;
  const g = new THREE.Group();
  g.name = 'ear' + side;
  g.position.set(s * 0.074, -0.024, -0.014);
  g.rotation.set(0, s * 0.55, s * -0.12);
  const geo = new THREE.SphereGeometry(1, 28, 20);
  const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) {
    let x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const top = y > 0 ? 1 : 0;
    z *= top ? 1.15 : 0.8 + 0.2 * (1 + y); // wider at the top, narrow lobe
    x *= 0.35 + 0.1 * top;
    p.setXYZ(i, x * 0.022 + 0.008, y * 0.027, z * 0.016);
  }
  const geom = mergeVertices(geo.deleteAttribute('uv'), 1e-6);
  geom.computeVertexNormals();
  const ear = inked(geom, COLORS.skin, LINE.head, { threshold: 0.05 });
  ear.name = 'ear' + side + 'Shell';
  if (s < 0) ear.scale.x = -1; // mirror (keeps outline outward because scale flips winding on both)
  g.add(ear);
  // inner ear shadow: small flat shape on the outer face
  const inner = new THREE.Mesh(new THREE.CircleGeometry(1, 24), flat(COLORS.skin[1]));
  inner.name = 'ear' + side + 'Inner';
  inner.scale.set(0.009, 0.017, 1);
  inner.position.set(s * 0.0165, 0.001, 0.002);
  inner.rotation.y = s * Math.PI / 2;
  g.add(inner);
  return g;
}

// ------------------------------------------------------------------ chin shadow on the neck
// A thin shadow-coloured band wrapped on a cylinder just outside the body's neck (r ~0.035), under the jaw.
// It belongs to the head, so it follows the head (Phase 2: re-check when the head tilts a lot).
function buildChinShadow() {
  const segA = 48, segY = 6, r = 0.041, cz = -0.009;
  const pos = [], idx = [];
  for (let j = 0; j <= segY; j++) {
    for (let i = 0; i <= segA; i++) {
      const u = i / segA, th = (u - 0.5) * 1.9; // -0.95..0.95 rad: front only, ends before the neck silhouette
      const yTop = -0.1, yBot = -0.142 + 0.04 * Math.pow(Math.abs(th) / 0.95, 1.6); // tapers into the jaw at the sides
      const y = yTop + (yBot - yTop) * (j / segY);
      pos.push(Math.sin(th) * r, y, cz + Math.cos(th) * r);
    }
  }
  for (let j = 0; j < segY; j++) for (let i = 0; i < segA; i++) {
    const a = j * (segA + 1) + i, b = a + 1, c = a + segA + 1, d = c + 1;
    idx.push(a, c, b, b, c, d);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: COLORS.skin[1], polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }));
  m.name = 'chinShadow';
  return m;
}

// ------------------------------------------------------------------ build
export function buildHead() {
  const head = new THREE.Group();
  head.name = 'head';
  head.position.set(...ANCHORS.neckTop);

  const local = new THREE.Group();
  local.name = 'headLocal';
  local.position.set(HC[0] - ANCHORS.neckTop[0], HC[1] - ANCHORS.neckTop[1], HC[2] - ANCHORS.neckTop[2]);
  head.add(local);

  const skullGeo = buildSkullGeometry();
  const skull = new THREE.Mesh(skullGeo, toon(COLORS.skin, { threshold: 0.12 }));
  applyFaceShadow(skull.material, skull);
  skull.add(variableOutline(skullGeo, LINE.head));
  skull.name = 'skull';
  local.add(skull);

  local.add(buildEar('L'), buildEar('R'), buildChinShadow());

  const face = new THREE.Group();
  face.name = 'face';
  const parts = { eyeR: buildEye('R'), eyeL: buildEye('L'), browR: buildBrow('R'), browL: buildBrow('L'), mouth: buildMouth() };
  face.add(parts.eyeR, parts.eyeL, parts.browR, parts.browL, buildNose(), parts.mouth);
  local.add(face);
  // VRM-named expression/viseme hooks: head.userData.expressions.setExpression('aa', 1)
  const ex = makeExpressionAPI(parts);
  head.userData.expressions = ex;
  // test hook: ?expr=happy or ?expr=aa,blinkLeft (weight 1 each)
  const q = typeof location !== 'undefined' ? new URLSearchParams(location.search).get('expr') : null;
  if (q) for (const n of q.split(',')) ex.setExpression(n, 1);
  return head;
}
