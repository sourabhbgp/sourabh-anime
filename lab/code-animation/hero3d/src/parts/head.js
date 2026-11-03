// OWNER: head (face structure) agent. Assembler: skull, face outline, cheeks, jaw, chin, ears, face shading.
// The features are separate files with their own owners: head/eyes.js, head/brows.js, head/nose.js, head/mouth.js
// (shared helpers in head/decal.js). This file only places their groups and runs the per-camera update.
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
import { sdfHead, sdfFace, gradient, rayHit, projectOutermost, HEAD_SHAPE } from './head/sdf.js';
import { buildEye, updateEyeForCamera } from './head/eyes.js';
import { buildBrow } from './head/brows.js';
import { buildMouth } from './head/mouth.js';
import { buildNose, updateNoseForCamera, noseInkMask } from './head/nose.js';
import { applyFaceShadow } from './head/faceShadow.js';
import { makeExpressionAPI } from './head/expressions.js';

const HC = ANCHORS.headCenter;

// ------------------------------------------------------------------ skull mesh
function buildSkullGeometry() {
  const ico = new THREE.IcosahedronGeometry(1, 72);
  ico.deleteAttribute('normal');
  ico.deleteAttribute('uv');
  const geo = mergeVertices(ico, 1e-6);
  const pos = geo.attributes.position;
  const nrm = new Float32Array(pos.count * 3);
  const lineW = new Float32Array(pos.count), noseM = new Float32Array(pos.count);
  const faceUV = new Float32Array(pos.count * 2), faceMask = new Float32Array(pos.count);
  const c0 = [0, -0.025, -0.005];
  const proxyC = [0, -0.01, -0.09];
  const v = new THREE.Vector3();
  for (let i = 0; i < pos.count; i++) {
    v.fromBufferAttribute(pos, i).normalize();
    const p = projectOutermost(sdfHead, c0, [v.x, v.y, v.z]);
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
    // Ink: full everywhere; the nose region (aNose) is inked only as the camera turns to the side (uNoseInk),
    // so the front view has a clean nose and the profile/3-4 view gets the anime nose line.
    lineW[i] = 1;
    noseM[i] = noseInkMask(p); // nose region: nose.js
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
  geo.setAttribute('aNose', new THREE.BufferAttribute(noseM, 1));
  geo.setAttribute('aFaceUV', new THREE.BufferAttribute(faceUV, 2));
  geo.setAttribute('aFaceMask', new THREE.BufferAttribute(faceMask, 1));
  geo.computeBoundingSphere();
  return geo;
}

// Ink shell like toon.js outline(), but the thickness is scaled per vertex by the 'aLine' attribute
// (lets the face drop ink around the nose while the silhouette keeps the full line).
const noseInk = { value: 0 }; // 0 front view .. 1 profile, set per frame from the camera yaw
function variableOutline(geo, thickness) {
  const m = new THREE.MeshBasicMaterial({ color: COLORS.line, side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uThick = { value: thickness };
    sh.uniforms.uNoseInk = noseInk;
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform float uThick; uniform float uNoseInk;\nattribute float aLine; attribute float aNose;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nfloat wv = aLine * (1.0 - aNose * (1.0 - 0.55 * uNoseInk));\n// where the ink is off, sink the shell inside the head (a zero-width shell z-fights in creases)\ntransformed += normalize(normal) * (uThick * wv - 0.002 * (1.0 - wv));');
  };
  m.customProgramCacheKey = () => 'headOutlineVar' + thickness;
  const shell = new THREE.Mesh(geo, m);
  shell.name = 'skull:outline';
  shell.renderOrder = -1;
  return shell;
}

// ------------------------------------------------------------------ ears
function buildEar(side) {
  const s = side === 'L' ? 1 : -1;
  const g = new THREE.Group();
  g.name = 'ear' + side;
  g.position.set(s * 0.071, -0.033, -0.014); // ear root; master: ears from eye-centre height down to below the nose
  // the ear sticks out sideways and a little back, its inner face open to the front (master front view)
  g.rotation.set(0, s * -0.42, s * -0.08); // Sourabh 2026-11-04: ears stuck out too much (was -0.87)
  const geo = new THREE.SphereGeometry(1, 28, 20);
  const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) {
    let x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const top = y > 0 ? 1 : 0;
    z *= top ? 1.15 : 0.8 + 0.2 * (1 + y); // wider at the top, narrow lobe
    x *= 0.35 + 0.1 * top;
    p.setXYZ(i, x * 0.024 + 0.006, y * 0.033, z * 0.025 - 0.023); // root at the group origin, ear extends along -z
  }
  const geom = mergeVertices(geo.deleteAttribute('uv'), 1e-6);
  geom.computeVertexNormals();
  const ear = inked(geom, COLORS.skin, LINE.head, { threshold: 0.05 });
  ear.name = 'ear' + side + 'Shell';
  if (s < 0) ear.scale.x = -1; // mirror (keeps outline outward because scale flips winding on both)
  g.add(ear);
  // inner ear shadow: small flat shape on the outer face
  // inner ear (master): a C-shaped shadow fold following the rim, open toward the face, plus a small dark bowl
  const shMat = flat(COLORS.skin[1], { side: THREE.DoubleSide });
  const fold = new THREE.Mesh(new THREE.RingGeometry(0.62, 1, 32, 1, -1.9, 3.8), shMat);
  fold.name = 'ear' + side + 'Fold';
  fold.scale.set(0.0155 * s, 0.025, 1); // circle +x points away from the root on both sides
  fold.position.set(s * 0.0175, 0.001, -0.025);
  fold.rotation.y = s * Math.PI / 2;
  const bowl = new THREE.Mesh(new THREE.CircleGeometry(1, 20), shMat);
  bowl.name = 'ear' + side + 'Inner';
  bowl.scale.set(0.006 * s, 0.009, 1);
  bowl.position.set(s * 0.0178, -0.004, -0.019);
  bowl.rotation.y = s * Math.PI / 2;
  g.add(fold, bowl);
  return g;
}

// ------------------------------------------------------------------ chin shadow on the neck
// A thin shadow-coloured band wrapped on a cylinder just outside the body's neck (r ~0.035), under the jaw.
// It belongs to the head, so it follows the head (Phase 2: re-check when the head tilts a lot).
function buildChinShadow() {
  // Body neck cross-section (world y -> half-width X, half-depth Z), from the body agent (round 3). The band sits
  // 1.5 mm outside it, centre z -0.006.
  const NECK = [[1.40, 0.075, 0.062], [1.41, 0.068, 0.060], [1.43, 0.062, 0.057], [1.46, 0.056, 0.054], [1.49, 0.045, 0.045]];
  const neckAt = (wy) => {
    if (wy <= NECK[0][0]) return NECK[0].slice(1);
    for (let k = 1; k < NECK.length; k++) {
      if (wy <= NECK[k][0]) {
        const [y0, x0, z0] = NECK[k - 1], [y1, x1, z1] = NECK[k], t = (wy - y0) / (y1 - y0);
        return [x0 + (x1 - x0) * t, z0 + (z1 - z0) * t];
      }
    }
    return NECK[NECK.length - 1].slice(1);
  };
  const segA = 48, segY = 8, off = 0.0015, cz = -0.006;
  const pos = [], idx = [];
  for (let j = 0; j <= segY; j++) {
    for (let i = 0; i <= segA; i++) {
      const u = i / segA, th = (u - 0.5) * 1.9; // -0.95..0.95 rad: front only, ends before the neck silhouette
      const yTop = -0.095, yBot = -0.142 + 0.04 * Math.pow(Math.abs(th) / 0.95, 1.6); // tapers into the jaw at the sides
      const y = yTop + (yBot - yTop) * (j / segY);
      const [hx, hz] = neckAt(y + HC[1]);
      pos.push(Math.sin(th) * (hx + off), y, cz + Math.cos(th) * (hz + off));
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
  if (!(typeof location !== 'undefined' && location.search.includes('noink'))) skull.add(variableOutline(skullGeo, LINE.head)); // ?noink: debug
  skull.name = 'skull';
  local.add(skull);

  local.add(buildEar('L'), buildEar('R'), buildChinShadow());

  const face = new THREE.Group();
  face.name = 'face';
  const parts = { eyeR: buildEye('R'), eyeL: buildEye('L'), browR: buildBrow('R'), browL: buildBrow('L'), mouth: buildMouth() };
  const nose = buildNose();
  face.add(parts.eyeR, parts.eyeL, parts.browR, parts.browL, nose, parts.mouth);

  // Camera-angle cheats (anime 3D: the drawing changes with the view). Stateless: a pure function of the
  // camera position in head space, so seeking a render stays exact.
  const camLocal = new THREE.Vector3();
  function updateForCamera(cam) {
    camLocal.copy(cam.position);
    skull.worldToLocal(camLocal);
    const yaw = THREE.MathUtils.radToDeg(Math.atan2(camLocal.x, camLocal.z)); // +: camera on the character's left (+X)
    noseInk.value = updateNoseForCamera(nose, yaw); // nose.js
    updateEyeForCamera(parts.eyeL, yaw);            // eyes.js
    updateEyeForCamera(parts.eyeR, yaw);
    head.userData.cameraYaw = yaw;
  }
  head.userData.updateForCamera = updateForCamera;
  const prevBR = skull.onBeforeRender;
  skull.onBeforeRender = (r, sc, cam, ...rest) => { updateForCamera(cam); prevBR.call(skull, r, sc, cam, ...rest); };
  local.add(face);
  // VRM-named expression/viseme hooks: head.userData.expressions.setExpression('aa', 1)
  const ex = makeExpressionAPI(parts);
  head.userData.expressions = ex;
  // test hook: ?expr=happy or ?expr=aa,blinkLeft (weight 1 each)
  const q = typeof location !== 'undefined' ? new URLSearchParams(location.search).get('expr') : null;
  if (q) for (const n of q.split(',')) ex.setExpression(n, 1);
  return head;
}
