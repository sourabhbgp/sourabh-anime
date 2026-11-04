// LEFT hand (character's left). The right hand is a mirrored copy (mirrorTree in body.js).
// Hand group frame: origin at the wrist, -Y along the forearm toward the fingers, back of the hand +X, palm -X,
// thumb side +Z. Every finger bone is a rigid piece whose two ends are round caps centred on its joints, so a bend
// never opens a gap and the silhouette stays the same at any angle. Poses: hand/poses.js, setHandPose() below.
import * as THREE from 'three';
import { toon, flat, outlineUniforms, outlineVertexCommon, outlineVertexOffset } from '../../toon.js';
import { COLORS } from '../../spec.js';
import { loft, smoothLoft, blob, bumpGeo, taperStroke, Curve1D } from './geo.js';
import { HAND_POSES, HAND_POSE_NAMES, FINGER_NAMES, poseQuats } from './hand/poses.js';

export { HAND_POSES, HAND_POSE_NAMES };

const LW = 0.0017; // hand ink: between detail and body
const SKIN = { sideShade: 0, threshold: -0.12 }; // plain two-tone cel: the side shade and a high threshold smudge small pieces
const CREASE = flat(COLORS.lineSkin, { side: THREE.DoubleSide });
const THICK = 0.86; // finger thickness (palm to back) against its width

// Finger table: knuckle position, bone lengths, half width at the base and at each following joint.
const FINGERS = {
  index: { at: [0.003, -0.079, 0.0222], len: [0.04, 0.025, 0.018], r: [0.0077, 0.0068, 0.0059, 0.0047] },
  middle: { at: [0.003, -0.083, 0.0072], len: [0.044, 0.028, 0.019], r: [0.0079, 0.007, 0.006, 0.0048] },
  ring: { at: [0.003, -0.08, -0.0078], len: [0.041, 0.026, 0.018], r: [0.0075, 0.0066, 0.0057, 0.0046] },
  pinky: { at: [0.003, -0.073, -0.0212], len: [0.032, 0.02, 0.015], r: [0.0065, 0.0057, 0.0049, 0.004] },
};

// Hand ink: the shared shell with almost no underside boost. Full boost thickens each round cap by a different amount,
// which shows as notches at every finger joint and a heavy black line under a hanging hand.
// Near the wrist the line starts at the forearm's weight and fades to hand weight (WRIST_INK; y0 = the mesh's offset from the hand).
const WRIST_INK = 2.0, FADE_FROM = 0.008, FADE_TO = -0.03;
function handInk(fadeY = null) {
  const m = new THREE.MeshBasicMaterial({ color: COLORS.lineSkinOuter, side: THREE.BackSide });
  const thick = fadeY === null ? 'uThick'
    : `uThick * mix(1.0, ${WRIST_INK.toFixed(2)}, smoothstep(${FADE_TO.toFixed(4)}, ${FADE_FROM.toFixed(4)}, position.y + ${fadeY.toFixed(4)}))`;
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, outlineUniforms, { uThick: { value: LW }, uInkUnder: { value: 0.12 } });
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform float uThick;' + outlineVertexCommon)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n' + outlineVertexOffset(thick));
  };
  m.customProgramCacheKey = () => 'handInk' + fadeY;
  return m;
}
const INK = handInk(), INK_WRIST = handInk(0), INK_THUMB = handInk(-0.012);

function inkedSkin(geo, name, ink = INK) {
  const m = new THREE.Mesh(geo, toon(COLORS.skin, SKIN));
  m.name = name;
  const shell = new THREE.Mesh(geo, ink);
  shell.name = name + ':outline';
  shell.renderOrder = -1;
  m.add(shell);
  return m;
}

// One bone: tapered capsule along -Y. Both caps are half ellipsoids centred on the joints (y = 0 and y = -len),
// circular in the bend plane (XY), so the next bone's cap turns inside this one without showing a step.
function phalanx(len, r0, r1, { tip = false, pad = 1.05, arch = 0 } = {}) {
  const t0 = r0 * THICK, t1 = r1 * THICK, N = 6, rings = [];
  rings.push({ y: t0, pole: true });
  for (let i = 1; i < N; i++) {
    const a = (i / N) * Math.PI / 2, s = Math.sin(a);
    rings.push({ y: t0 * Math.cos(a), rx: t0 * s, rx2: t0 * s * pad, rz: r0 * s });
  }
  for (let i = 0; i <= 6; i++) {
    const u = i / 6, r = r0 + (r1 - r0) * u, t = r * THICK;
    rings.push({ y: -len * u, rx: t * (1 + arch * Math.sin(Math.PI * u)), rx2: t * pad, rz: r }); // arch: bowed back of the bone
  }
  const depth = tip ? r1 * 1.45 : t1;
  for (let i = 1; i < N; i++) {
    const a = (i / N) * Math.PI / 2, c = Math.cos(a);
    rings.push({ y: -len - depth * Math.sin(a), rx: t1 * c, rx2: t1 * c * pad, rz: r1 * c });
  }
  rings.push({ y: -len - depth, pole: true });
  return loft(rings, { seg: 20 });
}

