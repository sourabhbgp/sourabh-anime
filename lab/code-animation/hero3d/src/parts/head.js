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
import { inked, toon, flat, outline, outlineUniforms, outlineVertexCommon } from '../toon.js';
import { ANCHORS, COLORS, FACE, LINE } from '../spec.js';
import { sdfHead, sdfFace, gradient, rayHit, projectOutermost, HEAD_SHAPE, jawFloorY } from './head/sdf.js';
import { buildEye, updateEyeForCamera } from './head/eyes.js';
import { buildBrow } from './head/brows.js';
import { buildMouth } from './head/mouth.js';
import { buildNose, updateNoseForCamera, noseInkMask } from './head/nose.js';
import { applyFaceShadow } from './head/faceShadow.js';
import { buildEar, updateEarForCamera } from './head/ears.js';
import { makeExpressionAPI } from './head/expressions.js';

const HC = ANCHORS.headCenter;

// ------------------------------------------------------------------ skull mesh
function buildSkullGeometry() {
  const ico = new THREE.IcosahedronGeometry(1, 72);
  ico.deleteAttribute('normal');
  ico.deleteAttribute('uv');
  const geo = mergeVertices(ico, 1e-6);
  const pos = geo.attributes.position;
  const nrm = new Float32Array(pos.count * 3), inkN = new Float32Array(pos.count * 3);
  const lineW = new Float32Array(pos.count), noseM = new Float32Array(pos.count), ramusM = new Float32Array(pos.count), noseRidge = new Float32Array(pos.count);
  const faceUV = new Float32Array(pos.count * 2), faceMask = new Float32Array(pos.count);
  const c0 = [0, -0.025, -0.005];
  const proxyC = [0, -0.01, -0.09];
  const v = new THREE.Vector3();
  for (let i = 0; i < pos.count; i++) {
    v.fromBufferAttribute(pos, i).normalize();
    const p = projectOutermost(sdfHead, c0, [v.x, v.y, v.z]);
    pos.setXYZ(i, p[0], p[1], p[2]);
    const n = gradient(sdfHead, p[0], p[1], p[2]);
    inkN[i * 3] = n[0]; inkN[i * 3 + 1] = n[1]; inkN[i * 3 + 2] = n[2];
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
    // round 4: on the face side of the jaw (above the jaw floor) the normal never tilts far down, so the jaw
    // reads lit right to the outline; the only shadow under the jaw is the cast V on the neck (master).
    {
      // round 7: includes the jaw floor (now tilted, so the side view sees it): one boundary, the ink line itself
      const lw = s(-0.04, -0.07, p[1]) * s(-0.012, 0.008, p[2]);
      if (lw > 0) { ny = ny + (Math.max(ny, -0.15) - ny) * lw; nz = nz + (Math.max(nz, 0.45) - nz) * lw; }
    }
    // Ink: full everywhere; the nose region (aNose) is inked only as the camera turns to the side (uNoseInk),
    // so the front view has a clean nose and the profile/3-4 view gets the anime nose line.
    lineW[i] = 1;
    noseM[i] = noseInkMask(p); // nose region: nose.js
    // the ear covers the head side here: its ink fades as the camera turns (with aRamus); from the front this is
    // the cheek outline next to the ear and stays solid
    const earM = s(0.062, 0.07, Math.abs(p[0])) * s(0.012, 0.0, Math.abs(p[1] + 0.033) - 0.03) * s(0.035, 0.015, Math.abs(p[2] + 0.004));
    // nose ink only on the ridge (its silhouette); elsewhere it drew a faint line along the bridge in profile
    noseRidge[i] = 1 - s(0.002, 0.0045, Math.abs(p[0]));
    // Face-map region (planar front projection) and its mask: front of the face, above the jaw floor.
    faceUV[i * 2] = 0.5 + p[0] / 0.16; faceUV[i * 2 + 1] = (p[1] + 0.13) / 0.21;
    faceMask[i] = s(0.2, 0.45, n[2]) * s(-0.122, -0.105, p[1]) * s(0.09, 0.06, p[1]);
    // Upper-neck stub below the jaw floor: in the head's shadow (normal turned down), no ink of its own
    // (the body's neck carries the silhouette line).
    const below = jawFloorY(p[0], p[2]) - p[1]; // >0 below the jaw floor
    const nk = s(0.0, 0.006, below) * s(-0.6, -0.3, -Math.abs(n[1]));
    if (nk > 0) {
      nx *= 1 - nk; nz *= 1 - nk; ny = ny * (1 - nk) - nk;
      lineW[i] *= 1 - nk;
    }
    // round 5: back of the jaw under the ear: lit, and its ink fades out, so the jaw line and the shadow under it
    // taper toward the ear instead of ending in a square notch (side view)
    const rm = s(0.045, 0.012, p[2]) * s(-0.04, -0.055, p[1]) * s(0.02, 0.036, Math.abs(p[0]));
    if (rm > 0) {
      nx += (Math.sign(p[0]) - nx) * rm; ny += (0 - ny) * rm; nz += (0.3 - nz) * rm;
    }
    ramusM[i] = Math.max(rm, earM); // its ink fades only as the camera turns (here it is the cheek silhouette in the front view)
    const l = Math.hypot(nx, ny, nz);
    nrm[i * 3] = nx / l; nrm[i * 3 + 1] = ny / l; nrm[i * 3 + 2] = nz / l;
  }
  geo.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
  geo.setAttribute('aLine', new THREE.BufferAttribute(lineW, 1));
  geo.setAttribute('aInkN', new THREE.BufferAttribute(inkN, 3));
  geo.setAttribute('aNose', new THREE.BufferAttribute(noseM, 1));
  geo.setAttribute('aRamus', new THREE.BufferAttribute(ramusM, 1));
  geo.setAttribute('aNoseRidge', new THREE.BufferAttribute(noseRidge, 1));
  geo.setAttribute('aFaceUV', new THREE.BufferAttribute(faceUV, 2));
  geo.setAttribute('aFaceMask', new THREE.BufferAttribute(faceMask, 1));
  geo.computeBoundingSphere();
  return geo;
}

