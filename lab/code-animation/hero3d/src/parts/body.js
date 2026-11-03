// OWNER: body agent. Neck, slim torso under an oversized navy ringer tee, black knee shorts, bare forearms and
// shins, relaxed curled hands, white canvas shoes. Joint hierarchy of Groups, each with its origin at its joint.
// Hierarchy and notes: notes/body.md.
import * as THREE from 'three';
import { inked, flat } from '../toon.js';
import { ANCHORS as A, COLORS, LINE } from '../spec.js';
import { loft, smoothLoft, blob, mirrorX, strokeGeo, taperStroke, bumpGeo, Curve1D } from './body/geo.js';
import { buildHandL } from './body/hand.js';
import { buildShoeL } from './body/shoe.js';

const V = (a) => new THREE.Vector3(...a);
const DOWN = new THREE.Vector3(0, -1, 0);
const INK = flat(COLORS.line);
const SKIN_INK = flat(COLORS.lineSkin); // interior skin lines: neck, collarbones (shared line-art colour)
const SKIN_NOTCH = 0x9c5a37;
const TEE_SOFT = flat(0x2b3c6b); // lighter navy for soft fold strokes on the tee

// A joint Group placed at a world anchor under parent (parent world matrix must be current).
function joint(name, parent, world) {
  const g = new THREE.Group();
  g.name = name;
  parent.updateMatrixWorld(true);
  g.position.copy(parent.worldToLocal(V(world)));
  parent.add(g);
  g.updateMatrixWorld(true);
  return g;
}
// Rotate a joint so its local -Y points at a world target (minimal twist): the bone axis.
function aim(g, target) {
  g.updateMatrixWorld(true);
  const from = new THREE.Vector3().setFromMatrixPosition(g.matrixWorld);
  const dir = V(target).sub(from).normalize();
  const want = new THREE.Quaternion().setFromUnitVectors(DOWN, dir);
  const parentQ = new THREE.Quaternion();
  g.parent.getWorldQuaternion(parentQ);
  g.quaternion.copy(parentQ.invert().multiply(want));
  g.updateMatrixWorld(true);
  return from.distanceTo(V(target));
}
// Make a joint world-aligned (feet stand flat).
function level(g) {
  const parentQ = new THREE.Quaternion();
  g.parent.getWorldQuaternion(parentQ);
  g.quaternion.copy(parentQ.invert());
  g.updateMatrixWorld(true);
}
function mesh(name, parent, geo, colors, thick = LINE.body) {
  const m = inked(geo, colors, thick);
  m.name = name;
  parent.add(m);
  return m;
}
// Geometry given in WORLD coords, re-expressed in a group's local frame (groups here are only translated).
function local(geo, g) {
  g.updateMatrixWorld(true);
  geo.applyMatrix4(new THREE.Matrix4().copy(g.matrixWorld).invert());
  return geo;
}

// ---------- torso pieces (world-space profiles) ----------

// Gentle vertical drape folds, stronger toward the hem; front and back only (sides stay clean).
const drape = (amt, phase = 0) => (th) => 1 + amt * Math.sin(th * 6 + phase) * Math.abs(Math.sin(th)) ** 1.5;
// Hem: drape + a little side flare (oversized tee swings out at the sides).
const hemFlare = (amt, phase, flare) => (th) => drape(amt, phase)(th) * (1 + flare * Math.cos(th) ** 2);
// Hem slightly uneven (lower at the front-left, higher at the back-right).
const hemDy = (th) => 0.006 * Math.sin(th * 2 + 0.8) + 0.003 * Math.sin(th * 5 + 0.3);