// Short curved line across a bone, on the back (side +1) or the palm side (side -1).
function crease(parent, name, y, r, side, span = 0.7, rad = 0.00052) {
  const t = r * THICK * (side < 0 ? 1.05 : 1) + 0.00025;
  const pts = [];
  for (let i = 0; i <= 6; i++) {
    const a = -span + (2 * span * i) / 6;
    pts.push([side * t * Math.cos(a), y, r * Math.sin(a) * 1.01]);
  }
  const m = new THREE.Mesh(taperStroke(pts, rad, { tubular: 14, radial: 4 }), CREASE);
  m.name = name;
  parent.add(m);
}

function seg(name, parent, geo, at, ink) {
  const g = new THREE.Group();
  g.name = name;
  g.position.set(...at);
  parent.add(g);
  g.add(inkedSkin(geo, name + ':mesh', ink));
  return g;
}

function palmGeo() {
  const g = smoothLoft([
    { y: 0.014, pole: true },
    { y: 0.006, rx: 0.0145, rz: 0.0205, rz2: 0.0195 },
    { y: -0.008, rx: 0.0132, rx2: 0.0138, rz: 0.0212, rz2: 0.0202 },
    { y: -0.03, rx: 0.0118, rx2: 0.0136, rz: 0.0252, rz2: 0.0248 },
    { y: -0.056, rx: 0.0102, rx2: 0.0122, rz: 0.0296, rz2: 0.0284, n: 2.3 },
    { y: -0.074, rx: 0.0078, rx2: 0.0106, rz: 0.0306, rz2: 0.0288, n: 2.6 },
    { y: -0.086, rx: 0.0062, rx2: 0.0086, rz: 0.0292, rz2: 0.0274, n: 2.6 },
    { y: -0.091, pole: true },
  ], { seg: 36, step: 0.004 });
  // Knuckle line: an arc, highest at the middle finger, falling toward the pinky.
  const arc = new Curve1D([-0.031, -0.0215, -0.0078, 0.0073, 0.0225, 0.032], [0.0125, 0.0095, 0.0028, 0, 0.0035, 0.0075]);
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const y = p.getY(i), t = Math.min(1, Math.max(0, (-0.045 - y) / 0.04));
    p.setY(i, y + arc.at(p.getZ(i)) * t * t * (3 - 2 * t));
  }
  g.computeVertexNormals();
  return bumpGeo(g, [
    { a: [-0.012, -0.04, -0.021], b: [-0.012, -0.066, -0.021], w: 0.0095, amp: 0.0018 }, // heel of the palm, pinky side
    { a: [-0.0115, -0.044, 0.002], w: 0.011, amp: -0.0016 }, // hollow of the palm
    { a: [-0.0105, -0.071, 0.024], b: [-0.0105, -0.066, -0.02], w: 0.0052, amp: 0.0008 }, // pads under the fingers
  ]);
}

function thumbBaseGeo() {
  return smoothLoft([
    { y: 0.014, pole: true },
    { y: 0.004, rx: 0.0098, rx2: 0.0122, rz: 0.0118 },
    { y: -0.016, rx: 0.0096, rx2: 0.0128, rz: 0.0114 },
    { y: -0.03, rx: 0.0082, rx2: 0.0098, rz: 0.0096 },
    { y: -0.037, rx: 0.0074, rx2: 0.0076, rz: 0.0084 },
    { y: -0.0445, pole: true },
  ], { seg: 22, step: 0.004 });
}

// Palm surface height at (y, z): weighted nearest vertices on the wanted side.
function surfaceX(geo, y, z, side) {
  const p = geo.attributes.position;
  let best = [];
  for (let i = 0; i < p.count; i++) {
    if (p.getX(i) * side <= 0) continue;
    best.push([(p.getY(i) - y) ** 2 + (p.getZ(i) - z) ** 2, p.getX(i)]);
  }
  best = best.sort((a, b) => a[0] - b[0]).slice(0, 4);
  const w = best.map(([d]) => 1 / (d + 1e-9));
  return best.reduce((s, b, i) => s + b[1] * w[i], 0) / w.reduce((a, b) => a + b, 0);
}

function palmLine(hand, geo, name, yz, side, rad) {
  const pts = yz.map(([y, z]) => [surfaceX(geo, y, z, side) + side * 0.0003, y, z]);
  const m = new THREE.Mesh(taperStroke(pts, rad, { tubular: 24, radial: 4 }), CREASE);
  m.name = name;
  hand.add(m);
}

