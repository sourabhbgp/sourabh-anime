// Relaxed, loosely curled LEFT hand (character's left). The right hand is a mirror (see body.js).
// Hand group frame: origin at the wrist, -Y along the forearm, palm faces -X (toward the thigh), thumb toward +Z.
import * as THREE from 'three';
import { inked } from '../../toon.js';
import { COLORS } from '../../spec.js';
import { loft, smoothLoft, blob, bumpGeo } from './geo.js';

const LW = 0.0028; // hand ink: between detail and body

// One finger segment: a soft capsule along -Y with round hidden caps at both ends (bend-safe).
function phalanx(len, r, tip = false, pad = 1.08, knuckle = 0) {
  const ry = r * 0.86; // thickness (palm to back) is a little less than width
  const g = smoothLoft([
    { y: r * 0.72, pole: true },
    { y: r * 0.45, rx: ry * 0.78, rz: r * 0.78 },
    { y: 0, rx: ry, rx2: ry * pad, rz: r },
    { y: -len * 0.5, rx: ry * 0.94, rx2: ry * pad * 1.02, rz: r * 0.95 },
    { y: -len, rx: ry * 0.9, rx2: ry * pad * 0.98, rz: r * (tip ? 0.86 : 0.9) },
    { y: -len - r * (tip ? 0.5 : 0.45), rx: ry * 0.62, rz: r * 0.62 },
    { y: -len - r * (tip ? 0.82 : 0.72), pole: true },
  ], { seg: 16 });
  return knuckle ? bumpGeo(g, [{ a: [ry * 0.95, -r * 0.1, 0], w: r * 0.75, amp: knuckle }]) : g;
}

function seg(name, parent, geo, at, q) {
  const g = new THREE.Group();
  g.name = name;
  g.position.set(...at);
  if (q) g.quaternion.copy(q);
  parent.add(g);
  const m = inked(geo, COLORS.skin, LW);
  m.name = name + ':mesh';
  g.add(m);
  return g;
}

const eul = (x, y, z) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z, 'XYZ'));

// Fingers: base on the knuckle line, lengths of the 3 bones, radius, spread (about X), curl per joint (about Z).
// Curl toward the palm = rotate -Y toward -X = negative Z rotation.
const FINGERS = [
  { n: 'index', at: [-0.001, -0.086, 0.0235], len: [0.038, 0.023, 0.019], r: 0.0086, spread: -0.07, curl: [0.22, 0.42, 0.3] },
  { n: 'middle', at: [-0.001, -0.09, 0.0078], len: [0.042, 0.026, 0.02], r: 0.009, spread: 0.0, curl: [0.3, 0.52, 0.34] },
  { n: 'ring', at: [-0.001, -0.087, -0.0078], len: [0.039, 0.024, 0.019], r: 0.0085, spread: 0.06, curl: [0.38, 0.58, 0.36] },
  { n: 'pinky', at: [0.0, -0.08, -0.0225], len: [0.03, 0.019, 0.016], r: 0.0074, spread: 0.13, curl: [0.46, 0.62, 0.38] },
];

export function buildHandL() {
  const hand = new THREE.Group();
  hand.name = 'handL';

  // Wrist cap (hidden round joint) + palm.
  const wrist = inked(blob(0.0175, 0.02, 0.023), COLORS.skin, LW);
  wrist.name = 'wristCapL';
  hand.add(wrist);

  const palm = inked(bumpGeo(smoothLoft([
    { y: 0.02, pole: true },
    { y: 0.012, rx: 0.014, rz: 0.021 },
    { y: -0.01, rx: 0.0145, rx2: 0.0155, rz: 0.024, rz2: 0.023 },
    { y: -0.04, rx: 0.0135, rx2: 0.0165, rz: 0.03, rz2: 0.029 },
    { y: -0.068, rx: 0.0125, rx2: 0.0145, rz: 0.033, rz2: 0.031, n: 2.3 },
    { y: -0.086, rx: 0.0118, rx2: 0.012, rz: 0.033, rz2: 0.03, n: 2.4, z: 0.001 },
    { y: -0.094, rx: 0.0085, rx2: 0.0085, rz: 0.026, rz2: 0.024, z: 0.001 },
    { y: -0.097, pole: true, z: 0.001 },
  ], { seg: 32 }), [
    // Knuckles on the back of the hand (+X), one per finger, and the tendon ridge toward the middle knuckle.
    ...FINGERS.map((f) => ({ a: [0.011, f.at[1] + 0.002, f.at[2]], w: 0.0062, amp: 0.0022 })),
    { a: [0.013, -0.03, 0.004], b: [0.012, -0.08, 0.007], w: 0.005, amp: 0.0008 },
  ]), COLORS.skin, LW);
  palm.name = 'palmL';
  // Palm cups a little toward the thigh.
  hand.add(palm);

  for (const f of FINGERS) {
    let parent = seg(`${f.n}1L`, hand, phalanx(f.len[0], f.r), f.at, eul(f.spread, 0, -f.curl[0]));
    parent = seg(`${f.n}2L`, parent, phalanx(f.len[1], f.r * 0.93, false, 1.08, f.r * 0.14), [0, -f.len[0], 0], eul(0, 0, -f.curl[1]));
    seg(`${f.n}3L`, parent, phalanx(f.len[2], f.r * 0.86, true), [0, -f.len[1], 0], eul(0, 0, -f.curl[2]));
  }

  // Thumb: fleshy metacarpal (thenar) from the palm-front near the wrist, pointing down-forward,
  // two phalanges curling back toward the index finger.
  const dir = new THREE.Vector3(-0.34, -0.88, 0.3).normalize();
  const qT = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, -1, 0), dir);
  const met = seg('thumb1L', hand, smoothLoft([
    { y: 0.012, pole: true },
    { y: 0.0, rx: 0.012, rx2: 0.015, rz: 0.013 },
    { y: -0.02, rx: 0.0115, rx2: 0.015, rz: 0.0125 },
    { y: -0.038, rx: 0.0095, rx2: 0.011, rz: 0.0105 },
    { y: -0.046, rx: 0.007, rz: 0.008 },
    { y: -0.05, pole: true },
  ], { seg: 18 }), [-0.004, -0.018, 0.016], qT);
  const t2 = seg('thumb2L', met, phalanx(0.028, 0.0098), [0, -0.04, 0], eul(0.36, 0, -0.16));
  seg('thumb3L', t2, phalanx(0.024, 0.0094, true), [0, -0.028, 0], eul(0.4, 0, -0.1));

  return hand;
}
