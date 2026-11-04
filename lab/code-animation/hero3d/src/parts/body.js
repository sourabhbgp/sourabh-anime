// OWNER: body agent. Neck, slim torso under an oversized navy ringer tee, black knee shorts, bare forearms and
// shins, relaxed curled hands, white canvas shoes. Joint hierarchy of Groups, each with its origin at its joint.
// Hierarchy and notes: notes/body.md.
import * as THREE from 'three';
import { inked, flat, toon, outline } from '../toon.js';
import { ANCHORS as A, COLORS, LINE } from '../spec.js';
import { loft, smoothLoft, blob, mirrorX, taperStroke, bumpGeo, softPatch, softMaterial, Curve1D } from './body/geo.js';
import { buildHandL } from './body/hand.js';
import { buildShoeL } from './body/shoe.js';
import { bakeCloth } from './body/clothBake.js';

const V = (a) => new THREE.Vector3(...a);
const DOWN = new THREE.Vector3(0, -1, 0);
const INK = flat(COLORS.line);
const SKIN_INK_2S = flat(COLORS.lineSkin, { side: THREE.DoubleSide }); // interior skin lines: neck, collarbones (shared line-art colour)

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
// ---------- skinning: the existing joint Groups are the bones
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
// Writes skinIndex/skinWeight from fn(x, y, z) -> [[bone, weight], ...] (up to 4; x, y, z in the geometry's own coords).
function addSkin(geo, fn) {
  const p = geo.attributes.position, si = new Uint16Array(p.count * 4), sw = new Float32Array(p.count * 4);
  for (let i = 0; i < p.count; i++) {
    const w = fn(p.getX(i), p.getY(i), p.getZ(i)).filter((e) => e[1] > 1e-4).sort((a, b) => b[1] - a[1]).slice(0, 4);
    const sum = w.reduce((a, e) => a + e[1], 0);
    w.forEach((e, k) => { si[i * 4 + k] = e[0]; sw[i * 4 + k] = e[1] / sum; });
  }
  geo.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(si, 4));
  geo.setAttribute('skinWeight', new THREE.Float32BufferAttribute(sw, 4));
  return geo;
}
function skinnedMesh(name, parent, geo, material, skeleton, root) {
  const m = new THREE.SkinnedMesh(geo, material);
  m.name = name;
  m.frustumCulled = false;
  parent.add(m);
  root.updateMatrixWorld(true);
  m.bind(skeleton, m.matrixWorld);
  return m;
}
// Tee weights, world coords. Bones: 0 teeLift (pelvis child), 1 spine, 2 chest, 3 shoulderHelperL, 4 shoulderHelperR,
// 5 upperArmL, 6 upperArmR, 7 shoulderLiftL, 8 shoulderLiftR.
// The drop-shoulder overhang goes with the helper, which takes half the arm's rotation.
function teeWeights(x, y) {
  const arm = sstep(0.14, 0.22, Math.abs(x)) * sstep(1.2, 1.31, y);
  const chest = sstep(1.08, 1.24, y), low = 1 - sstep(0.9, 1.04, y);
  const rest = 1 - arm;
  const tip = sstep(0.165, 0.235, Math.abs(x)); // the very end of the overhang runs on into the sleeve
  // Top of the shoulder: only rises (lift bone), on a gradient from the neck, up to the top of the raised sleeve.
  const top = sstep(0.1, 0.2, Math.abs(x)) * sstep(1.31, 1.345, y), o = 1 - top;
  return [[x > 0 ? 7 : 8, top], [x > 0 ? 3 : 4, o * arm * (1 - tip)], [x > 0 ? 5 : 6, o * arm * tip], [2, o * rest * chest], [1, o * rest * (1 - chest - low)], [0, o * rest * low]];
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
const NO_D = (r) => { const { d, ...rest } = r; return rest; };
// Hem slightly uneven (lower at the front-left, higher at the back-right).
const hemDy = (th) => 0.006 * Math.sin(th * 2 + 0.8) + 0.003 * Math.sin(th * 5 + 0.3);

const TEE_Z = -0.012;
// Round crew neckline matched to the master: sides at y ~1.404, front ~5.6 cm lower (U shape seen from the front).
const NECK_Y = 1.404, NECK_DIP = 0.07;
const neckDip = (k) => (th) => -NECK_DIP * k * Math.max(0, Math.sin(th)) ** 1.15;
// Top of the tee: tucked under the band at the front, lifted at the sides and back so the shoulder line runs
// straight into the collar with no bump.
const rightLift = (th) => 0.0048 * Math.max(0, Math.cos(th)) ** 4;
const sideLift = (k, lift) => (th) => neckDip(k)(th) + rightLift(th) + lift * (1 - Math.min(1, Math.max(0, Math.sin(th)) / 0.35)) ** 2;
function teeStations() {
  const z = TEE_Z;
  return [
    { y: 1.366, pole: true, z, dy: neckDip(1) },
    { y: 1.389, rx: 0.098, rz: 0.088, rz2: 0.089, z, dy: sideLift(1, 0.013) }, // neck opening (tucked under the collar)
    { y: 1.384, rx: 0.127, rz: 0.094, rz2: 0.097, z, dy: sideLift(0.97, 0.012) },
    { y: 1.378, rx: 0.172, rz: 0.102, rz2: 0.106, z, n: 2.15, dy: neckDip(1.03) },
    { y: 1.366, rx: 0.204, rz: 0.108, rz2: 0.112, z, n: 2.25, dy: neckDip(1.0) },
    { y: 1.358, rx: 0.222, rz: 0.112, rz2: 0.115, z, n: 2.35, dy: neckDip(1.0) },
    { y: 1.335, rx: 0.232, rz: 0.116, rz2: 0.118, z, n: 2.5, dy: neckDip(0.757) },
    { y: 1.305, rx: 0.231, rz: 0.12, rz2: 0.12, z, n: 2.5, dy: neckDip(0.414) }, // front heights stay monotonic (no ledge)
    { y: 1.27, rx: 0.22, rz: 0.122, rz2: 0.12, z, n: 2.5 },
    { y: 1.235, rx: 0.19, rz: 0.125, rz2: 0.12, z, n: 2.45 },
    { y: 1.16, rx: 0.178, rz: 0.122, rz2: 0.116, z, n: 2.4, d: drape(0.008) },
    { y: 1.06, rx: 0.169, rz: 0.119, rz2: 0.115, z, n: 2.4, d: drape(0.012, 0.6) },
    { y: 0.96, rx: 0.174, rz: 0.118, rz2: 0.116, z, n: 2.4, d: hemFlare(0.016, 1.1, 0.004) },
    { y: 0.875, rx: 0.177, rz: 0.118, rz2: 0.117, z, n: 2.4, d: hemFlare(0.018, 1.4, 0.008), dy: hemDy },
    { y: 0.866, rx: 0.177, rz: 0.118, rz2: 0.117, z, n: 2.4, d: hemFlare(0.018, 1.4, 0.008), dy: hemDy },
    { y: 0.864, rx: 0.172, rz: 0.112, rz2: 0.111, z, n: 2.4, dy: hemDy },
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
function teeGeo() {
  const opts = { seg: 96, step: 0.005 };
  const g = bumpGeo(smoothLoft(teeStations(), opts), teeRidges());
  const plain = smoothLoft(teeStations().map(NO_D), opts);
  g.setAttribute('normal', plain.attributes.normal.clone()); // cel and ink shell read the smooth surface
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const k = 1 - sstep(0.11, 0.17, Math.abs(p.getX(i)));
    if (k > 0 && p.getY(i) > 1.28) p.setZ(i, p.getZ(i) + k * (collarWarpZ(p.getZ(i)) - p.getZ(i)));
  }
  return g;
}
// Front half of the neckline bends around the neck in profile. Only z moves, so the front view is unchanged.
function collarWarpZ(z) {
  const R = 0.1, t = (z - TEE_Z) / R;
  return t <= 0 || t >= 1 ? z : TEE_Z + R * t ** 0.8;
}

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

// Painted on the real tee surface (raycast): hard tapered fold shapes in the single shadow tone, the ink line and
// shadow strip that separate sleeve from torso while the arm is down, and armpit folds that appear when it rises.
function teeShapes(teeWorld, sleeveWorld) {
  const probeFor = (side) => {
    const pos = teeWorld.attributes.position, ix = teeWorld.index.array, keep = [];
    for (let i = 0; i < ix.length; i += 3) {
      const v = ix[i];
      if (pos.getY(v) > 1.04 && pos.getZ(v) * side > -0.02) keep.push(ix[i], ix[i + 1], ix[i + 2]);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', pos);
    g.setIndex(keep);
    return new THREE.Mesh(g, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }));
  };
  const probe = probeFor(1);
  const rc = new THREE.Raycaster();
  const onTee = (x, y, off = 0.0016) => {
    rc.set(new THREE.Vector3(x, y, 1), new THREE.Vector3(0, 0, -1));
    const hit = rc.intersectObject(probe)[0];
    return hit ? hit.point.addScaledVector(new THREE.Vector3(0, 0, 1), off).toArray() : null;
  };
  // Tapered shape along a curve: pointed at both ends, fattest a third of the way along.
  const shape = (ctrl, w, fatStart = false) => {
    const curve = new THREE.CatmullRomCurve3(ctrl.map(([x, y]) => new THREE.Vector3(x, y, 0)));
    const n = 16, pos = [], idx = [];
    for (let i = 0; i <= n; i++) {
      const t = i / n, q = curve.getPoint(t), tg = curve.getTangent(t);
      const hw = Math.max(0.0002, fatStart ? w * Math.min(1, t / 0.1) * (1 - t) ** 1.4 : w * Math.sin(Math.PI * t ** 0.7) ** 0.9);
      const a = onTee(q.x - tg.y * hw, q.y + tg.x * hw), b = onTee(q.x + tg.y * hw, q.y - tg.x * hw);
      if (!a || !b) return null;
      pos.push(...a, ...b);
    }
    for (let i = 0; i < n; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx);
    return g;
  };
  const line = (ctrl, r) => {
    const curve = new THREE.CatmullRomCurve3(ctrl.map(([x, y]) => new THREE.Vector3(x, y, 0)));
    const pts = [];
    for (let i = 0; i <= 12; i++) { const q = curve.getPoint(i / 12), h = onTee(q.x, q.y, 0.002); if (h) pts.push(h); }
    return taperStroke(pts, r);
  };
  const folds = [ // fat at a tension point, thin fast, curved; one strong (armpit), small ones at the shoulder
    shape([[0.176, 1.252], [0.15, 1.206], [0.119, 1.18], [0.092, 1.171]], 0.0105, true),
    shape([[0.158, 1.33], [0.142, 1.3], [0.122, 1.284]], 0.0052, true),
    shape([[-0.152, 1.322], [-0.14, 1.285], [-0.116, 1.262]], 0.0058, true),
  ].filter(Boolean);

  // Where the sleeve comes out of the torso on the front: the same navy on both sides, so it needs drawing.
  const sleeveProbe = new THREE.Mesh(sleeveWorld, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }));
  const zOf = (m, x, y) => { rc.set(new THREE.Vector3(x, y, 1), new THREE.Vector3(0, 0, -1)); const h = rc.intersectObject(m)[0]; return h ? h.point.z : null; };
  const crossX = (y) => {
    let lo = 0.13, hi = 0.215;
    for (let k = 0; k < 7; k++) {
      const x = (lo + hi) / 2, a = zOf(sleeveProbe, x, y), b = zOf(probe, x, y);
      if (a === null || (b !== null && a < b)) lo = x; else hi = x;
    }
    return (lo + hi) / 2;
  };
  const rows = [];
  for (let i = 0; i <= 10; i++) { const y = 1.25 - i * 0.0108; rows.push([crossX(y), y]); }
  const pit = { L: [], R: [] }, edgeInk = { L: [], R: [] };
  for (const [tag, sd] of [['L', 1], ['R', -1]]) {
    const ink = rows.map(([x, y]) => onTee(sd * (x - 0.0006), y, 0.0022)).filter(Boolean);
    edgeInk[tag].push(taperStroke(ink, 0.0016));
    const f1 = shape([[sd * 0.18, 1.24], [sd * 0.15, 1.2], [sd * 0.112, 1.178]], 0.006);
    const f2 = shape([[sd * 0.176, 1.2], [sd * 0.15, 1.15], [sd * 0.128, 1.125]], 0.0045);
    if (f1) pit[tag].push(f1);
    if (f2) pit[tag].push(f2);
  }
  return { folds, edgeInk, pit };
}