const TEE_Z = -0.012;
// Round crew neckline matched to the master: sides at y ~1.404, front ~5.6 cm lower (U shape seen from the front).
const NECK_Y = 1.404, NECK_DIP = 0.07;
const neckDip = (k) => (th) => -NECK_DIP * k * Math.max(0, Math.sin(th)) ** 1.15;
function teeStations() {
  const z = TEE_Z;
  return [
    { y: 1.366, pole: true, z, dy: neckDip(1) },
    { y: 1.389, rx: 0.098, rz: 0.088, rz2: 0.089, z, dy: neckDip(1) }, // neck opening (tucked under the collar)
    { y: 1.384, rx: 0.127, rz: 0.094, rz2: 0.097, z, dy: neckDip(0.97) },
    { y: 1.378, rx: 0.172, rz: 0.102, rz2: 0.106, z, n: 2.15, dy: neckDip(1.03) },
    { y: 1.36, rx: 0.204, rz: 0.108, rz2: 0.112, z, n: 2.25, dy: neckDip(0.914) },
    { y: 1.338, rx: 0.222, rz: 0.112, rz2: 0.115, z, n: 2.35, dy: neckDip(0.714) },
    { y: 1.32, rx: 0.229, rz: 0.116, rz2: 0.118, z, n: 2.5, dy: neckDip(0.543) },
    { y: 1.3, rx: 0.226, rz: 0.12, rz2: 0.12, z, n: 2.5, dy: neckDip(0.343) }, // front heights stay monotonic (no ledge)
    { y: 1.27, rx: 0.22, rz: 0.122, rz2: 0.12, z, n: 2.5 },
    { y: 1.235, rx: 0.19, rz: 0.125, rz2: 0.12, z, n: 2.45 },
    { y: 1.16, rx: 0.18, rz: 0.122, rz2: 0.116, z, n: 2.4, d: drape(0.01) },
    { y: 1.06, rx: 0.17, rz: 0.118, rz2: 0.114, z, n: 2.4, d: drape(0.016, 0.6) },
    { y: 0.96, rx: 0.178, rz: 0.121, rz2: 0.119, z, n: 2.4, d: hemFlare(0.022, 1.1, 0.02) },
    { y: 0.875, rx: 0.186, rz: 0.126, rz2: 0.124, z, n: 2.4, d: hemFlare(0.026, 1.4, 0.045), dy: hemDy },
    { y: 0.866, rx: 0.184, rz: 0.123, rz2: 0.121, z, n: 2.4, d: hemFlare(0.026, 1.4, 0.045), dy: hemDy },
    { y: 0.862, rx: 0.16, rz: 0.1, rz2: 0.1, z, n: 2.4, dy: hemDy },
    { y: 0.861, pole: true, z },
  ];
}
// Big anime cloth folds as real ridges (they catch the cel shadow) + chest and shoulder-blade planes.
function teeRidges() {
  const R = [];
  for (const s of [1, -1]) {
    const F = (x, y, side = 1) => teeAt(s * x, y, side, 0);
    // front: drape from the drop shoulder toward the chest/belly, armpit pull, hem side folds
    R.push({ a: F(0.18, 1.3), b: F(0.075, 1.07), w: 0.013, amp: 0.0075, taper: true });
    R.push({ a: F(0.185, 1.23), b: F(0.12, 1.13), w: 0.011, amp: 0.006, taper: true });
    R.push({ a: F(0.15, 0.86), b: F(0.135, 1.02), w: 0.014, amp: 0.009, taper: true });
    R.push({ a: F(0.045, 0.86), b: F(0.05, 0.95), w: 0.012, amp: 0.006, taper: true });
    R.push({ a: F(0.075, 1.21), w: 0.05, amp: 0.006 }); // chest plane
    // back: shoulder blades, drape from the shoulder, hem side fold
    R.push({ a: F(0.085, 1.2, -1), w: 0.05, amp: 0.007 });
    R.push({ a: F(0.17, 1.29, -1), b: F(0.06, 1.04, -1), w: 0.013, amp: 0.0065, taper: true });
    R.push({ a: F(0.145, 0.86, -1), b: F(0.13, 1.0, -1), w: 0.014, amp: 0.008, taper: true });
  }
  R.push({ a: teeAt(0.0, 0.86, 1, 0), b: teeAt(0.005, 0.92, 1, 0), w: 0.012, amp: -0.004, taper: true }); // centre dip
  return R;
}
const teeGeo = () => bumpGeo(smoothLoft(teeStations(), { seg: 96, step: 0.005 }), teeRidges());

