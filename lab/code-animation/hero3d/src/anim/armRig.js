// Arms: writes the joint values the clip computes. Worked out once for a "left" arm; the right arm takes the mirror of the
// same result (mirrorTree builds it that way), so a pose is written once in own-arm space (+x away from the body).
// Writes shoulderL/R rotation (the tee and sleeve helpers follow it, see notes/body.md), forearm and hand rotation, fingers.
import * as THREE from 'three';
import { blendHandPoses } from '../parts/body/hand.js';

const V = () => new THREE.Vector3();
const XAX = new THREE.Vector3(1, 0, 0), YAX = new THREE.Vector3(0, 1, 0);

export function buildArmRig(hero) {
  const by = (n) => hero.getObjectByName(n);
  hero.updateMatrixWorld(true);
  const up0Inv = by('upperArmL').quaternion.clone().invert();
  const rest = new THREE.Vector3(0, -1, 0).applyQuaternion(by('upperArmL').quaternion);
  const DOWN = new THREE.Vector3(0, -1, 0);
  const sides = {
    L: { sh: by('shoulderL'), fo: by('forearmL'), ha: by('handL') },
    R: { sh: by('shoulderR'), fo: by('forearmR'), ha: by('handR') },
  };

  // A raised forearm turns its normals off the key light and the whole limb flips to the shadow tone, which reads as a
  // different arm. Bare arms stay lit in this clip.
  for (const n of ['forearmSkinL', 'forearmSkinR', 'upperArmSkinL', 'upperArmSkinR', 'elbowCapL', 'elbowCapR']) {
    const u = by(n)?.material?.userData?.uniforms;
    if (u) u.uThresh.value = -0.6;
  }

  const sh = new THREE.Quaternion(), fo = new THREE.Quaternion(), a = new THREE.Quaternion(), b = new THREE.Quaternion();
  function apply(arms) {
    for (const k of ['L', 'R']) {
      const p = arms[k], s = sides[k];
      sh.copy(p.Fu).multiply(up0Inv);
      fo.setFromAxisAngle(XAX, -p.theta).multiply(a.setFromAxisAngle(YAX, p.twist));
      if (p.swing) fo.premultiply(b.copy(p.Fu).invert().multiply(p.swing).multiply(p.Fu)); // chest-space swing about the elbow
      if (k === 'L') {
        s.sh.quaternion.copy(sh); s.fo.quaternion.copy(fo); s.ha.quaternion.copy(p.wrist);
      } else {
        const M = (d, q) => d.set(q.x, -q.y, -q.z, q.w);
        M(s.sh.quaternion, sh); M(s.fo.quaternion, fo); M(s.ha.quaternion, p.wrist);
      }
      blendHandPoses(s.ha, p.hand);
    }
  }
  const liftAngle = (k) => {
    const q = sides[k].sh.quaternion;
    return V().copy(rest).applyQuaternion(k === 'L' ? q : new THREE.Quaternion(q.x, -q.y, -q.z, q.w)).angleTo(DOWN);
  };
  return { apply, liftAngle };
}
