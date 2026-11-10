// Overlap, keyed: hair clumps and the tee hem answer the body one drawing late. No simulation: each drawing reads the hips'
// rise or fall between the two drawings before it, so any frame can be asked for in any order.
import * as THREE from 'three';

const Y = new THREE.Vector3(0, 1, 0);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));

export function makeHairKeys(rig) {
  const joints = rig.hair.userData.springs.joints.map((j) => {
    const tip = j.bone.userData.tip.clone();
    const axis = new THREE.Vector3().crossVectors(tip, Y);
    const flat = axis.length() / tip.length(); // 1 = a clump lying level (swings most), 0 = one standing straight up
    const name = j.bone.name;
    const k = /^fringe|^bang/.test(name) ? 0.35 : /^top/.test(name) ? 0.8 : 1;
    return { bone: j.bone, axis: axis.normalize(), len: tip.length(), k: k * (0.35 + 0.65 * flat) };
  });
  const teeLift = rig.hero.getObjectByName('teeLift');
  const q = new THREE.Quaternion();
  return {
    /** fd: the drawing's frame (even). poseOf(i): cycle pose at shot frame i. */
    apply(fd, poseOf) {
      const a = poseOf(fd - 2).root.pos, b = poseOf(fd - 4).root.pos, c = poseOf(fd).root.pos;
      const vy = a.y - b.y; // one drawing late
      for (const j of joints) {
        const ang = clamp((-vy / j.len) * 0.9 * j.k, -0.16, 0.16);
        j.bone.quaternion.copy(q.setFromAxisAngle(j.axis, ang));
      }
      if (teeLift) { // the loose hem: still falling when the hips have turned upward, and trailing the side sway
        teeLift.scale.y = 1 + clamp(-vy * 9, -0.16, 0.16);
        teeLift.position.x = clamp(-(c.x - a.x) * 0.9, -0.012, 0.012);
      }
    },
  };
}
