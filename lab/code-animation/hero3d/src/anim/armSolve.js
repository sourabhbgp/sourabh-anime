// Turns a key pose (wrist target, elbow pole, palm direction) into joint values, once at load, in own-arm space
// (+x away from the body). The clip then animates JOINTS, not the wrist: each joint gets its own timing, so the upper arm
// starts, the elbow follows and the hand comes last, and a hand can never float up on its own.
import * as THREE from 'three';
import { ANCHORS } from '../spec.js';

const v3 = (a) => new THREE.Vector3(...a);
const S = v3(ANCHORS.shoulderL);
const LU = v3(ANCHORS.elbowL).distanceTo(S);
const LF = v3(ANCHORS.wristL).distanceTo(v3(ANCHORS.elbowL));
const frame = (X, Y, Z) => new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z));

/** w: wrist target, pole: where the elbow points, n: where the palm faces, f: where the fingers point (default: straight on
 *  from the forearm, a firm wrist). Returns upper arm frame Fu, elbow flex theta, forearm twist, wrist rotation (chest space). */
export function solvePose({ w, pole, n, f }) {
  const W = v3(w), P = v3(pole).normalize();
  const dW = W.clone().sub(S);
  const d = Math.min(dW.length(), (LU + LF) * 0.999);
  dW.normalize();
  const pp = P.clone().addScaledVector(dW, -P.dot(dW)).normalize();
  const cosA = (LU * LU + d * d - LF * LF) / (2 * LU * d);
  const dU = dW.clone().multiplyScalar(cosA).addScaledVector(pp, Math.sqrt(Math.max(0, 1 - cosA * cosA)));
  const dF = dW.clone().multiplyScalar(d).addScaledVector(dU, -LU).normalize();
  const Yu = dU.clone().negate();
  const Zu = pp.clone().negate().addScaledVector(dU, pp.dot(dU)).normalize();
  const X = new THREE.Vector3().crossVectors(Yu, Zu);
  const Fu = frame(X, Yu, Zu);
  const Yf = dF.clone().negate();
  const Ff = frame(X, Yf, new THREE.Vector3().crossVectors(X, Yf).normalize());
  const theta = Math.acos(Math.min(1, Math.max(-1, dU.dot(dF))));
  // hand frame: -Y to the fingers, -X palm, +Z thumb
  const Yh = (f ? v3(f).normalize() : dF.clone()).negate();
  const Xh = v3(n).negate();
  Xh.addScaledVector(Yh, -Xh.dot(Yh)).normalize();
  const H = frame(Xh, Yh, new THREE.Vector3().crossVectors(Xh, Yh));
  const rel = Ff.clone().invert().multiply(H);
  const tw = new THREE.Quaternion(0, rel.y, 0, rel.w).normalize();
  return { Fu, theta, twist: 2 * Math.atan2(tw.y, tw.w), wrist: tw.clone().invert().multiply(rel) };
}
