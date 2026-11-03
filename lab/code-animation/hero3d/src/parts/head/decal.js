// OWNER: head (face structure) agent. Shared helpers for face features: canvas textures and decal patches that
// sit on the head surface. Feature agents (eyes, brows, nose, mouth) import these; ask before changing them.
import * as THREE from 'three';
import { ANCHORS, COLORS } from '../../spec.js';
import { sdfHead, gradient, rayHit } from './sdf.js';

export const HC = ANCHORS.headCenter;
/** World Y -> head-local Y (head-local origin = ANCHORS.headCenter). */
export const toLocalY = (y) => y - HC[1];
export const hex = (n) => '#' + n.toString(16).padStart(6, '0');
export const INK = hex(COLORS.line);
export const SKIN = hex(COLORS.skin[0]);
export const SKIN_SH = hex(COLORS.skin[1]);

export function makeCanvasTex(w, h) {
  const cv = document.createElement('canvas');
  cv.width = w; cv.height = h;
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  tex.generateMipmaps = true;
  tex.minFilter = THREE.LinearMipmapLinearFilter;
  return { cv, ctx: cv.getContext('2d'), tex };
}

/** A grid in the face's XY plane (head-local, centre cx, cy; size w x h metres), projected along -Z onto the head
 *  surface and lifted a hair along the normal. UV (0..1) spans the patch, v up. */
export function conformPatch(cx, cy, w, h, segX = 24, segY = 20, lift = 0.0007) {
  const geo = new THREE.PlaneGeometry(w, h, segX, segY);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = cx + pos.getX(i), y = cy + pos.getY(i);
    const hit = rayHit(sdfHead, [x, y, 0.25], [0, 0, -1], 0.5, 0.0015);
    if (!hit) { pos.setXYZ(i, x, y, 0); continue; }
    const n = gradient(sdfHead, ...hit);
    pos.setXYZ(i, hit[0] + n[0] * lift, hit[1] + n[1] * lift, hit[2] + n[2] * lift);
  }
  geo.computeVertexNormals();
  return geo;
}

/** A grid in the ZY plane at the side of the face (z0..z1, height h around cy), projected along -X (sign 1, the
 *  character's left side) or +X (sign -1) onto the head. UV u runs with Z (back -> front). Misses and hits on the
 *  wrong side are dropped. */
export function sidePatch(sign, cy, z0, z1, h, segZ = 26, segY = 22, lift = 0.0007) {
  const geo = new THREE.PlaneGeometry(z1 - z0, h, segZ, segY);
  const pos = geo.attributes.position;
  const miss = new Uint8Array(pos.count);
  for (let i = 0; i < pos.count; i++) {
    const z = (z0 + z1) / 2 + pos.getX(i), y = cy + pos.getY(i);
    const hit = rayHit(sdfHead, [sign * 0.25, y, z], [-sign, 0, 0], 0.5, 0.0015);
    if (!hit || sign * hit[0] < 0.012) { miss[i] = 1; pos.setXYZ(i, 0, y, 0); continue; }
    const n = gradient(sdfHead, ...hit);
    pos.setXYZ(i, hit[0] + n[0] * lift, hit[1] + n[1] * lift, hit[2] + n[2] * lift);
  }
  const idx = geo.index.array, keep = [];
  for (let t = 0; t < idx.length; t += 3) {
    if (!miss[idx[t]] && !miss[idx[t + 1]] && !miss[idx[t + 2]]) keep.push(idx[t], idx[t + 1], idx[t + 2]);
  }
  geo.setIndex(keep);
  geo.computeVertexNormals();
  return geo;
}

/** Transparent flat decal material; order = layer (higher draws on top). */
export function decalMaterial(tex, order) {
  return new THREE.MeshBasicMaterial({
    map: tex, transparent: true, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: -2 - order, polygonOffsetUnits: -2 - order,
  });
}

export function decal(name, geo, tex, order) {
  const m = new THREE.Mesh(geo, decalMaterial(tex, order));
  m.name = name;
  m.renderOrder = 10 + order;
  return m;
}

/** Smoothstep helper used by the per-camera updates. */
export const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
