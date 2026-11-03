// Hair sway: one spring bone per clump (root = clump pivot, tail = clump tip).
// Adapted from @pixiv/three-vrm, packages/three-vrm-springbone/src/VRMSpringBoneJoint.ts (update() and
// _collision()): https://github.com/pixiv/three-vrm  Licence: MIT, Copyright (c) 2019-present pixiv Inc.
// (itself a port of UniVRM's VRMSpringBone). Simplified: no center space, one sphere collider (the head).
// Phase 2 usage: after the head moves each frame, call hair.userData.springs.update(dt).
import * as THREE from 'three';

const _a = new THREE.Vector3(), _b = new THREE.Vector3(), _next = new THREE.Vector3(), _root = new THREE.Vector3();
const _m = new THREE.Matrix4(), _inv = new THREE.Matrix4(), _q = new THREE.Quaternion();

class Joint {
  constructor(pivot, s) {
    this.bone = pivot;
    this.s = s;
    this.restQuat = pivot.quaternion.clone();
    this.axis = pivot.userData.tip.clone().normalize(); // rest tail direction in pivot space
    this.len = pivot.userData.tip.length();
    pivot.updateMatrixWorld(true);
    this.cur = pivot.userData.tip.clone().applyMatrix4(pivot.matrixWorld);
    this.prev = this.cur.clone();
  }
  update(dt, colliders) {
    const { bone, s } = this;
    const parentW = bone.parent.matrixWorld;
    // rest tail direction in world space (what stiffness pulls toward)
    _m.compose(bone.position, this.restQuat, bone.scale).premultiply(parentW);
    const restDir = _a.copy(this.axis).transformDirection(_m);
    _root.setFromMatrixPosition(_m);
    // verlet: keep moving (with drag), pull back to rest, add gravity / wind
    _next.copy(this.cur)
      .add(_b.subVectors(this.cur, this.prev).multiplyScalar(1 - s.drag))
      .addScaledVector(restDir, s.stiffness * dt)
      .addScaledVector(s.gravityDir, s.gravity * dt);
    if (s.wind) _next.addScaledVector(s.wind, dt);
    // keep length
    _next.sub(_root).normalize().multiplyScalar(this.len * bone.parent.getWorldScale(_b).x).add(_root);
    // push out of colliders (spheres in world space)
    for (const c of colliders) {
      const d = _b.subVectors(_next, c.center);
      const pen = d.length() - (c.radius + s.hitRadius);
      if (pen < 0) {
        _next.addScaledVector(d.normalize(), -pen);
        _next.sub(_root).normalize().multiplyScalar(this.len).add(_root);
      }
    }
    this.prev.copy(this.cur);
    this.cur.copy(_next);
    // rotate the pivot so its tail points at the new tail
    const inv = _inv.copy(_m).invert();
    const local = _b.copy(_next).applyMatrix4(inv).normalize();
    _q.setFromUnitVectors(this.axis, local);
    bone.quaternion.copy(this.restQuat).multiply(_q);
    bone.updateMatrixWorld(true);
  }
  reset() {
    this.bone.quaternion.copy(this.restQuat);
    this.bone.updateMatrixWorld(true);
    this.cur.copy(this.bone.userData.tip).applyMatrix4(this.bone.matrixWorld);
    this.prev.copy(this.cur);
  }
}

/** pivots: clump Groups with userData.tip. Settings per UniVRM defaults, tuned for short stiff hair. */
export function makeSprings(pivots, settings = {}) {
  const s = {
    stiffness: 3.0, drag: 0.45, gravity: 0.0, gravityDir: new THREE.Vector3(0, -1, 0), hitRadius: 0.004, wind: null,
    ...settings,
  };
  const joints = pivots.map((p) => new Joint(p, s));
  return {
    settings: s,
    joints,
    colliders: [], // [{ center: Vector3 (world), radius }], e.g. the skull
    update(dt) { for (const j of joints) j.update(Math.min(dt, 1 / 30), this.colliders); },
    reset() { for (const j of joints) j.reset(); },
  };
}