// Point on the tee surface (front side=+1, back=-1) at world x, y, pushed out by `off`.
const teeCurves = (() => {
  const st = teeStations().filter((r) => !r.pole && r.y > 0.87);
  const ys = st.map((r) => r.y);
  const c = (k, f) => new Curve1D(ys, st.map(f));
  return { rx: c('rx', (r) => r.rx), rz: c('rz', (r) => r.rz), rz2: c('rz2', (r) => r.rz2 ?? r.rz), n: c('n', (r) => r.n ?? 2) };
})();
function teeAt(x, y, side = 1, off = 0.003) {
  const rx = teeCurves.rx.at(y), n = teeCurves.n.at(y);
  const rz = side > 0 ? teeCurves.rz.at(y) : teeCurves.rz2.at(y);
  const t = Math.min(0.999, Math.abs(x) / rx);
  return [x, y, TEE_Z + side * (rz * (1 - t ** n) ** (1 / n) + off)];
}

// Ink fold lines on the tee: armpit pulls and a few hem folds (drawn, anime style).
// Soft lighter-navy fold strokes near the collar and shoulders (master), snapped onto the real tee surface.
function teeSoftFolds(teeWorld) {
  const probe = new THREE.Mesh(teeWorld, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }));
  const rc = new THREE.Raycaster();
  const onTee = (x, y, side) => {
    rc.set(new THREE.Vector3(x, y, side * 1), new THREE.Vector3(0, 0, -side));
    const hit = rc.intersectObject(probe)[0];
    if (!hit) return null;
    return hit.point.addScaledVector(new THREE.Vector3(0, 0, side), 0.0016).toArray();
  };
  const L = [];
  const S = (pts, side, r) => {
    const q = pts.map(([x, y]) => onTee(x, y, side));
    if (q.every(Boolean)) L.push(taperStroke(q, r));
  };
  for (const s of [1, -1]) {
    S([[s * 0.118, 1.372], [s * 0.15, 1.35], [s * 0.182, 1.322]], 1, 0.0024);
    S([[s * 0.1, 1.345], [s * 0.125, 1.31], [s * 0.148, 1.282]], 1, 0.002);
    S([[s * 0.055, 1.3], [s * 0.066, 1.27], [s * 0.074, 1.245]], 1, 0.0017);
    S([[s * 0.12, 1.372], [s * 0.155, 1.345], [s * 0.18, 1.315]], -1, 0.0022);
  }
  return L;
}

function teeFolds() {
  // Tapered ink lines riding just beside each big fold ridge (shadow side), anime style.
  const L = [];
  const T = (pts, side, r, off = 0.0085) => L.push(taperStroke(pts.map(([x, y]) => teeAt(x, y, side, off)), r));
  for (const s of [1, -1]) {
    T([[s * 0.17, 1.285], [s * 0.125, 1.18], [s * 0.088, 1.09]], 1, 0.0019);
    T([[s * 0.178, 1.218], [s * 0.15, 1.17], [s * 0.128, 1.14]], 1, 0.0016);
    T([[s * 0.142, 0.875], [s * 0.136, 0.94], [s * 0.132, 0.99]], 1, 0.0017);
    T([[s * 0.16, 1.275], [s * 0.11, 1.16], [s * 0.07, 1.06]], -1, 0.0017);
    T([[s * 0.138, 0.875], [s * 0.13, 0.97]], -1, 0.0015);
  }
  T([[0.05, 0.875], [0.052, 0.93]], 1, 0.0013, 0.0075);
  return L;
}

