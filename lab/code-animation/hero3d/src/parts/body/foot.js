// Bare LEFT foot in a hawai chappal. The right foot is the mirrored copy (mirrorTree in body.js).
// Tree under body.js's footL: footAimL (static turn-out) > footRollL (roll about the ankle) > footSkinL, slipperL
// (slipperSoleL, slipperStrapL), toesL (at the ball: 5 toes, slipperPostL).
// Skin, sole and strap are continuous meshes bent on the CPU, so the ink stays one line through the bend; everything in front
// of the bend zone turns exactly like toesL. Every move is a rotation about local X, which mirrorTree leaves unchanged, so
// one code path serves L and R.
import * as THREE from 'three';
import { toon, flat } from '../../toon.js';
import { COLORS } from '../../spec.js';
import { taperStroke, Curve1D, flipWinding } from './geo.js';
import { GROUND, BALL, LAG, soleTop, sstep, zLoft, setInk, inkMat, inkedMesh } from './foot/shape.js';
import { buildSlipperL } from './slipper.js';

export const TURN_OUT = 0.14; // rest turn-out of each foot, radians (reference: feet turned out slightly)
const SKIN_INK = inkMat(0.0019, COLORS.lineSkinOuter);
const TOE_INK = inkMat(0.0015, COLORS.lineSkinOuter);
const LINE_MAT = flat(COLORS.lineSkin, { side: THREE.DoubleSide });
const CONTACT_MAT = flat(COLORS.lineSkinOuter);
const SKIN = () => toon(COLORS.skin, { threshold: 0.18 });
const TOE_SKIN = () => toon(COLORS.skin, { sideShade: 0, threshold: 0.18 });

const SINK = 0.012; // skin goes this far into the rubber: a steep crossing gives a clean contact line, a tangent one a jagged one
const ROWS = [
  { at: -0.0625, w: 0.02, wi: 0.02, top: -0.038 },
  { at: -0.058, w: 0.026, wi: 0.026, top: -0.024 },
  { at: -0.05, w: 0.0285, wi: 0.0285, top: -0.009 },
  { at: -0.04, w: 0.0285, wi: 0.0285, top: 0.005 },
  { at: -0.028, w: 0.0285, wi: 0.0285, top: 0.022 },
  { at: -0.008, w: 0.0285, wi: 0.0285, top: 0.034 },
  { at: 0.012, w: 0.0295, wi: 0.0285, top: 0.028 },
  { at: 0.03, w: 0.0315, wi: 0.03, top: 0.012 },
  { at: 0.055, w: 0.0365, wi: 0.034, top: -0.007 },
  { at: 0.08, w: 0.042, wi: 0.0395, top: -0.021 },
  { at: 0.105, w: 0.046, wi: 0.0455, top: -0.031 },
  { at: 0.125, w: 0.0465, wi: 0.0485, top: -0.038 },
  { at: 0.138, w: 0.043, wi: 0.0485, top: -0.044 },
  { at: 0.15, w: 0.03, wi: 0.0445, top: -0.051 },
].map((r) => ({ ...r, bot: soleTop(r.at) - SINK, n: 2.5 }));

function skinGeo() {
  const g = zLoft(ROWS, { back: { at: -0.0665, h: -0.052 }, front: { at: 0.156, h: -0.06 }, seg: 44 });
  const p = g.attributes.position;
  // Inner arch: the underside lifts off the sole on the big toe side.
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const a = sstep(-0.02, 0.03, z) * (1 - sstep(0.06, 0.105, z)) * (1 - sstep(-0.03, 0, x)) * (1 - sstep(-0.062, -0.03, y));
    p.setY(i, y + a * 0.011);
  }
  g.computeVertexNormals();
  return setInk(g, (x, y, z) => (1 - sstep(0.13, 0.15, z)) * (1 - sstep(0.012, 0.03, y)));
}

