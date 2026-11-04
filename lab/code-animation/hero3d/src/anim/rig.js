// Connects the separate parts into one chain and applies a pose. Only used by the anim view; other views stay as built.
//   spine > chest > neckRoot (at neckBase) > head (at neckTop) > headLocal > hair
// The neck is skinned here on the CPU: its base stays with the collar, its top turns with the head, so a turn neither
// tears the neck from the jaw nor pushes its flare through the collar.
import * as THREE from 'three';
import { ANCHORS } from '../spec.js';
import { MOUTH_CELLS } from '../parts/head/mouth.js';
import { setHeadMatrix, setLightDir } from '../toon.js';
import { buildArmRig } from './armRig.js';
import { buildLegRig } from '../walk/legRig.js';

const D = THREE.MathUtils.degToRad;
const NECK_W = [1.402, 1.46]; // world height: below the first the neck is the collar's, above the second the head's
const NECK_BEND = 0.4;        // share of pitch and roll taken at the neck base (the rest at the skull), so the head arcs

const sm = THREE.MathUtils.smoothstep;

// nose.js only has a 3/4 drawing for one side (the static views never turned the other way). When the head turns to
// picture right the front wedge smears on the near side of the nose, so: a mirrored copy of the 3/4 strip takes over.
function mirrorNoseStrip(head) {
  const nose = head.getObjectByName('nose');
  const src = nose.getObjectByName('nose:q34');
  const geo = src.geometry.clone();
  geo.applyMatrix4(new THREE.Matrix4().makeScale(-1, 1, 1));
  const idx = geo.index.array;
  for (let i = 0; i < idx.length; i += 3) { const a = idx[i]; idx[i] = idx[i + 1]; idx[i + 1] = a; }
  const mat = src.material.clone();
  mat.uniforms.map.value = src.material.uniforms.map.value;
  const strip = new THREE.Mesh(geo, mat);
  strip.name = 'nose:q34mirror';
  strip.renderOrder = src.renderOrder;
  nose.parent.add(strip); // beside the nose group: nose.js walks its own children by name
  const by = (n) => nose.getObjectByName(n);
  const front = by('nose:front'), cover = by('nose:cover'), q34 = by('nose:q34');
  // The clip holds at 23 to 28 degrees, inside nose.js's slow crossfade, where three half drawings read as a smudged
  // nose. So the hand-over is finished early (by 19 degrees), both ways.
  function update(yaw) { // yaw in head.js sign: + = head turned to picture left, - = picture right
    const a = Math.abs(yaw), k = sm(a, 11, 19);
    front.userData.setFade(1 - k);
    cover.userData.setFade(1 - k);
    if (yaw > 0) q34.userData.setFade(k);
    mat.uniforms.uFade.value = yaw < 0 ? k : 0;
    strip.visible = mat.uniforms.uFade.value > 0.001;
  }
  // head.js refreshes the nose fades in the skull's onBeforeRender; run after it (the decals draw later)
  const skull = head.getObjectByName('skull');
  const prev = skull.onBeforeRender;
  skull.onBeforeRender = (...args) => { prev.apply(skull, args); update(head.userData.cameraYaw); };
  return update; // also call before render: visibility is read when the render list is built, before that hook runs
}

// The key light sits 37 degrees to picture right. Turned toward it, the near cheek falls into a hard stripe that the
// front view never shows, so the light eases round toward the camera as the head turns that way (a usual anime 3D cheat).
function keyLightFor(yaw, pitch, skull) {
  // the head side beside the ear stays lit on that turn, and so does the jaw floor when the head tips back (it was never
  // meant to be seen: at the old threshold it breaks into blotches under the jaw line)
  skull.material.userData.uniforms.uThresh.value = 0.12 - 0.4 * Math.max(sm(yaw, 3, 20), sm(-pitch, 2, 9));
  const az = THREE.MathUtils.degToRad(36.87 - 0.85 * Math.max(0, yaw) * sm(yaw, 0, 10));
  setLightDir(0.75 * Math.sin(az), 0.75, 0.75 * Math.cos(az));
}