// Drop-shoulder armhole seam on the sleeve (upper-arm frame): high on the outside, low in the armpit.
function sleeveSeamGeo() {
  const pts = [];
  // Only the outer arc over the shoulder (the armpit half showed through as a stray arc in the side view).
  for (let i = 0; i <= 30; i++) {
    const th = -1.45 + (i / 30) * 2.9;
    const y = -0.085 + 0.05 * Math.cos(th);
    pts.push([Math.cos(th) * 0.0705, y, Math.sin(th) * 0.068]);
  }
  return taperStroke(pts, 0.0013);
}

function collarGeo() {
  // Mustard ribbed crew band matched to the master: a sloped band, one smooth U from the front, even width.
  const z = TEE_Z, y = NECK_Y;
  const dy = (th) => neckDip(1)(th) - 0.003 * Math.max(0, -Math.sin(th)); // back tucks a little lower (no inner double edge)
  const rib = (th) => 1 + 0.0025 * Math.cos(th * 56); // ribbing kept very subtle: clean edges like the master
  return loft([
    { y: y + 0.007, rx: 0.088, rz: 0.079, z, dy },
    { y: y + 0.006, rx: 0.093, rz: 0.084, z, dy },
    { y: y + 0.0, rx: 0.101, rz: 0.092, z, dy, d: rib },
    { y: y - 0.008, rx: 0.106, rz: 0.097, z, dy },
    { y: y - 0.013, rx: 0.105, rz: 0.096, z, dy },
    { y: y - 0.014, rx: 0.098, rz: 0.09, z, dy },
    { y: y - 0.003, rx: 0.09, rz: 0.081, z, dy },
  ], { seg: 112, closed: true });
}

// Neck + upper chest skin (world coords), matched to the master: thick, flaring into the trapezius and the
// chest inside the neckline. Width (half, X) at y 1.40..1.46: 0.080 -> 0.056.
const NECK_ST = [
  { y: 1.3, pole: true },
  { y: 1.32, rx: 0.088, rz: 0.062, z: -0.016 },
  { y: 1.35, rx: 0.092, rz: 0.066, z: -0.014, n: 2.2 },
  { y: 1.378, rx: 0.092, rz: 0.064, z: -0.012, n: 2.1 },
  { y: 1.396, rx: 0.084, rz: 0.058, z: -0.01 },
  { y: 1.406, rx: 0.07, rz: 0.053, z: -0.009 },
  { y: 1.418, rx: 0.058, rz: 0.05, z: -0.008 },
  { y: 1.435, rx: 0.052, rz: 0.048, z: -0.006 },
  { y: 1.46, rx: 0.049, rz: 0.046, z: -0.005 },
  { y: 1.49, rx: 0.041, rz: 0.04, z: -0.005 },
  { y: 1.505, pole: true },
];
const neckWorldGeo = () => smoothLoft(NECK_ST, { seg: 40, step: 0.004 });
const neckCurves = (() => {
  const st = NECK_ST.filter((r) => !r.pole), ys = st.map((r) => r.y);
  return { rx: new Curve1D(ys, st.map((r) => r.rx)), rz: new Curve1D(ys, st.map((r) => r.rz)), z: new Curve1D(ys, st.map((r) => r.z)), n: new Curve1D(ys, st.map((r) => r.n ?? 2)) };
})();
function neckAt(x, y, off = 0.0015) {
  const rx = neckCurves.rx.at(y), rz = neckCurves.rz.at(y), n = neckCurves.n.at(y);
  const t = Math.min(0.999, Math.abs(x) / rx);
  return [x, y, neckCurves.z.at(y) + rz * (1 - t ** n) ** (1 / n) + off];
}
// Clean anime neck lines: the two neck muscles forming a V toward the collar, and short collarbones.
function neckInk() {
  const L = [];
  for (const s of [1, -1]) {
    L.push(taperStroke([[0.04, 1.418], [0.026, 1.39], [0.008, 1.36]].map(([x, y]) => neckAt(s * x, y, 0.0012)), 0.0011));
    L.push(taperStroke([[0.068, 1.374], [0.046, 1.37], [0.022, 1.365]].map(([x, y]) => neckAt(s * x, y, 0.0012)), 0.001));
  }
  return L;
}
// Small dark jugular-notch shadow where the neck lines meet above the collar (a soft rounded triangle).
function notchGeo() {
  const pts = [[0, 1.354], [0.0045, 1.36], [0.0025, 1.365], [0, 1.367], [-0.0025, 1.365], [-0.0045, 1.36]];
  const pos = [...neckAt(0, 1.361, 0.0009)];
  for (const [x, y] of pts) pos.push(...neckAt(x, y, 0.0009));
  const idx = [];
  for (let k = 1; k <= pts.length; k++) idx.push(0, k, (k % pts.length) + 1);
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  return g;
}