export function buildHandL() {
  const hand = new THREE.Group();
  hand.name = 'handL';

  hand.add(inkedSkin(blob(0.0165, 0.02, 0.0212), 'wristCapL', INK_WRIST));

  const pg = palmGeo();
  hand.add(inkedSkin(pg, 'palmL', INK_WRIST));

  // Palm lines: the thumb crease and one line across. Back of the hand: small marks over the knuckles.
  palmLine(hand, pg, 'palmCreaseThumbL', [[-0.016, 0.006], [-0.03, -0.002], [-0.045, 0.002], [-0.058, 0.012], [-0.064, 0.024]], -1, 0.0006);
  palmLine(hand, pg, 'palmCreaseAcrossL', [[-0.05, -0.026], [-0.056, -0.014], [-0.06, -0.002], [-0.061, 0.008]], -1, 0.00052);
  for (const n of FINGER_NAMES) {
    const f = FINGERS[n];
    palmLine(hand, pg, `knuckleTick${n}L`, [[f.at[1] + 0.0098, f.at[2] - 0.0026], [f.at[1] + 0.0108, f.at[2]], [f.at[1] + 0.0098, f.at[2] + 0.0026]], 1, 0.00045);
  }

  for (const n of FINGER_NAMES) {
    const f = FINGERS[n];
    const a = seg(`${n}1L`, hand, phalanx(f.len[0], f.r[0], f.r[1], { arch: 0.34 }), f.at);
    const b = seg(`${n}2L`, a, phalanx(f.len[1], f.r[1], f.r[2], { arch: 0.16 }), [0, -f.len[0], 0]);
    const c = seg(`${n}3L`, b, phalanx(f.len[2], f.r[2], f.r[3], { tip: true, pad: 1.1 }), [0, -f.len[1], 0]);
    // Plain skin (no ink) that fills the hole inside a closed finger: rigid slim bones leave one. Shown by blendHandPoses.
    const k = f.len[0] / 0.044;
    const fill = new THREE.Mesh(blob(0.0115 * k, 0.0145 * k, f.r[0] * 0.9), toon(COLORS.skin, SKIN));
    fill.name = `${n}FillL`;
    fill.position.set(-0.0155 * k, -f.len[0] * 0.55, 0);
    fill.userData.x = fill.position.x; // left hand value: the live position is moved by every pose
    fill.visible = false;
    a.add(fill);
    crease(a, `${n}Crease1L`, -f.len[0] + 0.0012, f.r[1], -1);
    crease(b, `${n}Crease2L`, -f.len[1] + 0.0012, f.r[2], -1);
    crease(b, `${n}Back1L`, 0.0006, f.r[1], 1, 0.55);
    crease(c, `${n}Back2L`, 0.0004, f.r[2], 1, 0.5);
  }

  // Inked pad in the pocket of a closed hand: hides the finger ends seen through the gap beside a folded thumb.
  // Only with the thumb folded in, and narrow enough to stay behind the middle finger when the index points.
  const pocket = inkedSkin(blob(0.0125, 0.019, 0.0165), 'pocketFillL');
  pocket.position.set(-0.021, -0.066, -0.002);
  pocket.visible = false;
  hand.add(pocket);

  // Thumb: a fleshy base bone that starts deep in the palm, then two bones. Flex is about local X.
  const t1 = seg('thumb1L', hand, thumbBaseGeo(), [-0.0045, -0.012, 0.0135], INK_THUMB);
  // Web: soft skin toward the index that rounds the V between thumb and palm. Stays inside the palm when the thumb is in.
  const web = inkedSkin(blob(0.005, 0.016, 0.0115), 'thumbWebL');
  web.position.set(0.0095, -0.02, -0.0105);
  t1.add(web);
  const t2 = seg('thumb2L', t1, phalanx(0.025, 0.0084, 0.0072), [0, -0.037, 0]);
  seg('thumb3L', t2, phalanx(0.019, 0.0072, 0.0054, { tip: true, pad: 1.08 }), [0, -0.025, 0]);

  const q = new URLSearchParams(typeof location === 'undefined' ? '' : location.search);
  setHandPose(hand, HAND_POSES[q.get('hands')] ? q.get('hands') : 'relaxed');
  // Debug: ?handview=palm|back|pinky|thumb turns both forearms so that side faces a front camera (runs once the tree exists).
  if (q.has('handview')) queueMicrotask(() => turnForearms(hand, q.get('handview')));
  if (q.has('handlab')) window.__handLab = (pose, view, amount) => handLab(hand, pose, view, amount);
  return hand;
}