function skinNeck(chest, neckRoot, head) {
  const neck = chest.getObjectByName('neck');
  chest.updateMatrixWorld(true);
  const toChest = new THREE.Matrix4();
  const items = [];
  const chestInv = chest.matrixWorld.clone().invert();
  for (const m of [...neck.children]) {
    if (!m.isMesh) continue;
    m.updateMatrixWorld(true);
    toChest.multiplyMatrices(chestInv, m.matrixWorld);
    const g = m.geometry;
    g.applyMatrix4(toChest); // bake into chest space; the ink shell shares this geometry
    chest.add(m);
    m.position.set(0, 0, 0); m.quaternion.identity(); m.scale.set(1, 1, 1);
    const p = g.attributes.position;
    p.setUsage(THREE.DynamicDrawUsage);
    if (g.attributes.normal) g.attributes.normal.setUsage(THREE.DynamicDrawUsage);
    m.traverse((o) => { o.frustumCulled = false; });
    items.push({ g, rest: p.array.slice(), restN: g.attributes.normal ? g.attributes.normal.array.slice() : null });
  }
  const chestY = new THREE.Vector3().setFromMatrixPosition(chest.matrixWorld).y;
  const w0 = NECK_W[0] - chestY, w1 = NECK_W[1] - chestY;
  const B = neckRoot.position.clone();
  const P0 = B.clone().add(head.position);
  const P1 = new THREE.Vector3(), qTop = new THREE.Quaternion(), q = new THREE.Quaternion(), axis = new THREE.Vector3();
  const v = new THREE.Vector3(), c = new THREE.Vector3(), d = new THREE.Vector3();
  return function update() {
    qTop.copy(neckRoot.quaternion).multiply(head.quaternion);
    P1.copy(head.position).applyQuaternion(neckRoot.quaternion).add(neckRoot.position);
    d.subVectors(P1, P0);
    if (qTop.w < 0) qTop.set(-qTop.x, -qTop.y, -qTop.z, -qTop.w);
    const ang = 2 * Math.acos(Math.min(1, qTop.w));
    const s = Math.sqrt(Math.max(1e-12, 1 - qTop.w * qTop.w));
    axis.set(qTop.x / s, qTop.y / s, qTop.z / s);
    const span = P0.y - B.y;
    for (const it of items) {
      const p = it.g.attributes.position, a = p.array, r = it.rest, n = it.restN, na = n ? it.g.attributes.normal.array : null;
      for (let i = 0; i < r.length; i += 3) {
        const y = r[i + 1];
        const u = Math.min(1, Math.max(0, (y - w0) / (w1 - w0)));
        const w = u * u * (3 - 2 * u);
        if (w === 0) {
          a[i] = r[i]; a[i + 1] = y; a[i + 2] = r[i + 2];
          if (n) { na[i] = n[i]; na[i + 1] = n[i + 1]; na[i + 2] = n[i + 2]; }
          continue;
        }
        const h = Math.min(1, Math.max(0, (y - B.y) / span));
        c.copy(B).lerp(P0, h);
        q.setFromAxisAngle(axis, ang * w);
        v.set(r[i] - c.x, y - c.y, r[i + 2] - c.z).applyQuaternion(q);
        a[i] = c.x + d.x * w + v.x; a[i + 1] = c.y + d.y * w + v.y; a[i + 2] = c.z + d.z * w + v.z;
        if (n) { v.set(n[i], n[i + 1], n[i + 2]).applyQuaternion(q); na[i] = v.x; na[i + 1] = v.y; na[i + 2] = v.z; }
      }
      p.needsUpdate = true;
      if (n) it.g.attributes.normal.needsUpdate = true;
    }
  };
}