function shortsSeatGeo() {
  return smoothLoft([
    { y: 1.0, pole: true },
    { y: 0.995, rx: 0.13, rz: 0.094, rz2: 0.098, n: 2.5, z: -0.012 },
    { y: 0.96, rx: 0.15, rz: 0.1, rz2: 0.11, n: 2.6, z: -0.012 },
    { y: 0.89, rx: 0.158, rz: 0.102, rz2: 0.1, n: 2.6, z: -0.012 },
    { y: 0.83, rx: 0.15, rz: 0.098, rz2: 0.094, n: 2.5, z: -0.012 },
    { y: 0.78, rx: 0.13, rz: 0.085, rz2: 0.088, n: 2.3, z: -0.012 },
    { y: 0.755, pole: true, z: -0.012 },
  ], { seg: 48 });
}

// ---------- limbs (local frames: origin at joint, bone along -Y; LEFT side, +X lateral, +Z front) ----------

const neckGeo = () => smoothLoft([
  { y: -0.075, pole: true },
  { y: -0.06, rx: 0.044, rz: 0.042 },
  { y: -0.02, rx: 0.037, rz: 0.036 },
  { y: 0.03, rx: 0.034, rz: 0.035 },
  { y: 0.075, rx: 0.036, rz: 0.038 },
  { y: 0.1, rx: 0.03, rz: 0.03 },
  { y: 0.11, pole: true },
], { seg: 28 });

const upperArmSkinGeo = (len) => smoothLoft([
  { y: -0.03, pole: true },
  { y: -0.06, rx: 0.038, rz: 0.038 },
  { y: -0.12, rx: 0.036, rz: 0.035 },
  { y: -len + 0.02, rx: 0.032, rz: 0.031 },
  { y: -len - 0.012, pole: true },
], { seg: 24 });

const sleeveGeo = () => smoothLoft([
  { y: 0.0, pole: true },
  { y: -0.012, rx: 0.045, rz: 0.048 },
  { y: -0.04, rx: 0.064, rz: 0.062 },
  { y: -0.07, rx: 0.068, rz: 0.065 },
  { y: -0.13, rx: 0.067, rz: 0.064, d: drape(0.03, 0.3) },
  { y: -0.2, rx: 0.065, rz: 0.062 },
  { y: -0.205, rx: 0.05, rz: 0.048 },
  { y: -0.206, pole: true },
], { seg: 40 });

const cuffGeo = () => {
  const rib = (th) => 1 + 0.008 * Math.cos(th * 36);
  return loft([
    { y: -0.197, rx: 0.065, rz: 0.062, d: rib },
    { y: -0.209, rx: 0.068, rz: 0.065, d: rib },
    { y: -0.222, rx: 0.066, rz: 0.063, d: rib },
    { y: -0.226, rx: 0.056, rz: 0.054 },
    { y: -0.2, rx: 0.056, rz: 0.054 },
  ], { seg: 48, closed: true });
};