const TOE_SINK = 0.0035;
// x, tip z, half width, height, base z; yaw leans the toe a little.
const TOES = [
  { name: 'bigToe', x: -0.0365, tip: 0.194, hw: 0.0132, h: 0.0225, base: 0.135, yaw: 0.02 },
  { name: 'toe2', x: -0.0088, tip: 0.191, hw: 0.0082, h: 0.0175, base: 0.135, yaw: 0.0 },
  { name: 'toe3', x: 0.0082, tip: 0.182, hw: 0.0077, h: 0.0165, base: 0.13, yaw: -0.03 },
  { name: 'toe4', x: 0.0244, tip: 0.172, hw: 0.0073, h: 0.0158, base: 0.122, yaw: -0.07 },
  { name: 'toe5', x: 0.0392, tip: 0.161, hw: 0.007, h: 0.015, base: 0.112, yaw: -0.12 },
];
function toeGeo({ tip, base, hw, h }) {
  const L = tip - base;
  const rows = [
    { at: 0, w: hw * 0.92, top: h * 0.92 },
    { at: L * 0.55, w: hw * 0.93, top: h * 0.9 },
    { at: L - hw * 1.05, w: hw, top: h * 0.94 },
    { at: L - hw * 0.5, w: hw * 0.92, top: h * 0.86 },
  ].map((r) => ({ ...r, bot: 0, n: 2.3 }));
  return zLoft(rows, { back: { at: -0.004, h: h / 2 }, front: { at: L, h: h * 0.42 }, seg: 20, step: 0.0024 });
}

// Ink cannot come from a shell where skin meets the rubber (that edge is not a silhouette), so a dark footprint lies on the
// sole just wider than the skin: the skin covers its middle and only a thin contact line shows.
const EDGE = 0.0015;
function footprintGeo() {
  const zs = ROWS.map((r) => r.at), W = new Curve1D(zs, ROWS.map((r) => r.w)), WI = new Curve1D(zs, ROWS.map((r) => r.wi));
  const T = new Curve1D(zs, ROWS.map((r) => r.top));
  // Width of the skin's ring where it crosses the rubber, against its full width.
  const contact = (z) => { const v = 1 - (2 * SINK) / (T.at(z) - soleTop(z) + SINK); return (1 - Math.abs(v) ** 2.5) ** 0.4; };
  const z0 = -0.0665 - EDGE, z1 = 0.15, pos = [], idx = [], R = 90;
  for (let i = 0; i <= R; i++) {
    const z = z0 + ((z1 - z0) * i) / R, end = Math.sqrt(Math.max(0, 1 - Math.max(0, (-0.05 - z) / (-0.05 - z0)) ** 2));
    const c = Math.max(z, -0.0625), y = soleTop(z) + 0.0006;
    const k = contact(c);
    pos.push(-(WI.at(c) * k + EDGE) * end, y, z, (W.at(c) * k + EDGE) * end, y, z);
    if (i < R) { const a = i * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  }
  return plate(pos, idx);
}
function toePrintGeo({ x, base, tip, hw, yaw }) {
  const c = tip - hw * 1.1, pos = [x + Math.sin(yaw) * 0, 0, 0], idx = [], cx = Math.cos(yaw), sx = Math.sin(yaw), N = 28, r = hw + EDGE;
  const L = (c - base) + r * 1.1, rim = [];
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2, lx = Math.cos(a) * r, lz = Math.sin(a) > 0 ? (c - base) + Math.sin(a) * r * 1.1 : Math.sin(a) * r;
    rim.push([x + lx * cx + lz * sx, base + lz * cx - lx * sx]);
  }
  pos.length = 0;
  pos.push(x + sx * L / 2, soleTop(base + L / 2) + 0.0006, base + cx * L / 2);
  for (const [px, pz] of rim) pos.push(px, soleTop(pz) + 0.0006, pz);
  for (let i = 0; i < N; i++) idx.push(0, 1 + ((i + 1) % N), 1 + i);
  return plate(pos, idx);
}
function plate(pos, idx) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  if (g.attributes.normal.getY(0) < 0) { flipWinding(g); g.computeVertexNormals(); }
  return g;
}