function teeFolds() {
  // Short curved ink lines rising out of the hem wave.
  const L = [];
  const T = (pts, side, r, off = 0.0065) => L.push(taperStroke(pts.map(([x, y]) => teeAt(x, y, side, off)), r));
  T([[0.138, 0.874], [0.132, 0.915], [0.116, 0.955]], 1, 0.0014);
  T([[-0.138, 0.872], [-0.13, 0.9], [-0.117, 0.925]], 1, 0.0012);
  T([[0.05, 0.872], [0.056, 0.9], [0.07, 0.925]], 1, 0.0012);
  T([[0.13, 0.874], [0.122, 0.915], [0.108, 0.945]], -1, 0.0012);
  T([[-0.126, 0.872], [-0.118, 0.9], [-0.106, 0.92]], -1, 0.0011);
  return L;
}

const COLLAR_X = 0.003, NECK_LINE_X = 0.004; // the master's band and throat V sit slightly right of centre
const collarDy = (th) => neckDip(1)(th) + 0.007 * Math.max(0, -Math.sin(th)) + rightLift(th); // back sits higher: shorter neck in profile

// Thin darker inner edge on the far side of the band, seen beside the neck (master).
function collarBackEdgeGeo() {
  const y = NECK_Y, n = 48;
  const pos = [], idx = [];
  for (let i = 0; i <= n; i++) {
    const th = Math.PI + 0.12 + (i / n) * (Math.PI - 0.24);
    const h = 0.0075 * Math.sin((i / n) * Math.PI) ** 0.5;
    const top = y + 0.0047 + collarDy(th);
    for (const [yy, r] of [[top, 0.955], [top - h, 0.965]]) {
      pos.push(COLLAR_X + Math.cos(th) * 0.094 * r, yy, TEE_Z + Math.sin(th) * 0.081 * r);
    }
  }
  for (let i = 0; i < n; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  return g;
}

// One continuous ink line where the band meets the tee on the front half (the shell alone leaves gaps there:
// the tee rises over it at the sides and a sliver of navy shows between band and shell lower down).
function collarEdgeInk() {
  const pts = [];
  for (let i = 0; i <= 64; i++) {
    const th = -0.02 + (i / 64) * (Math.PI + 0.04);
    const f = Math.min(1, Math.max(0, Math.sin(th)) / 0.35); // 0 at the sides, 1 across the front
    const up = 0.006 * (1 - f) ** 2;
    pts.push([COLLAR_X + Math.cos(th) * 0.1068, NECK_Y - 0.0095 - 0.0052 * f + neckDip(1)(th) + rightLift(th) + up, collarWarpZ(TEE_Z + Math.sin(th) * 0.0975)]);
  }
  return taperStroke(pts, 0.00052, { tubular: 96 });
}

function collarGeo() {
  // Mustard ribbed crew band matched to the master: a sloped band, one smooth U from the front, even width.
  const z = TEE_Z, y = NECK_Y;
  const dy = collarDy;
  const rib = (th) => 1 + 0.0025 * Math.cos(th * 56); // ribbing kept very subtle: clean edges like the master
  const g = loft([
    { y: y + 0.0045, rx: 0.094, rz: 0.081, z, x: COLLAR_X, dy },
    { y: y + 0.004, rx: 0.097, rz: 0.085, z, x: COLLAR_X, dy },
    { y: y - 0.001, rx: 0.102, rz: 0.092, z, x: COLLAR_X, dy, d: rib },
    { y: y - 0.008, rx: 0.106, rz: 0.097, z, x: COLLAR_X, dy },
    { y: y - 0.013, rx: 0.105, rz: 0.096, z, x: COLLAR_X, dy },
    { y: y - 0.014, rx: 0.098, rz: 0.09, z, x: COLLAR_X, dy },
    { y: y - 0.005, rx: 0.096, rz: 0.083, z, x: COLLAR_X, dy },
  ], { seg: 112, closed: true });
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) p.setZ(i, collarWarpZ(p.getZ(i)));
  g.computeVertexNormals();
  return g;
}