const forearmGeo = (len) => smoothLoft([
  { y: 0.034, pole: true },
  { y: 0.02, rx: 0.028, rz: 0.028 },
  { y: 0.0, rx: 0.033, rx2: 0.031, rz: 0.03, rz2: 0.033 },
  { y: -0.045, rx: 0.036, rx2: 0.03, rz: 0.034, rz2: 0.03 },
  { y: -0.095, rx: 0.031, rx2: 0.027, rz: 0.03, rz2: 0.027 },
  { y: -0.155, rx: 0.024, rx2: 0.022, rz: 0.026, rz2: 0.023 },
  { y: -0.205, rx: 0.018, rx2: 0.017, rz: 0.023, rz2: 0.021 },
  { y: -len, rx: 0.0165, rx2: 0.016, rz: 0.022, rz2: 0.02 },
  { y: -len - 0.012, pole: true },
], { seg: 28 });

const thighSkinGeo = (len) => smoothLoft([
  { y: 0.04, pole: true },
  { y: 0.0, rx: 0.07, rz: 0.07 },
  { y: -len + 0.04, rx: 0.048, rz: 0.048 },
  { y: -len, pole: true },
], { seg: 24 });

// Shorts leg: one opening per leg, slight flare, sits on the thigh piece.
const shortsLegGeo = () => smoothLoft([
  { y: 0.07, pole: true },
  { y: 0.05, rx: 0.068, rx2: 0.058, rz: 0.076, rz2: 0.082 },
  { y: 0.0, rx: 0.084, rx2: 0.074, rz: 0.088, rz2: 0.098 },
  { y: -0.1, rx: 0.081, rx2: 0.07, rz: 0.083, rz2: 0.092, d: drape(0.02, 0.4) },
  { y: -0.22, rx: 0.076, rx2: 0.066, rz: 0.077, rz2: 0.082, d: drape(0.025, 0.9) },
  { y: -0.33, rx: 0.077, rx2: 0.067, rz: 0.078, rz2: 0.078, d: drape(0.03, 1.2) },
  { y: -0.352, rx: 0.079, rx2: 0.069, rz: 0.08, rz2: 0.08, d: drape(0.03, 1.2) },
  { y: -0.356, rx: 0.066, rx2: 0.058, rz: 0.066, rz2: 0.066 },
  { y: -0.357, pole: true },
], { seg: 48 });

const shinGeo = () => smoothLoft([
  { y: 0.045, pole: true },
  { y: 0.03, rx: 0.038, rz: 0.036 },
  { y: 0.0, rx: 0.045, rx2: 0.044, rz: 0.046, rz2: 0.042 },
  { y: -0.04, rx: 0.043, rx2: 0.043, rz: 0.04, rz2: 0.046 },
  { y: -0.1, rx: 0.044, rx2: 0.048, rz: 0.036, rz2: 0.056 },
  { y: -0.16, rx: 0.041, rx2: 0.044, rz: 0.034, rz2: 0.052 },
  { y: -0.24, rx: 0.034, rx2: 0.035, rz: 0.03, rz2: 0.037 },
  { y: -0.32, rx: 0.028, rx2: 0.029, rz: 0.027, rz2: 0.029 },
  { y: -0.38, rx: 0.027, rx2: 0.028, rz: 0.028, rz2: 0.03 },
  { y: -0.43, pole: true },
], { seg: 28 });

// ---------- assembly ----------

function buildArmL(chest) {
  const shoulder = joint('shoulderL', chest, A.shoulderL);
  const upper = joint('upperArmL', shoulder, A.shoulderL);
  const lenU = aim(upper, A.elbowL);
  mesh('upperArmSkinL', upper, upperArmSkinGeo(lenU), COLORS.skin);
  mesh('sleeveL', upper, sleeveGeo(), COLORS.tee);
  mesh('cuffL', upper, cuffGeo(), COLORS.teeTrim, LINE.body * 0.8);
  const seam = new THREE.Mesh(sleeveSeamGeo(), INK); seam.name = 'sleeveSeamL'; upper.add(seam);

  const fore = joint('forearmL', upper, A.elbowL);
  const lenF = aim(fore, A.wristL);
  mesh('elbowCapL', fore, blob(0.03, 0.031, 0.031), COLORS.skin);
  mesh('forearmSkinL', fore, forearmGeo(lenF), COLORS.skin);

  const hand = buildHandL();
  hand.position.copy(fore.worldToLocal(V(A.wristL)));
  fore.add(hand);
  return shoulder;
}