function stroke(parent, name, pts, r) {
  const m = new THREE.Mesh(taperStroke(pts, r, { tubular: 16, radial: 4 }), LINE_MAT);
  m.name = name;
  parent.add(m);
}

export function buildFootL() {
  const aim = new THREE.Group();
  aim.name = 'footAimL';
  aim.rotation.y = TURN_OUT; // +Z toward +X: the left toes turn outward
  const roll = new THREE.Group();
  roll.name = 'footRollL';
  aim.add(roll);

  const skin = inkedMesh(skinGeo(), 'footSkinL', SKIN(), SKIN_INK);
  roll.add(skin);

  const toes = new THREE.Group();
  toes.name = 'toesL';
  toes.position.set(0, BALL.y, BALL.z);
  roll.add(toes);
  for (const t of TOES) {
    const m = inkedMesh(toeGeo(t), t.name + 'L', TOE_SKIN(), TOE_INK);
    m.position.set(t.x, soleTop(t.base) - TOE_SINK - BALL.y, t.base - BALL.z);
    m.rotation.y = t.yaw;
    toes.add(m);
  }
  // Everything below is authored in foot coordinates; this group puts it into the toes' frame.
  const toeLines = new THREE.Group();
  toeLines.name = 'toeLinesL';
  toeLines.position.set(0, -BALL.y, -BALL.z);
  toes.add(toeLines);
  for (const t of TOES) { const m = new THREE.Mesh(toePrintGeo(t), CONTACT_MAT); m.name = t.name + 'PrintL'; toeLines.add(m); }
  // Grooves between the small toes: they run back over the forefoot past the web.
  for (let i = 1; i < TOES.length - 1; i++) {
    const a = TOES[i], b = TOES[i + 1], x = (a.x + a.hw + b.x - b.hw) / 2, z1 = b.tip - 0.012, z0 = b.base + 0.019;
    const y = soleTop(z1) + b.h * 0.8;
    stroke(toeLines, 'toeGrooveL', [[x + 0.0012, y + 0.004, z0], [x + 0.0005, y + 0.002, (z0 + z1) / 2], [x, y - 0.002, z1]], 0.0008);
  }
  // Nails: one small arc per toe, nothing else.
  for (const t of TOES) {
    const nz = t.tip - t.hw * 1.0, off = Math.sin(t.yaw) * (nz - t.base), y0 = soleTop(t.base) - TOE_SINK;
    const surf = (u) => y0 + 0.465 * t.h * (1 + (1 - Math.abs(u) ** 2.3) ** 0.435) + 0.0003; // top of the toe's ring
    const pts = [-0.62, -0.3, 0, 0.3, 0.62].map((u) => [t.x + off + u * t.hw, surf(u), nz + 0.0022 * (Math.abs(u) / 0.62) ** 2 - 0.0008]);
    stroke(toeLines, t.name + 'NailL', pts, t.name === 'bigToe' ? 0.0006 : 0.00046);
  }

  const print = new THREE.Mesh(footprintGeo(), CONTACT_MAT);
  print.name = 'footPrintL';
  roll.add(print);

  const { slipper, post } = buildSlipperL(skin);
  roll.add(slipper);
  post.position.set(0, -BALL.y, -BALL.z);
  toes.add(post);
  return aim;
}

// ---------- pose ----------
const X = new THREE.Vector3(1, 0, 0);
const REST = new WeakMap(); // geometry -> rest arrays. Not userData: geometry.clone shares that object between L and R.

