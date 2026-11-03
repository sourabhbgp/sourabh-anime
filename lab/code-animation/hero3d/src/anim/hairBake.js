// Hair follow-through, baked. Springs need the previous frame, but a render may ask for any frame in any order, so the
// springs run once at load at a fixed step (two loops: the first only settles them) and each clump's rotation goes in a
// table. Playback reads the table by time. A clump at rest has no rotation, so the hair's look is untouched.
import * as THREE from 'three';
import { FPS, FRAMES, DUR, poseAt } from './clip.js';

const SUB = 4; // simulation steps per 24 fps frame
const DT = 1 / (FPS * SUB);

// Natural frequency in Hz, damping ratio, largest swing in degrees, gain, per clump family.
const FAMILY = [
  [/^fringe/, { hz: 2.6, damp: 0.34, max: 7, gain: 1 }],
  [/^side/, { hz: 2.2, damp: 0.3, max: 12, gain: 1.1 }],
  [/^back/, { hz: 2.2, damp: 0.32, max: 10, gain: 1 }],
  [/./, { hz: 2.4, damp: 0.3, max: 10, gain: 1.1 }], // spikes and the crown
];

const _t = new THREE.Vector3(), _r = new THREE.Vector3(), _d = new THREE.Vector3(), _u = new THREE.Vector3();
const ID = new THREE.Quaternion();

// Family gain and swing limit; and the tip may slide along the head but never sink toward it (no fringe in the face).
function limit(j, fam, headC) {
  const q = j.bone.quaternion;
  const ang = 2 * Math.acos(Math.min(1, Math.abs(q.w)));
  const maxA = THREE.MathUtils.degToRad(fam.max);
  const k = Math.min(fam.gain, ang > 1e-6 ? maxA / ang : 1);
  const out = new THREE.Quaternion().copy(ID).slerp(q, k);
  const tip0 = j.bone.userData.tip;
  _t.copy(tip0).applyQuaternion(out);
  _r.copy(j.bone.position).add(tip0).sub(headC).normalize(); // outward at the rest tip
  _d.subVectors(_t, tip0);
  const inward = _d.dot(_r);
  if (inward < 0) {
    _t.addScaledVector(_r, -inward);
    _u.copy(tip0).normalize();
    out.setFromUnitVectors(_u, _t.normalize());
  }
  return out;
}

export function bakeHair(rig) {
  const springs = rig.hair.userData.springs;
  const joints = springs.joints;
  const fam = joints.map((j) => FAMILY.find(([re]) => re.test(j.bone.name))[1]);
  // the spring's force is stiffness * dt metres per step on a tail of length len: pick it from the frequency we want
  joints.forEach((j, i) => {
    const w = 2 * Math.PI * fam[i].hz * DT; // rad per step
    j.s = { ...springs.settings, stiffness: (w * w * j.len) / DT, drag: Math.min(0.9, 2 * fam[i].damp * w) };
  });
  const headC = new THREE.Vector3(0, 0, -0.01); // hair space: the head centre

  rig.applyBody(poseAt(0, 0));
  rig.hero.updateMatrixWorld(true);
  springs.reset();

  const table = new Float32Array(FRAMES * joints.length * 4);
  const total = FRAMES * SUB;
  for (let pass = 0; pass < 2; pass++) {
    for (let s = 0; s < total; s++) {
      rig.applyBody(poseAt(s * DT, 0));
      rig.head.updateWorldMatrix(true, false);
      rig.head.children[0].updateMatrixWorld(true); // headLocal and below; hair.matrixWorld is what the joints read
      springs.update(DT);
      if (pass === 1 && s % SUB === 0) {
        const base = (s / SUB) * joints.length * 4;
        joints.forEach((j, i) => { limit(j, fam[i], headC).toArray(table, base + i * 4); });
      }
    }
  }
  joints.forEach((j) => { j.bone.quaternion.identity(); });

  const qa = new THREE.Quaternion(), qb = new THREE.Quaternion();
  return {
    joints,
    /** Sets every clump for time t (between frames it interpolates, so any t is valid). */
    apply(t) {
      const x = (((t % DUR) + DUR) % DUR) * FPS;
      const f0 = Math.floor(x) % FRAMES, f1 = (f0 + 1) % FRAMES, u = x - Math.floor(x);
      for (let i = 0; i < joints.length; i++) {
        qa.fromArray(table, (f0 * joints.length + i) * 4);
        if (u > 1e-4) qa.slerp(qb.fromArray(table, (f1 * joints.length + i) * 4), u);
        joints[i].bone.quaternion.copy(qa);
      }
    },
    /** Largest swing of each family in degrees, for the notes. */
    stats() {
      const out = {};
      for (let f = 0; f < FRAMES; f++) joints.forEach((j, i) => {
        qa.fromArray(table, (f * joints.length + i) * 4);
        const a = THREE.MathUtils.radToDeg(2 * Math.acos(Math.min(1, Math.abs(qa.w))));
        const k = j.bone.name.split('_')[0];
        out[k] = +Math.max(out[k] || 0, a).toFixed(2);
      });
      return out;
    },
  };
}
