// Plain white canvas shoe for the LEFT foot. Frame: origin at the ankle, world-aligned (+Z toes, +Y up).
// Ground is at y = -0.08 (ankle height 0.08).
import * as THREE from 'three';
import { inked, flat } from '../../toon.js';
import { COLORS, LINE } from '../../spec.js';
import { loft, smoothLoft, strokeGeo } from './geo.js';

// Profile along the foot: at = Z, w = half width (outer side +X), wi = inner half width, top, bot = heights.
const UPPER = [
  { at: -0.066, w: 0.024, wi: 0.024, top: 0.004, bot: -0.052 },
  { at: -0.058, w: 0.035, wi: 0.034, top: 0.02, bot: -0.057 },
  { at: -0.036, w: 0.041, wi: 0.04, top: 0.026, bot: -0.058 },
  { at: -0.006, w: 0.044, wi: 0.043, top: 0.02, bot: -0.058 },
  { at: 0.03, w: 0.046, wi: 0.045, top: 0.002, bot: -0.058 },
  { at: 0.07, w: 0.047, wi: 0.046, top: -0.017, bot: -0.058 },
  { at: 0.11, w: 0.046, wi: 0.046, top: -0.029, bot: -0.058 },
  { at: 0.145, w: 0.042, wi: 0.044, top: -0.035, bot: -0.058 },
  { at: 0.168, w: 0.035, wi: 0.038, top: -0.039, bot: -0.058 },
  { at: 0.183, w: 0.022, wi: 0.026, top: -0.043, bot: -0.057 },
];

function shoeLoft(rows, { n = 2.6, poleBack, poleFront, xShift = (at) => 0 }) {
  // Build along Y (= foot length), then rotate so Y -> +Z. Pre-rotation z maps to -y (down).
  const rings = [];
  const cy = (r) => (r.top + r.bot) / 2;
  rings.push({ y: poleBack.at, pole: true, x: 0, z: -poleBack.h });
  for (const r of rows) {
    const h = (r.top - r.bot) / 2;
    rings.push({ y: r.at, rx: r.w, rx2: r.wi, rz: h, rz2: h, n, x: xShift(r.at), z: -cy(r) });
  }
  rings.push({ y: poleFront.at, pole: true, x: xShift(poleFront.at), z: -poleFront.h });
  const g = smoothLoft(rings, { seg: 36, step: 0.005 });
  g.rotateX(Math.PI / 2);
  g.computeVertexNormals();
  return g;
}

const toeIn = (at) => (at > 0.06 ? -(at - 0.06) * 0.06 : 0); // toe box drifts toward the big toe (-X)

export function topAt(at) {
  for (let i = 0; i < UPPER.length - 1; i++) {
    const a = UPPER[i], b = UPPER[i + 1];
    if (at >= a.at && at <= b.at) { const t = (at - a.at) / (b.at - a.at); return a.top + (b.top - a.top) * t; }
  }
  return UPPER[UPPER.length - 1].top;
}

export function buildShoeL() {
  const g = new THREE.Group();
  g.name = 'shoeL';
  const upper = inked(shoeLoft(UPPER, { n: 2.4, poleBack: { at: -0.069, h: -0.024 }, poleFront: { at: 0.189, h: -0.05 }, xShift: toeIn }), COLORS.shoe, LINE.body * 0.8, { threshold: -0.66 });
  upper.name = 'shoeUpperL';
  g.add(upper);

  const SOLE = UPPER.map((r) => ({ at: r.at, w: r.w + 0.005, wi: r.wi + 0.005, top: -0.054, bot: -0.08 }));
  SOLE[0] = { ...SOLE[0], w: 0.03, wi: 0.03 };
  const sole = inked(shoeLoft(SOLE, { n: 5, poleBack: { at: -0.073, h: -0.067 }, poleFront: { at: 0.195, h: -0.067 }, xShift: toeIn }), COLORS.sole, LINE.body * 0.8, { threshold: -0.45 });
  sole.name = 'shoeSoleL';
  g.add(sole);

  // Heel pull tab: a small rounded strip up the back so the heel never reads as a block.
  const tab = inked(smoothLoft([
    { y: -0.036, pole: true },
    { y: -0.03, rx: 0.0085, rz: 0.004 },
    { y: 0.004, rx: 0.0095, rz: 0.0042 },
    { y: 0.016, rx: 0.0085, rz: 0.0038 },
    { y: 0.021, pole: true },
  ], { seg: 16, step: 0.004 }), COLORS.shoe, LINE.detail, { threshold: -0.66 });
  tab.position.set(0, 0, -0.0645);
  tab.rotation.x = -0.12;
  tab.name = 'shoeHeelTabL';
  g.add(tab);

  // Ink details: collar opening, laces, toe-cap seam.
  const ink = flat(COLORS.line);
  const lines = [];
  // Collar: ellipse around the ankle opening on the upper.
  const col = [];
  for (let i = 0; i <= 24; i++) {
    const t = (i / 24) * Math.PI * 2;
    const z = -0.018 + Math.sin(t) * 0.036;
    const x = Math.cos(t) * 0.035;
    col.push([x, topAt(z) + 0.0015, z]);
  }
  lines.push(strokeGeo(col, 0.0016));
  // Laces: short cross strokes over the instep.
  for (const z of [0.03, 0.05, 0.07, 0.09]) {
    const y = topAt(z) + 0.0025;
    lines.push(strokeGeo([[-0.017, y - 0.003, z], [0, y, z + 0.002], [0.017, y - 0.003, z]], 0.0014));
  }
  // Lace edges (eyelet rows).
  for (const sx of [-1, 1]) {
    lines.push(strokeGeo([0.022, 0.05, 0.08, 0.104].map((z) => [sx * 0.021, topAt(z) - 0.0005, z]), 0.0012));
  }
  // Toe cap seam: an arc across the top of the toe box only.
  const toe = [];
  for (let i = 0; i <= 10; i++) {
    const t = -1.1 + (i / 10) * 2.2;
    const x = Math.sin(t) * 0.036 + toeIn(0.15);
    const z = 0.128 + Math.cos(t) * 0.026;
    toe.push([x, topAt(z) + 0.0012 - 0.004 * Math.sin(t) ** 2, z]);
  }
  lines.push(strokeGeo(toe, 0.0012));
  for (const geo of lines) { const m = new THREE.Mesh(geo, ink); m.name = 'shoeInkL'; g.add(m); }
  return g;
}
