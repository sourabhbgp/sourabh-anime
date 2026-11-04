// Two-bone leg IK from ankle targets, pure maths in pelvis space, every frame from the rest pose: no state, seek safe.
// Writes hipL/R (the leg helpers read it), shinL/R, footL/R (level in the world) and setFootPose. Never touches the helpers.
import * as THREE from 'three';
import { setFootPose } from '../parts/body/foot.js';

const X = new THREE.Vector3(1, 0, 0), Z = new THREE.Vector3(0, 0, 1);
const REACH = 0.999;

export function buildLegRig(hero) {
  const by = (n) => hero.getObjectByName(n);
  const pelvis = by('pelvis');
  hero.updateMatrixWorld(true);
  const inv = pelvis.matrixWorld.clone().invert();
  const P = (o) => new THREE.Vector3().setFromMatrixPosition(o.matrixWorld).applyMatrix4(inv);
  const wq = (o) => o.getWorldQuaternion(new THREE.Quaternion());
  const pq0 = wq(pelvis).invert();
  const sides = {};
  for (const k of ['L', 'R']) {
    const hip = by('hip' + k), thigh = by('thigh' + k), shin = by('shin' + k), foot = by('foot' + k);
    if (shin.parent !== thigh || foot.parent !== shin || thigh.parent !== hip) throw new Error('leg chain changed');
    const H = P(thigh), Kn = P(shin), A = P(foot);
    sides[k] = {
      hip, thigh, shin, foot, H, a: H.distanceTo(Kn), b: Kn.distanceTo(A), restU: Kn.clone().sub(H).normalize(), restF: A.clone().sub(Kn).normalize(),
      thigh0: thigh.quaternion.clone(), shin0: shin.quaternion.clone(), foot0: foot.quaternion.clone(),
      footRest: pq0.clone().multiply(wq(foot)), // foot attitude in pelvis space at rest
    };
  }
  const q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), q3 = new THREE.Quaternion(), v = new THREE.Vector3();
  const T = new THREE.Vector3(), dir = new THREE.Vector3(), perp = new THREE.Vector3(), U = new THREE.Vector3(), F = new THREE.Vector3(), n = new THREE.Vector3(), h = new THREE.Vector3();
  const qPel = new THREE.Quaternion(), qPelInv = new THREE.Quaternion();

  /** legs: {L: {ankle: Vector3 world, roll, toe, lag}, R: ...}. pelvis must already hold this frame's position and quaternion. */
  function apply(legs) {
    qPel.copy(pelvis.quaternion); qPelInv.copy(qPel).invert();
    for (const k of ['L', 'R']) {
      const s = sides[k], l = legs[k];
      T.copy(l.ankle).sub(pelvis.position).applyQuaternion(qPelInv).sub(s.H); // hip to ankle, pelvis space
      const want = T.length(), d = Math.min(want, REACH * (s.a + s.b));
      dir.copy(T).normalize();
      // the knee bends forward of the hip-ankle line
      perp.copy(Z).addScaledVector(dir, -Z.dot(dir)).normalize();
      const cosA = (s.a * s.a + d * d - s.b * s.b) / (2 * s.a * d), sinA = Math.sqrt(Math.max(0, 1 - cosA * cosA));
      U.copy(dir).multiplyScalar(cosA).addScaledVector(perp, sinA); // thigh direction
      F.copy(dir).multiplyScalar(d).addScaledVector(U, -s.a).normalize(); // shin direction
      // hip: thigh onto U, then twist about U so the knee hinge (rest X) lies across the leg plane
      q1.setFromUnitVectors(s.restU, U);
      n.crossVectors(perp, dir).normalize(); if (n.x < 0) n.negate();
      h.copy(X).applyQuaternion(q1); h.addScaledVector(U, -h.dot(U)).normalize();
      n.addScaledVector(U, -n.dot(U)).normalize();
      q2.setFromUnitVectors(h, n);
      s.hip.quaternion.copy(q2).multiply(q1);
      // shin: from where the turned rest shin points onto F, as a rotation in the thigh's frame
      v.copy(s.restF).applyQuaternion(s.hip.quaternion);
      q3.setFromUnitVectors(v, F);
      q1.copy(s.hip.quaternion).multiply(s.thigh0); // thigh attitude in pelvis space
      s.shin.quaternion.copy(q1).invert().multiply(q3).multiply(q1).multiply(s.shin0);
      // foot: stays level with the world, however the leg turns
      q2.copy(q1).multiply(s.shin.quaternion); // shin attitude in pelvis space
      s.foot.quaternion.copy(q2).invert().multiply(qPelInv).multiply(s.footRest);
      setFootPose(s.foot, l);
    }
  }
  return { apply };
}