// Neck + upper chest skin (world coords), matched to the master: thick, flaring into the trapezius and the
// chest inside the neckline. Width (half, X) at y 1.40..1.46: 0.080 -> 0.056.
const NECK_ST = [
  { y: 1.3, pole: true },
  { y: 1.32, rx: 0.088, rz: 0.062, z: -0.016 },
  { y: 1.35, rx: 0.092, rz: 0.066, z: -0.014, n: 2.2 },
  { y: 1.378, rx: 0.092, rz: 0.064, z: -0.012, n: 2.1 },
  { y: 1.396, rx: 0.09, rz: 0.056, z: -0.01, x: 0.002 },
  { y: 1.406, rx: 0.077, rz: 0.05, z: -0.009, x: 0.0035 },
  { y: 1.418, rx: 0.066, rz: 0.046, z: -0.008, x: 0.0045 },
  { y: 1.435, rx: 0.059, rz: 0.043, z: -0.006, x: 0.0045 },
  { y: 1.46, rx: 0.054, rz: 0.041, z: -0.005, x: 0.003 },
  { y: 1.49, rx: 0.045, rz: 0.036, z: -0.005, x: 0.001 },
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
  // Flat wedges painted on the neck: thin at the start, thickest near the end, then a quick point.
  const wedge = (ctrl, w, peak = 0.82) => {
    const curve = new THREE.CatmullRomCurve3(ctrl.map(([x, y]) => new THREE.Vector3(x, y, 0)));
    const n = 28, pos = [], idx = [];
    for (let i = 0; i <= n; i++) {
      const t = i / n, p = curve.getPoint(t), tg = curve.getTangent(t);
      const hw = w * (t < peak ? (t / peak) ** 1.3 : (1 - t) / (1 - peak));
      pos.push(...neckAt(NECK_LINE_X + p.x - tg.y * hw, p.y + tg.x * hw, 0.0011), ...neckAt(NECK_LINE_X + p.x + tg.y * hw, p.y - tg.x * hw, 0.0011));
    }
    for (let i = 0; i < n; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx);
    return g;
  };
  const L = [];
  for (const s of [1, -1]) {
    L.push(wedge([[s * 0.031, 1.412], [s * 0.021, 1.384], [s * 0.0105, 1.352]], 0.0021));
    L.push(wedge([[s * 0.068, 1.367], [s * 0.042, 1.363], [s * 0.022, 1.3595], [s * 0.0125, 1.351]], 0.0013, 0.7));
  }
  return L;
}
// Soft vertical teardrop shadow at the throat, between the lower ends of the neck lines; fades out at its edge.
function notchGeo() {
  const W = 0.0075, Hh = 0.0115, yc = 1.3625, rows = [];
  for (let k = 0; k <= 6; k++) {
    const sc = k / 6, a = 0.8 * (1 - sc * sc), row = [];
    for (let i = 0; i <= 24; i++) {
      const ph = (i / 24) * Math.PI * 2;
      const x = sc * W * Math.sin(ph) * Math.abs(Math.sin(ph / 2));
      row.push([...neckAt(NECK_LINE_X + x, yc + sc * Hh * Math.cos(ph), 0.0009), a]);
    }
    rows.push(row);
  }
  return softPatch(rows, COLORS.skin[1]);
}