export function buildRig(hero, { arms = false, legs = false } = {}) {
  const by = (n) => hero.getObjectByName(n);
  const spine = by('spine'), chest = by('chest'), head = by('head'), hair = by('hair');
  const local = by('headLocal'), skull = by('skull');
  hero.updateMatrixWorld(true);

  // chain: neckRoot under chest, head under neckRoot, hair under the head (hair notes: set position after parenting)
  const neckRoot = new THREE.Group();
  neckRoot.name = 'neckRoot';
  neckRoot.position.copy(chest.worldToLocal(new THREE.Vector3(...ANCHORS.neckBase)));
  chest.add(neckRoot);
  neckRoot.updateMatrixWorld(true);
  neckRoot.attach(head);
  local.add(hair);
  hair.position.set(0, 0, 0);
  head.rotation.order = 'YXZ';
  neckRoot.rotation.order = 'YXZ';
  spine.rotation.order = 'YXZ';
  hero.updateMatrixWorld(true);

  const updateNeck = skinNeck(chest, neckRoot, head);
  const armRig = arms ? buildArmRig(hero) : null;
  const legRig = legs ? buildLegRig(hero) : null;
  const pelvis = by('pelvis');
  const updateNose = mirrorNoseStrip(head);
  const spine0 = spine.position.clone(), root0 = neckRoot.position.clone();
  const parts = { eyeR: by('eyeR'), eyeL: by('eyeL'), browR: by('browR'), browL: by('browL'), mouth: by('mouth') };

  // body only: spine, neck, head. Cheap enough for the hair pre-simulation.
  function applyBody(p) {
    if (p.root) { pelvis.position.copy(p.root.pos); pelvis.quaternion.copy(p.root.quat); } // a walk: hips carry the body, head and hair follow
    const b = p.breath;
    const shrug = p.shrug || 0; // no shoulder-height bone to drive: the torso rises and the head sinks into it
    spine.position.set(spine0.x, spine0.y + 0.0042 * b + 0.0075 * p.ha + 0.013 * shrug, spine0.z); // ha: the laugh's shoulder bounce
    spine.rotation.set(D(p.spinePitch) - D(0.5) * b, D(p.spineYaw), D(p.spineRoll));
    // the chest fills as he breathes; the scale is undone above the collar so the head never changes size
    const sx = 1 + 0.007 * b, sy = 1 + 0.003 * b, sz = 1 + 0.012 * b;
    spine.scale.set(sx, sy, sz);
    neckRoot.scale.set(1 / sx, 1 / sy, 1 / sz);
    // the head keeps most of its height while the shoulders rise: the neck takes up the rest
    neckRoot.position.set(root0.x, root0.y - 0.0016 * b / sy - 0.012 * shrug, root0.z);
    const yawRel = p.yaw - p.spineYaw;
    const pitchRel = p.pitch - p.spinePitch + 0.5 * b, rollRel = p.roll - p.spineRoll;
    neckRoot.rotation.set(D(pitchRel * NECK_BEND), 0, D(rollRel * NECK_BEND));
    head.rotation.set(D(pitchRel * (1 - NECK_BEND)), D(yawRel), D(rollRel * (1 - NECK_BEND)));
  }

  // face: every part is a canvas redraw, so only touch what changed
  const last = {};
  const changed = (k, v) => { if (last[k] === v) return false; last[k] = v; return true; };
  const snap = (x, s) => Math.round(x / s) * s;
  function applyFace(p) {
    const gx = snap(p.gazeX, 0.02), gy = snap(p.gazeY, 0.02);
    if (changed('eye', `${p.open}|${gx}|${gy}|${p.arc}`)) for (const e of [parts.eyeL, parts.eyeR]) e.userData.set({ open: p.open, gazeX: gx, gazeY: gy, arc: p.arc });
    if (changed('mouth', p.cell)) parts.mouth.userData.set(MOUTH_CELLS[p.cell]);
    const lift = snap(p.brow, 0.0002);
    const bend = snap(p.browBend, 0.02);
    if (changed('brow', `${lift}|${bend}`)) for (const b of [parts.browL, parts.browR]) b.userData.set({ lift, bend });
  }

  /** Everything except the hair clumps. */
  function apply(p) {
    applyBody(p);
    if (armRig) armRig.apply(p.arms);
    if (legRig) legRig.apply(p.legs);
    updateNeck();
    applyFace(p);
  }
  /** After the hair is set, before render. */
  function finish(camera, p) {
    hero.updateMatrixWorld(true);
    setHeadMatrix(skull.matrixWorld);
    head.userData.updateForCamera(camera); // here, not at render: the skull's ink shell draws first and reads these values
    updateNose(head.userData.cameraYaw);
    keyLightFor(p.yaw, p.pitch, skull);
  }
  return { hero, head, hair, skull, armRig, applyBody, apply, finish };
}