const rootOf = (o) => { while (o.parent) o = o.parent; return o; };
const TURN = { palm: Math.PI / 2, back: -Math.PI / 2, pinky: Math.PI, thumb: 0 };
const rest = new WeakMap();
function turnForearms(handL, view) {
  const root = rootOf(handL);
  for (const [name, sign] of [['forearmL', 1], ['forearmR', -1]]) {
    const f = root.getObjectByName(name);
    if (!rest.has(f)) rest.set(f, f.quaternion.clone());
    f.quaternion.copy(rest.get(f)).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), sign * TURN[view]));
  }
}

// Debug (?handlab=1, used by hand/sheet.mjs): one page load, many shots. Only the forearms and hands stay visible.
function handLab(handL, pose, view, amount = 1) {
  const root = rootOf(handL);
  const keep = (o) => { for (; o; o = o.parent) if (/^forearm[LR]$/.test(o.name)) return true; return false; };
  root.traverse((o) => { if (o.isMesh && !keep(o)) o.visible = false; });
  turnForearms(handL, view);
  setHandPose(handL, pose, amount);
  setHandPose(root.getObjectByName('handR'), pose, amount);
}

// ---------- poses ----------

const SEGMENTS = [...FINGER_NAMES.flatMap((f) => [f + '1', f + '2', f + '3']), 'thumb1', 'thumb2', 'thumb3'];
const segCache = new WeakMap();
function segments(hand) {
  if (!segCache.has(hand)) {
    const side = /R$/.test(hand.name) ? 'R' : 'L';
    segCache.set(hand, {
      side,
      map: Object.fromEntries(SEGMENTS.map((s) => [s, hand.getObjectByName(s + side)])),
      // [driving bone, fill, joint angle where it starts, where it is full, slide out of the bone?]
      fills: [...FINGER_NAMES.map((f) => [hand.getObjectByName(f + '2' + side), hand.getObjectByName(f + 'Fill' + side), 1.0, 1.76, true]),
        [hand.getObjectByName('ring2' + side), hand.getObjectByName('pocketFill' + side), 1.7, 1.88, false]]
        .map(([bone, fill, lo, hi, slide]) => ({ bone, fill, lo, hi, x: slide ? fill.userData.x * (side === 'R' ? -1 : 1) : null })),
      pocket: hand.getObjectByName('pocketFill' + side),
    });
  }
  return segCache.get(hand);
}

/** Pose one hand. amount 0..1 blends `from` (default the relaxed rest) into `name`. Rotates the finger bones only:
 *  the wrist (the hand Group itself) stays free for the arm animation. Works on handL and handR. */
export function setHandPose(hand, name, amount = 1, from = 'relaxed') {
  blendHandPoses(hand, from === name ? { [name]: 1 } : { [from]: 1 - amount, [name]: amount });
}

/** Weighted mix of poses, e.g. { fist: 0.3, point: 0.7 }. Weights under 1 in total are topped up with relaxed. */
export function blendHandPoses(hand, weights) {
  const { side, map, fills, pocket } = segments(hand);
  const entries = Object.entries(weights).filter(([, w]) => w > 0);
  const total = entries.reduce((s, [, w]) => s + w, 0);
  if (total < 1) entries.push(['relaxed', 1 - total]);
  // A thumb that lies over the fingers moves last, or it passes through them while they close. Its lost weight goes to relaxed.
  let lost = 0;
  const thumbEntries = entries.map(([n, w]) => {
    const late = HAND_POSES[n].thumbLast ? w ** 3 : w;
    lost += w - late;
    return [n, late];
  });
  if (lost > 0) thumbEntries.push(['relaxed', lost]);
  const q = new THREE.Quaternion(), acc = new THREE.Quaternion();
  for (const s of SEGMENTS) {
    const list = (s.startsWith('thumb') ? thumbEntries : entries).filter(([, w]) => w > 0);
    acc.copy(poseQuats(list[0][0])[s]);
    let w = list[0][1];
    for (let i = 1; i < list.length; i++) {
      w += list[i][1];
      acc.slerp(q.copy(poseQuats(list[i][0])[s]), list[i][1] / w); // running weighted mean
    }
    if (side === 'R') { acc.y = -acc.y; acc.z = -acc.z; } // same mirror as mirrorTree in body.js
    map[s].quaternion.copy(acc);
  }
  for (const { bone, fill, lo, hi, x } of fills) { // grow as the middle joint closes; finger fills start inside their bone
    const k = Math.min(1, ((2 * Math.acos(Math.min(1, Math.abs(bone.quaternion.w)))) - lo) / (hi - lo));
    fill.visible = k > 0;
    fill.scale.setScalar(Math.max(0.01, k));
    if (x !== null) fill.position.x = x * Math.max(0, k);
  }
  if (map.thumb2.quaternion.x < 0.2) pocket.visible = false; // quaternion x is the thumb flex, same sign on both hands
}
