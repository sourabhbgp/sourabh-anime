// Finger pose presets for the LEFT hand. Data only: no state lives on the Groups, so mirrored right hands stay correct.
// Finger row: [spread, curl1, curl2, curl3]. spread is about the hand X axis (+ moves the finger toward the pinky side);
// curl is about the segment's local Z, stored positive here, applied negative (toward the palm).
// Thumb: dir = where the base bone points in the hand frame, roll = twist about the bone, flex = [thumb2, thumb3]
// about local X (+ bends across the palm, toward the fingers). thumbLast: the thumb lies over the fingers, so it blends in late.
import * as THREE from 'three';

export const FINGER_NAMES = ['index', 'middle', 'ring', 'pinky'];

export const HAND_POSES = {
  relaxed: {
    index: [-0.06, 0.24, 0.42, 0.3], middle: [0.0, 0.32, 0.52, 0.34], ring: [0.05, 0.4, 0.58, 0.36], pinky: [0.12, 0.48, 0.62, 0.38],
    thumb: { dir: [-0.3, -0.82, 0.48], roll: 0.0, flex: [0.34, 0.36] },
  },
  open: {
    index: [-0.17, 0.02, 0.04, 0.03], middle: [-0.03, 0.02, 0.04, 0.03], ring: [0.1, 0.02, 0.05, 0.03], pinky: [0.26, 0.03, 0.06, 0.04],
    thumb: { dir: [-0.22, -0.78, 0.58], roll: 0.0, flex: [-0.08, 0.14] },
  },
  fist: {
    thumbLast: true,
    index: [0.0, 1.22, 2.0, 1.2], middle: [0.0, 1.34, 1.95, 1.2], ring: [0.0, 1.46, 1.88, 1.2], pinky: [0.02, 1.58, 1.8, 1.2],
    thumb: { dir: [-0.58, -0.8, 0.16], roll: 0.0, flex: [0.72, 0.5] },
  },
  point: {
    thumbLast: true,
    index: [-0.04, 0.05, 0.08, 0.05], middle: [0.0, 1.34, 1.95, 1.2], ring: [0.0, 1.46, 1.88, 1.2], pinky: [0.02, 1.58, 1.8, 1.2],
    thumb: { dir: [-0.58, -0.8, 0.16], roll: 0.0, flex: [0.72, 0.5] },
  },
  thumbsUp: {
    index: [0.0, 1.22, 2.0, 1.2], middle: [0.0, 1.34, 1.95, 1.2], ring: [0.0, 1.46, 1.88, 1.2], pinky: [0.02, 1.58, 1.8, 1.2],
    thumb: { dir: [-0.5, -0.42, 0.76], roll: 0.0, flex: [-0.3, -0.45] },
  },
  grip: {
    index: [-0.05, 0.62, 0.62, 0.4], middle: [0.0, 0.72, 0.68, 0.42], ring: [0.04, 0.8, 0.72, 0.44], pinky: [0.1, 0.88, 0.76, 0.46],
    thumb: { dir: [-0.5, -0.66, 0.56], roll: 0.0, flex: [0.3, 0.3] },
  },
  holdCup: {
    index: [-0.08, 0.5, 0.62, 0.44], middle: [0.0, 0.54, 0.66, 0.46], ring: [0.06, 0.58, 0.68, 0.46], pinky: [0.14, 0.62, 0.7, 0.48],
    thumb: { dir: [-0.62, -0.62, 0.48], roll: 0.0, flex: [0.28, 0.32] },
  },
};

export const HAND_POSE_NAMES = Object.keys(HAND_POSES);

const DOWN = new THREE.Vector3(0, -1, 0);
const eul = (x, y, z) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z, 'XYZ'));

/** Local quaternions of every finger segment for one pose (left hand), keyed by segment name without the side letter. */
const cache = new Map();
export function poseQuats(name) {
  if (cache.has(name)) return cache.get(name);
  const p = HAND_POSES[name];
  if (!p) throw new Error(`unknown hand pose "${name}" (have ${HAND_POSE_NAMES.join(', ')})`);
  const out = {};
  for (const f of FINGER_NAMES) {
    const [s, c1, c2, c3] = p[f];
    out[f + '1'] = eul(s, 0, -c1);
    out[f + '2'] = eul(0, 0, -c2);
    out[f + '3'] = eul(0, 0, -c3);
  }
  const d = new THREE.Vector3(...p.thumb.dir).normalize();
  out.thumb1 = new THREE.Quaternion().setFromUnitVectors(DOWN, d).multiply(eul(0, p.thumb.roll, 0));
  out.thumb2 = eul(p.thumb.flex[0], 0, 0);
  out.thumb3 = eul(p.thumb.flex[1], 0, 0);
  cache.set(name, out);
  return out;
}
