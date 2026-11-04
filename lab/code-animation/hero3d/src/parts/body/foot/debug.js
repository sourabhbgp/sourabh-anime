// ?foot=flex|toeoff|heelstrike|swing|stride. Flex bends the toes in place; the others pose the left leg (stride: both)
// with a small two-bone solve so the snapped foot stays on the shin and on the ground. Debug only, reads window.__heroBody.
import * as THREE from 'three';

export const FOOT_POSES = {
  flex: { roll: 0, toe: 0.7, lag: 0 },
  toeoff: { roll: 0.8, toe: 0.8, lag: 1 },
  heelstrike: { roll: -0.38, toe: 0, lag: 0 },
  swing: { roll: 0.5, toe: 0.05, lag: 1 },
};

const X = new THREE.Vector3(1, 0, 0);
const pos = (o) => new THREE.Vector3().setFromMatrixPosition(o.matrixWorld);
function turnWorld(o, ang) {
  const pq = new THREE.Quaternion(), wq = new THREE.Quaternion();
  o.parent.getWorldQuaternion(pq);
  o.getWorldQuaternion(wq);
  o.quaternion.copy(pq.invert().multiply(new THREE.Quaternion().setFromAxisAngle(X, ang)).multiply(wq));
  o.updateMatrixWorld(true);
}

function solveLeg(body, s, dz, y) {
  const thigh = body.getObjectByName('thigh' + s), shin = body.getObjectByName('shin' + s), foot = body.getObjectByName('foot' + s);
  body.updateMatrixWorld(true);
  const footQ = new THREE.Quaternion();
  foot.getWorldQuaternion(footQ);
  const hip = pos(thigh), knee = pos(shin), ankle = pos(foot);
  const a = hip.distanceTo(knee), b = knee.distanceTo(ankle);
  const T = ankle.clone().add(new THREE.Vector3(0, y - ankle.y, dz));
  const d = Math.min(a + b - 0.002, hip.distanceTo(T));
  const inner = Math.acos((a * a + d * d - b * b) / (2 * a * d)); // the knee goes forward of the hip-ankle line
  const swing = (p, q) => Math.atan2(q.z - p.z, p.y - q.y);
  turnWorld(thigh, -(swing(hip, T) + inner - swing(hip, knee)));
  body.updateMatrixWorld(true);
  const k2 = pos(shin);
  turnWorld(shin, -(swing(k2, T) - swing(k2, pos(foot))));
  const pq = new THREE.Quaternion();
  foot.parent.getWorldQuaternion(pq);
  foot.quaternion.copy(pq.invert().multiply(footQ)); // the ankle keeps its rest attitude; roll goes on top
}

export function applyFootDebug(setFootPose, ankleHeight) {
  const name = new URLSearchParams(location.search).get('foot'), body = window.__heroBody;
  const L = body.getObjectByName('footL'), R = body.getObjectByName('footR');
  if (new URLSearchParams(location.search).has('footonly')) {
    // The top view needs a clear line down to the feet: hide everything but them.
    const keep = new Set();
    for (const f of [L, R]) f.traverse((o) => keep.add(o));
    body.parent.traverse((o) => { if (o.isMesh && !keep.has(o)) o.visible = false; });
  }
  const put = (s, foot, p, dz, lift = 0) => { setFootPose(foot, p); solveLeg(body, s, dz, ankleHeight(p).height + lift); };
  if (name === 'flex') { setFootPose(L, FOOT_POSES.flex); setFootPose(R, FOOT_POSES.flex); }
  if (name === 'toeoff') put('L', L, FOOT_POSES.toeoff, -0.24);
  if (name === 'heelstrike') put('L', L, FOOT_POSES.heelstrike, 0.16);
  if (name === 'swing') put('L', L, FOOT_POSES.swing, -0.05, 0.1);
  if (name === 'stride') { put('L', L, FOOT_POSES.toeoff, -0.24); put('R', R, FOOT_POSES.heelstrike, 0.16); }
}