// Ink shell like toon.js outline(), but the thickness is scaled per vertex by the 'aLine' attribute
// (lets the face drop ink around the nose while the silhouette keeps the full line).
const noseInk = { value: 0 }; // 0 front view .. 1 profile, set per frame from the camera yaw
const ramusFade = { value: 0 }; // 0 front view .. 1 side: fades the jaw ink under the ear
function variableOutline(geo, thickness) {
  const m = new THREE.MeshBasicMaterial({ color: COLORS.lineSkinOuter, side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, outlineUniforms); // shared ink regime (toon.js, line-art agent)
    sh.uniforms.uThick = { value: thickness };
    sh.uniforms.uNoseInk = noseInk;
    sh.uniforms.uRamusFade = ramusFade;
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform float uThick; uniform float uNoseInk; uniform float uRamusFade;\nattribute float aLine; attribute float aNose; attribute float aRamus; attribute float aNoseRidge; attribute vec3 aInkN;' + outlineVertexCommon)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nfloat wv = aLine * (1.0 - aNose * (1.0 - 0.55 * uNoseInk * aNoseRidge)) * (1.0 - aRamus * uRamusFade);\n// where the ink is off, sink the shell inside the head (a zero-width shell z-fights in creases)\ntransformed += normalize(aInkN) * (uThick * wv * inkScale(position, aInkN) - 0.002 * (1.0 - wv));');
  };
  m.customProgramCacheKey = () => 'headOutlineVar' + thickness;
  const shell = new THREE.Mesh(geo, m);
  shell.name = 'skull:outline';
  shell.renderOrder = -1;
  return shell;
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
  if (!(typeof location !== 'undefined' && location.search.includes('noink'))) skull.add(variableOutline(skullGeo, LINE.head * 0.55)) /* round 4b: jaw 4-5 px in the match frame like the master */; // ?noink: debug
  skull.name = 'skull';
  local.add(skull);

  const earL = buildEar('L'), earR = buildEar('R');
  local.add(earL, earR);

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
    ramusFade.value = THREE.MathUtils.smoothstep(Math.abs(yaw), 35, 70);
    updateEyeForCamera(parts.eyeL, yaw);            // eyes.js
    updateEyeForCamera(parts.eyeR, yaw);
    updateEarForCamera(earL, yaw);                  // ears.js: flare eases back as the view turns
    updateEarForCamera(earR, yaw);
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