// Real waistband, seen when the hem lifts.
const waistbandGeo = () => {
  const z = -0.012;
  return loft([
    { y: 0.992, rx: 0.136, rz: 0.094, rz2: 0.094, n: 2.5, z },
    { y: 0.988, rx: 0.143, rz: 0.1, rz2: 0.1, n: 2.5, z },
    { y: 0.957, rx: 0.155, rz: 0.102, rz2: 0.1, n: 2.6, z },
    { y: 0.952, rx: 0.15, rz: 0.097, rz2: 0.095, n: 2.6, z },
  ], { seg: 64, closed: true });
};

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
  { y: -0.085, pole: true },
  { y: -0.1, rx: 0.033, rz: 0.033 },
  { y: -0.13, rx: 0.036, rz: 0.035 },
  { y: -len + 0.02, rx: 0.032, rz: 0.031 },
  { y: -len - 0.012, pole: true },
], { seg: 24 });

const sleeveGeo = () => smoothLoft([
  { y: 0.0, pole: true },
  { y: -0.012, rx: 0.044, rz: 0.044 },
  { y: -0.04, rx: 0.06, rz: 0.056 },
  { y: -0.07, rx: 0.063, rz: 0.058 },
  { y: -0.13, rx: 0.059, rz: 0.054 },
  { y: -0.2, rx: 0.055, rz: 0.05 },
  { y: -0.204, rx: 0.046, rz: 0.042 },
  { y: -0.205, pole: true },
], { seg: 40 });

