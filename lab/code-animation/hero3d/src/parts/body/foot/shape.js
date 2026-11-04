// Shared numbers and helpers for the bare foot and the slipper. Frame (LEFT foot): origin at the ankle, +Z toes, +Y up,
// +X outer side, -X inner side (big toe). Ground at y = -0.08 (ankle height). The right foot is mirrored by mirrorTree.
import * as THREE from 'three';
import { outlineUniforms, outlineVertexCommon, outlineVertexOffset } from '../../../toon.js';
import { Curve1D, smoothLoft } from '../geo.js';

export const GROUND = -0.08;
const SOLE_T = new Curve1D([-0.08, 0.0, 0.12, 0.21], [0.0195, 0.0185, 0.016, 0.0145]); // thicker at the heel
export const soleTop = (z) => GROUND + SOLE_T.at(z);

// Toe bend: everything in front of z1 turns rigidly about the ball; z0..z1 is the soft zone.
export const BALL = { y: soleTop(0.122), z: 0.122, z0: 0.1, z1: 0.143 };
// Slipper lag: the sole behind the strap plugs hangs away from the heel. max is the angle at lag = 1.
export const LAG = { y: soleTop(0.025), z: 0.025, z0: -0.015, z1: 0.045, max: 0.26 };

export const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

/** Loft along +Z. rows: { at, w (outer half width), wi (inner), top, bot, x?, n? }. back/front: { at, h } rounded end caps. */
export function zLoft(rows, { back, front, seg = 40, step = 0.003 }) {
  const st = rows.map((r) => {
    const h = (r.top - r.bot) / 2;
    return { y: r.at, rx: r.w, rx2: r.wi ?? r.w, rz: h, rz2: h, x: r.x ?? 0, z: -(r.top + r.bot) / 2, n: r.n ?? 2.4 };
  });
  const a = rows[0], b = rows[rows.length - 1];
  st.push({ y: back.at, pole: true, x: a.x ?? 0, z: -back.h });
  st.push({ y: front.at, pole: true, x: b.x ?? 0, z: -front.h });
  const g = smoothLoft(st, { seg, step });
  g.rotateX(Math.PI / 2); // loft Y -> +Z, loft z -> -Y
  g.computeVertexNormals();
  return g;
}

/** Per-vertex ink weight (0 hides the line there). fn(x, y, z) -> 0..1. Survives mirrorX. */
export function setInk(g, fn = () => 1) {
  const p = g.attributes.position, a = new Float32Array(p.count);
  for (let i = 0; i < p.count; i++) a[i] = fn(p.getX(i), p.getY(i), p.getZ(i));
  g.setAttribute('aInk', new THREE.BufferAttribute(a, 1));
  return g;
}

// Shared ink shell, with the weight attribute above and almost no underside boost (as on the hands).
const mats = new Map();
export function inkMat(width, color) {
  const key = width + ':' + color;
  if (mats.has(key)) return mats.get(key);
  const m = new THREE.MeshBasicMaterial({ color, side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, outlineUniforms, { uThick: { value: width }, uInkUnder: { value: 0.12 } });
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nuniform float uThick;\nattribute float aInk;' + outlineVertexCommon)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n' + outlineVertexOffset('uThick * aInk'));
  };
  m.customProgramCacheKey = () => 'footInk';
  mats.set(key, m);
  return m;
}

/** Toon mesh + ink shell. Adds a full-weight aInk if the geometry has none. */
export function inkedMesh(geo, name, material, ink) {
  if (!geo.attributes.aInk) setInk(geo);
  const m = new THREE.Mesh(geo, material);
  m.name = name;
  const s = new THREE.Mesh(geo, ink);
  s.name = name + ':outline';
  s.renderOrder = -1;
  m.add(s);
  return m;
}