function bend(geo, toe, lag) {
  let r = REST.get(geo);
  if (!r) { r = { p: geo.attributes.position.array.slice(), n: geo.attributes.normal.array.slice(), key: '0,0' }; REST.set(geo, r); }
  const key = toe + ',' + lag;
  if (key === r.key) return;
  r.key = key;
  const P = geo.attributes.position.array, N = geo.attributes.normal.array;
  for (let i = 0; i < P.length; i += 3) {
    let y = r.p[i + 1], z = r.p[i + 2], ny = r.n[i + 1], nz = r.n[i + 2];
    const z0 = z;
    for (let k = 0; k < 2; k++) {
      const a = k === 0 ? -toe * sstep(BALL.z0, BALL.z1, z0) : -lag * LAG.max * (1 - sstep(LAG.z0, LAG.z1, z0));
      if (!a) continue;
      const py = k === 0 ? BALL.y : LAG.y, pz = k === 0 ? BALL.z : LAG.z, c = Math.cos(a), s = Math.sin(a);
      const dy = y - py, dz = z - pz;
      y = py + dy * c - dz * s; z = pz + dy * s + dz * c;
      const my = ny * c - nz * s; nz = ny * s + nz * c; ny = my;
    }
    P[i + 1] = y; P[i + 2] = z; N[i + 1] = ny; N[i + 2] = nz;
  }
  geo.attributes.position.needsUpdate = true;
  geo.attributes.normal.needsUpdate = true;
  geo.computeBoundingSphere(); // a hanging heel leaves the rest sphere; a stale one could cull the foot at the frame edge
}

/** Stateless, seek safe. foot = footL or footR Group (never written, so it stays free for the leg or IK).
 *  roll: radians about the ankle, + heel up / toes down (toe off), - toes up (heel strike).
 *  toe: radians at the ball, + toes bend up. lag: 0..1, the sole's heel hangs away from the foot; 0 at rest. */
export function setFootPose(foot, { roll = 0, toe = 0, lag = 0 } = {}) {
  const s = foot.name.endsWith('R') ? 'R' : 'L';
  const by = (n) => foot.getObjectByName(n + s);
  by('footRoll').quaternion.setFromAxisAngle(X, roll);
  by('toes').quaternion.setFromAxisAngle(X, -toe);
  bend(by('footSkin').geometry, toe, 0);
  bend(by('footPrint').geometry, toe, 0); // stays under the foot, so a hanging sole shows clean rubber
  bend(by('slipperStrap').geometry, toe, 0);
  bend(by('slipperSole').geometry, toe, lag);
  bend(by('slipperBase').geometry, toe, lag);
}

/** Height the ankle needs so the lowest point of the sole just touches the ground, and that point's z from the ankle.
 *  Pure maths on the pose: a walk calls it per frame to pin the foot. */
export function footAnkleHeight({ roll = 0, toe = 0, lag = 0 } = {}) {
  let low = Infinity, zAt = 0;
  for (const z0 of [-0.08, -0.05, 0.02, 0.1, BALL.z, 0.16, 0.21]) {
    let y = GROUND, z = z0;
    const turn = (a, py, pz) => { const c = Math.cos(a), s = Math.sin(a), dy = y - py, dz = z - pz; y = py + dy * c - dz * s; z = pz + dy * s + dz * c; };
    turn(-toe * sstep(BALL.z0, BALL.z1, z0), BALL.y, BALL.z);
    turn(-lag * LAG.max * (1 - sstep(LAG.z0, LAG.z1, z0)), LAG.y, LAG.z);
    turn(roll, 0, 0);
    if (y < low) { low = y; zAt = z; }
  }
  return { height: -low, contactZ: zAt };
}

// Debug: ?foot=flex|toeoff|heelstrike|swing|stride (foot/debug.js). Runs after buildBody has finished.
if (typeof location !== 'undefined' && new URLSearchParams(location.search).has('foot')) {
  queueMicrotask(() => import('./foot/debug.js').then((d) => d.applyFootDebug(setFootPose, footAnkleHeight)));
}