// The band sits on the sleeve: same size at its top edge, rounded corners, only a hair proud.
const cuffGeo = () => loft([
  { y: -0.1985, rx: 0.0548, rz: 0.0498 },
  { y: -0.2015, rx: 0.0562, rz: 0.0512 },
  { y: -0.2085, rx: 0.0568, rz: 0.0518 },
  { y: -0.2155, rx: 0.0562, rz: 0.0512 },
  { y: -0.2195, rx: 0.0535, rz: 0.0488 },
  { y: -0.2205, rx: 0.0495, rz: 0.0452 },
  { y: -0.199, rx: 0.048, rz: 0.044 },
], { seg: 64, closed: true });

// Open sleeve mouth: a flat dark floor inside the band; the arm passes through it.
function cuffMouthGeo() {
  const g = new THREE.CircleGeometry(1, 40);
  g.rotateX(Math.PI / 2);
  g.scale(0.0505, 1, 0.046);
  g.translate(0, -0.2195, 0);
  return g;
}

// Clean ribbing: fine darker lines on the band; the band's edge stays a smooth curve.
function cuffRibGeo() {
  const n = 40, half = 0.00042, pos = [], idx = [];
  const prof = [[-0.2015, 0.0566, 0.0516], [-0.2085, 0.0572, 0.0522], [-0.2155, 0.0566, 0.0516]];
  for (let k = 0; k < n; k++) {
    const th = (k / n) * Math.PI * 2, c = Math.cos(th), sn = Math.sin(th), base = pos.length / 3;
    for (const [y, rx, rz] of prof) {
      const px = rx * c, pz = rz * sn;
      pos.push(px - sn * half, y, pz + c * half, px + sn * half, y, pz - c * half);
    }
    for (let r = 0; r < prof.length - 1; r++) { const a = base + r * 2; idx.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  return g;
}

const forearmGeo = (len) => smoothLoft([
  { y: 0.034, pole: true },
  { y: 0.02, rx: 0.028, rz: 0.028 },
  { y: 0.0, rx: 0.033, rx2: 0.031, rz: 0.03, rz2: 0.033 },
  { y: -0.045, rx: 0.036, rx2: 0.03, rz: 0.034, rz2: 0.03 },
  { y: -0.095, rx: 0.031, rx2: 0.027, rz: 0.03, rz2: 0.027 },
  { y: -0.155, rx: 0.024, rx2: 0.022, rz: 0.026, rz2: 0.023 },
  { y: -0.205, rx: 0.0185, rx2: 0.0178, rz: 0.0243, rz2: 0.0225 },
  { y: -len, rx: 0.0166, rx2: 0.0162, rz: 0.0238, rz2: 0.0225 },
  { y: -len - 0.012, rx: 0.0125, rz: 0.018 },
  { y: -len - 0.03, pole: true },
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
  // Cloth at the end of the sleeve rides this bone: it trails the arm a little and settles (see clothBake.js).
  const lagB = joint('sleeveLagL', shoulder, A.shoulderL);
  lagB.quaternion.copy(upper.quaternion);
  mesh('cuffL', lagB, cuffGeo(), COLORS.teeTrim, LINE.body * 0.8);
  const rootFold = new THREE.Mesh(taperStroke([[0.0455, -0.1, 0.0375], [0.0305, -0.125, 0.0485], [0.012, -0.136, 0.0545]], 0.0024), flat(COLORS.tee[1]));
  rootFold.name = 'sleeveFoldL'; lagB.add(rootFold);
  const ribs = new THREE.Mesh(cuffRibGeo(), flat(COLORS.teeTrim[1], { side: THREE.DoubleSide })); ribs.name = 'cuffRibsL'; lagB.add(ribs);
  const mouth = new THREE.Mesh(cuffMouthGeo(), flat(0x0a0f20, { side: THREE.DoubleSide })); mouth.name = 'sleeveMouthL'; lagB.add(mouth);

  const fore = joint('forearmL', upper, A.elbowL);
  const lenF = aim(fore, A.wristL);
  mesh('elbowCapL', fore, blob(0.03, 0.031, 0.031), COLORS.skin);
  mesh('forearmSkinL', fore, forearmGeo(lenF), COLORS.skin);
  // Elbow landmark: one short skin tick on the outer line, just under the cuff.
  const tick = new THREE.Mesh(taperStroke([[0.0312, 0.012, -0.0135], [0.0332, -0.004, -0.0135], [0.0318, -0.021, -0.0115]], 0.0011), SKIN_INK_2S);
  tick.name = 'elbowTickL'; fore.add(tick);

  const hand = buildHandL();
  hand.position.copy(fore.worldToLocal(V(A.wristL)));
  fore.add(hand);
  const cap = hand.getObjectByName('wristCapL');
  if (cap) cap.visible = false; // forearm runs into the palm: two shells at the wrist, not three
  return shoulder;
}

function buildLegL(pelvis) {
  const hip = joint('hipL', pelvis, A.hipL);
  const thigh = joint('thighL', hip, A.hipL);
  const lenT = aim(thigh, A.kneeL);
  mesh('thighSkinL', thigh, thighSkinGeo(lenT), COLORS.skin);
  const leg = inked(shortsLegGeo(), COLORS.shorts, LINE.body, { threshold: -0.5, lineColor: COLORS.shorts[1] });
  leg.name = 'shortsLegL'; thigh.add(leg);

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
  const seat = inked(local(shortsSeatGeo(), pelvis), COLORS.shorts, LINE.body, { threshold: -0.5, lineColor: COLORS.shorts[1] });
  seat.name = 'shortsSeat'; pelvis.add(seat);
  const band = inked(local(waistbandGeo(), pelvis), COLORS.shorts, LINE.detail, { threshold: -0.2, lineColor: COLORS.shorts[1] });
  band.name = 'shortsWaistband'; pelvis.add(band);
  const teeLift = joint('teeLift', pelvis, A.hip);

  const spine = joint('spine', pelvis, [0, 1.08, -0.01]);

  const chest = joint('chest', spine, [0, 1.25, -0.01]);
  const neck = joint('neck', chest, A.neckBase);
  aim(neck, A.neckTop);
  // Neck geometry is authored with +Y up the neck; aim() points -Y at neckTop, so flip it.
  // Low cel threshold: the flare above the collar must not catch a smudge of shadow (the jaw shadow is the head's).
  const neckSkin = inked(local(neckWorldGeo(), neck), COLORS.skin, LINE.head, { threshold: -0.3 });
  neckSkin.name = 'neckSkin'; neck.add(neckSkin);
  for (const g of neckInk()) { const m = new THREE.Mesh(local(g, neck), SKIN_INK_2S); m.name = 'neckInk'; neck.add(m); }
  const notch = new THREE.Mesh(local(notchGeo(), neck), softMaterial()); notch.name = 'neckNotch'; neck.add(notch);
  const collar = inked(local(collarGeo(), chest), COLORS.teeTrim, LINE.detail * 0.7, { threshold: -0.55 });
  collar.name = 'collar'; chest.add(collar);
  const backEdge = new THREE.Mesh(local(collarBackEdgeGeo(), chest), flat(COLORS.teeTrim[1], { side: THREE.DoubleSide }));
  backEdge.name = 'collarBackEdge'; chest.add(backEdge);
  const edge = new THREE.Mesh(local(collarEdgeInk(), chest), INK); edge.name = 'collarEdgeInk'; chest.add(edge);

  const helperL = joint('shoulderHelperL', chest, A.shoulderL);
  const helperR = joint('shoulderHelperR', chest, A.shoulderR);
  const liftL = joint('shoulderLiftL', chest, A.shoulderL);
  const liftR = joint('shoulderLiftR', chest, A.shoulderR);
  const armL = buildArmL(chest);
  chest.add(mirrorTree(armL));
  const upperL = armL.getObjectByName('upperArmL');
  const upperR = chest.getObjectByName('upperArmR');
  root.updateMatrixWorld(true);

  // Tee: one skinned mesh; its ink and painted shapes share the skeleton.
  const skel = new THREE.Skeleton([teeLift, spine, chest, helperL, helperR, upperL, upperR, liftL, liftR]);
  const teeWorld = teeGeo();
  const onSpine = (g) => local(addSkin(g, teeWeights), spine);
  const shapes = teeShapes(teeWorld, sleeveGeo().applyMatrix4(upperL.matrixWorld));
  const tee = skinnedMesh('tee', spine, onSpine(teeWorld.clone()), toon(COLORS.tee), skel, root);
  outline(tee, LINE.body * 0.72);
  const SHADE = flat(COLORS.tee[1], { side: THREE.DoubleSide });
  for (const g of shapes.folds) skinnedMesh('teeFold', spine, onSpine(g), SHADE, skel, root);
  for (const g of teeFolds()) skinnedMesh('teeFoldInk', spine, onSpine(g), INK, skel, root);
  // Arm-down ink and arm-up folds fade with the arm angle (never an instant swap). One material per side and group.
  const armDown = { L: [], R: [] }, armRaised = { L: [], R: [] };
  const fadeMat = (hex) => flat(hex, { side: THREE.DoubleSide, transparent: true, depthWrite: false });
  const downMat = { L: fadeMat(COLORS.line), R: fadeMat(COLORS.line) }, upMat = { L: fadeMat(COLORS.tee[1]), R: fadeMat(COLORS.tee[1]) };
  for (const t of ['L', 'R']) {
    for (const g of shapes.edgeInk[t]) armDown[t].push(skinnedMesh('sleeveEdgeInk' + t, spine, onSpine(g), downMat[t], skel, root));
    for (const g of shapes.pit[t]) armRaised[t].push(skinnedMesh('armpitFold' + t, spine, onSpine(g), upMat[t], skel, root));
  }

  // Sleeves: root on the helper, blending to the arm over 9 cm.
  const lagL = root.getObjectByName('sleeveLagL'), lagR = root.getObjectByName('sleeveLagR');
  for (const [upper, helper, tag, geo, lagBone] of [[upperL, helperL, 'L', sleeveGeo(), lagL], [upperR, helperR, 'R', mirrorX(sleeveGeo()), lagR]]) {
    const sd = tag === 'L' ? 1 : -1;
    // The outer side (the top of a raised arm) stays almost rigid so its line stays straight; the armpit side blends over 9 cm.
    addSkin(geo, (x, y) => { const lat = Math.min(1, Math.max(0, (sd * x) / 0.05)); const a = sstep(0.0, -0.09 * (1 - 0.75 * lat), y); return [[1, a], [0, 1 - a]]; });
    const sl = skinnedMesh('sleeve' + tag, upper, geo, toon(COLORS.tee), new THREE.Skeleton([helper, lagBone]), root);
    outline(sl, LINE.body * 0.72);
  }

  // Runs before the pelvis subtree updates each frame: helpers take half the arm, the shoulder and hem lift with a raised
  // arm, painted shapes fade. In a clip every value comes from the baked table (clothBake.js); a pose outside it uses the
  // plain formulas.
  const sides = [['L', root.getObjectByName('shoulderL'), upperL, helperL, liftL, lagL], ['R', root.getObjectByName('shoulderR'), upperR, helperR, liftR, lagR]]
    .map(([tag, sh, up, helper, lift, lag]) => ({ tag, sh, up, helper, lift, lag, l0: lift.position.clone(), sh0: sh.position.clone(), h0: helper.position.clone(), up0: up.quaternion.clone().invert(),
      rest: new THREE.Vector3(0, -1, 0).applyQuaternion(up.quaternion) }));
  const baked = bakeCloth(sides[0].up0, sides[0].rest);
  if (typeof window !== 'undefined') window.__clothHits = () => (baked ? baked.frameOf.size + ' unique poses' : 'no table');
  const lift0 = teeLift.position.clone(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), va = new THREE.Vector3(), Q1 = new THREE.Quaternion();
  const pelvisUpdate = pelvis.updateMatrixWorld;
  pelvis.updateMatrixWorld = function (force) {
    const fr = baked ? baked.find(sides[0].sh.quaternion, sides[1].sh.quaternion) : undefined;
    let top = 0;
    for (const a of sides) {
      qa.copy(a.up.quaternion).multiply(a.up0).premultiply(a.sh.quaternion);
      let raise, lift, down, upF;
      if (fr !== undefined) {
        const t = baked.side[a.tag];
        raise = t.raise[fr]; lift = t.lift[fr]; down = t.down[fr]; upF = t.up[fr];
        a.helper.quaternion.slerpQuaternions(Q1, qb.copy(t.helperDelta[fr]).multiply(qa), 0.5);
        // sleeve end: the arm's rotation with the trailing delta, expressed in the shoulder's frame
        a.lag.quaternion.copy(a.sh.quaternion).invert().multiply(t.sleeveDelta[fr]).multiply(a.sh.quaternion).multiply(a.up.quaternion);
      } else {
        const angle = va.copy(a.rest).applyQuaternion(qa).angleTo(DOWN);
        raise = sstep(1.05, 1.75, angle); lift = sstep(0.9, 1.6, angle);
        down = 1 - sstep(0.45, 0.75, angle); upF = sstep(0.85, 1.15, angle);
        a.helper.quaternion.slerpQuaternions(Q1, qa, 0.5);
        a.lag.quaternion.copy(a.up.quaternion);
      }
      top = Math.max(top, raise);
      a.sh.position.y = a.sh0.y + 0.024 * raise;
      a.helper.position.y = a.h0.y + 0.024 * raise;
      a.lag.position.copy(a.up.position);
      a.lift.position.y = a.l0.y + 0.05 * lift;
      downMat[a.tag].opacity = down;
      upMat[a.tag].opacity = upF;
      for (const m of armDown[a.tag]) m.visible = down > 0.004;
      for (const m of armRaised[a.tag]) m.visible = upF > 0.004;
    }
    teeLift.position.y = lift0.y + 0.024 * (fr !== undefined ? baked.top[fr] : top);
    pelvisUpdate.call(this, force);
  };

  const legL = buildLegL(pelvis);
  pelvis.add(mirrorTree(legL));

  root.updateMatrixWorld(true);
  applyDebugPose(root);
  if (typeof window !== 'undefined') window.__heroBody = root; // tools/cloth-scan.mjs reads the rig through this
  return root;
}

// Debug poses: ?pose=armup | wave | across. Rotations go on the shoulder Groups (identity at rest) and the elbows.
function applyDebugPose(root) {
  const pose = typeof location === 'undefined' ? null : new URLSearchParams(location.search).get('pose');
  if (!pose) return;
  const E = (x, y, z, o = 'XYZ') => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z, o));
  const mirror = (q) => new THREE.Quaternion(q.x, -q.y, -q.z, q.w);
  const set = (side, q, elbow) => {
    root.getObjectByName('shoulder' + side).quaternion.copy(side === 'L' ? q : mirror(q));
    const f = root.getObjectByName('forearm' + side);
    f.quaternion.multiply(E(-elbow, 0, 0));
  };
  const up = E(0, 0, 1.42);
  if (pose === 'armup') { set('L', up, 0.15); set('R', up, 0.15); }
  if (/^a\d+$/.test(pose)) { const q = E(0, 0, (Number(pose.slice(1)) - 9) * Math.PI / 180); set('L', q, 0.15); set('R', q, 0.15); } // ?pose=a60: arm at 60 degrees
  if (pose === 'wave') set('L', E(0, 0, 0.3).multiply(E(0, 0.5, 0)), 2.3);
  if (pose === 'across') set('L', E(0, -0.3, 0).multiply(E(-0.72, 0, 0)).multiply(E(0, -Math.PI / 2, 0)), 1.5);
}