function buildLegL(pelvis) {
  const hip = joint('hipL', pelvis, A.hipL);
  const thigh = joint('thighL', hip, A.hipL);
  const lenT = aim(thigh, A.kneeL);
  mesh('thighSkinL', thigh, thighSkinGeo(lenT), COLORS.skin);
  mesh('shortsLegL', thigh, shortsLegGeo(), COLORS.shorts);

  const shin = joint('shinL', thigh, A.kneeL);
  aim(shin, A.ankleL);
  mesh('kneeCapL', shin, blob(0.044, 0.046, 0.044), COLORS.skin);
  mesh('shinSkinL', shin, shinGeo(), COLORS.skin);

  const foot = joint('footL', shin, A.ankleL);
  level(foot);
  foot.add(buildShoeL());
  return hip;
}

// Mirror a LEFT subtree into the RIGHT side: positions x -> -x, rotations mirrored, geometry mirrored.
function mirrorTree(src) {
  const geoCache = new Map();
  const dst = src.clone(true);
  dst.traverse((o) => {
    o.name = o.name.replace(/L(?=$|:)/, 'R');
    o.position.x *= -1;
    o.quaternion.set(o.quaternion.x, -o.quaternion.y, -o.quaternion.z, o.quaternion.w);
    if (o.isMesh) {
      if (!geoCache.has(o.geometry.uuid)) geoCache.set(o.geometry.uuid, mirrorX(o.geometry));
      o.geometry = geoCache.get(o.geometry.uuid);
    }
  });
  return dst;
}

export function buildBody() {
  const root = new THREE.Group();
  root.name = 'body';

  const pelvis = joint('pelvis', root, A.hip);
  mesh('shortsSeat', pelvis, local(shortsSeatGeo(), pelvis), COLORS.shorts);

  const spine = joint('spine', pelvis, [0, 1.08, -0.01]);
  const teeWorld = teeGeo();
  mesh('tee', spine, local(teeWorld.clone(), spine), COLORS.tee, LINE.body * 0.72);
  for (const g of teeSoftFolds(teeWorld)) { const m = new THREE.Mesh(local(g, spine), TEE_SOFT); m.name = 'teeSoftFold'; spine.add(m); }
  for (const g of teeFolds()) { const m = new THREE.Mesh(local(g, spine), INK); m.name = 'teeFoldInk'; spine.add(m); }

  const chest = joint('chest', spine, [0, 1.25, -0.01]);
  const neck = joint('neck', chest, A.neckBase);
  aim(neck, A.neckTop);
  // Neck geometry is authored with +Y up the neck; aim() points -Y at neckTop, so flip it.
  mesh('neckSkin', neck, local(neckWorldGeo(), neck), COLORS.skin, LINE.head);
  for (const g of neckInk()) { const m = new THREE.Mesh(local(g, neck), SKIN_INK); m.name = 'neckInk'; neck.add(m); }
  const notch = new THREE.Mesh(local(notchGeo(), neck), flat(SKIN_NOTCH, { side: THREE.DoubleSide })); notch.name = 'neckNotch'; neck.add(notch);
  const collar = inked(local(collarGeo(), chest), COLORS.teeTrim, LINE.detail * 1.2, { threshold: -0.55 });
  collar.name = 'collar'; chest.add(collar);

  const armL = buildArmL(chest);
  chest.add(mirrorTree(armL));

  const legL = buildLegL(pelvis);
  pelvis.add(mirrorTree(legL));

  root.updateMatrixWorld(true);
  return root;
}
