// Geometry helpers for the body: lofted rings with shared (smooth) normals so ink shells never crack.
//
// Adapted from: scottstts/Threejs-Awesome-Graphics-Agent-Skills (MIT License, Copyright (c) 2026 Scott Sun)
//   https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills
//   skills/threejs-procedural-geometry/examples/procedural-optimus-humanoid/source/optimus-humanoid-system.js
//   Reused: pchipSlopes + Curve1D (shape-preserving Hermite station curves), the station-loft idea
//   (dense rings sampled from interpolated stations) and the rounded cap (5 shrinking rings, cos^0.85).
//   Rewritten for indexed THREE.BufferGeometry, Y-axis stations, asymmetric superellipse rings.
import * as THREE from 'three';

function pchipSlopes(xs, ys) {
  const n = xs.length;
  if (n === 2) { const d = (ys[1] - ys[0]) / (xs[1] - xs[0]); return [d, d]; }
  const h = [], d = [];
  for (let i = 0; i < n - 1; i++) { h.push(xs[i + 1] - xs[i]); d.push((ys[i + 1] - ys[i]) / h[i]); }
  const m = new Array(n).fill(0);
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) m[i] = 0;
    else {
      const w1 = 2 * h[i] + h[i - 1], w2 = h[i] + 2 * h[i - 1];
      m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]);
    }
  }
  const end = (h0, h1, d0, d1) => {
    let m0 = ((2 * h0 + h1) * d0 - h0 * d1) / (h0 + h1);
    if (m0 * d0 <= 0) m0 = 0;
    else if (d0 * d1 <= 0 && Math.abs(m0) > Math.abs(3 * d0)) m0 = 3 * d0;
    return m0;
  };
  m[0] = end(h[0], h[1], d[0], d[1]);
  m[n - 1] = end(h[n - 2], h[n - 3], d[n - 2], d[n - 3]);
  return m;
}

/** Piecewise cubic Hermite (PCHIP: no overshoot) through samples. */
export class Curve1D {
  constructor(xs, ys) {
    const pr = xs.map((x, i) => [x, ys[i]]).sort((p, q) => p[0] - q[0]);
    this.xs = pr.map((p) => p[0]); this.ys = pr.map((p) => p[1]);
    this.m = this.xs.length < 2 ? [0] : pchipSlopes(this.xs, this.ys);
  }
  at(x) {
    const { xs, ys, m } = this, n = xs.length;
    if (n === 1) return ys[0];
    if (x <= xs[0]) return ys[0];
    if (x >= xs[n - 1]) return ys[n - 1];
    let lo = 0, hi = n - 1;
    while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (xs[mid] <= x) lo = mid; else hi = mid; }
    const h = xs[hi] - xs[lo], t = (x - xs[lo]) / h, t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * ys[lo] + (t3 - 2 * t2 + t) * h * m[lo] + (-2 * t3 + 3 * t2) * ys[hi] + (t3 - t2) * h * m[hi];
  }
}

/**
 * Smooth loft. Stations along Y are interpolated with PCHIP curves and resampled into dense rings;
 * a `pole` station at either end becomes a rounded cap reaching that Y. Same ring keys as loft().
 * opts.step: ring spacing in metres.
 */
export function smoothLoft(stations, { seg = 32, step = 0.006, minRings = 10, closed } = {}) {
  if (closed) throw new Error('smoothLoft sorts stations by Y and cannot close a band: use loft(..., { closed: true })');
  const body = stations.filter((s) => !s.pole).slice().sort((a, b) => a.y - b.y);
  const poles = stations.filter((s) => s.pole);
  const ys = body.map((s) => s.y);
  const keys = ['rx', 'rx2', 'rz', 'rz2', 'x', 'z', 'n'];
  const fill = (s, k) => s[k] ?? (k === 'rx2' ? s.rx : k === 'rz2' ? s.rz : k === 'n' ? 2 : 0);
  const C = {};
  for (const k of keys) C[k] = new Curve1D(ys, body.map((s) => fill(s, k)));
  // Per-ring functions (d, dy) blend linearly between neighbouring stations.
  const blendFn = (key, y) => {
    let i = 0;
    while (i < body.length - 2 && body[i + 1].y < y) i++;
    const a = body[i], b = body[Math.min(i + 1, body.length - 1)];
    if (!a[key] && !b[key]) return null;
    const t = b.y === a.y ? 0 : Math.min(1, Math.max(0, (y - a.y) / (b.y - a.y)));
    const fa = a[key] || (() => (key === 'd' ? 1 : 0)), fb = b[key] || (() => (key === 'd' ? 1 : 0));
    return (th) => fa(th) * (1 - t) + fb(th) * t;
  };
  const ringAt = (y, scale = 1, yOverride) => {
    const r = {};
    for (const k of keys) r[k] = C[k].at(y);
    r.rx *= scale; r.rx2 *= scale; r.rz *= scale; r.rz2 *= scale;
    r.y = yOverride ?? y;
    const d = blendFn('d', y), dy = blendFn('dy', y);
    if (d) r.d = d;
    if (dy) r.dy = dy;
    return r;
  };
  const y0 = ys[0], y1 = ys[ys.length - 1];
  const nR = Math.max(minRings, Math.ceil((y1 - y0) / step) + 1);
  const rings = [];
  for (let i = 0; i < nR; i++) rings.push(ringAt(y0 + ((y1 - y0) * i) / (nR - 1)));
  const capFor = (yEnd, pole, dir) => {
    const out = [];
    const depth = Math.abs(pole.y - yEnd);
    for (let i = 1; i <= 5; i++) {
      const f = i / 6;
      out.push(ringAt(yEnd, Math.cos((f * Math.PI) / 2) ** 0.85, yEnd + dir * Math.sin((f * Math.PI) / 2) * depth));
    }
    const last = ringAt(yEnd);
    out.push({ y: pole.y, pole: true, x: pole.x ?? last.x, z: pole.z ?? last.z });
    return out;
  };
  const bot = poles.find((p) => p.y < y0 + 1e-9);
  const top = poles.find((p) => p.y > y1 - 1e-9);
  const all = [...(bot ? capFor(y0, bot, -1).reverse() : []), ...rings, ...(top ? capFor(y1, top, 1) : [])];
  return loft(all, { seg });
}

/**
 * Loft through horizontal rings stacked along Y (any order; winding is fixed by a volume check).
 * ring: { y, rx, rz, rx2?, rz2?, x=0, z=0, n=2, d?:(th)=>radial scale, pole?:true }
 *   rx = half width toward +X, rx2 toward -X; rz toward +Z (front), rz2 toward -Z.
 *   n = superellipse exponent (2 ellipse, >2 boxier). pole = single closing vertex.
 * opts.closed: connect the last ring back to the first (bands, tori).
 */
export function loft(rings, { seg = 32, closed = false } = {}) {
  const pos = [];
  const starts = [];
  for (const r of rings) {
    starts.push(pos.length / 3);
    const x0 = r.x ?? 0, z0 = r.z ?? 0;
    if (r.pole) { pos.push(x0, r.y, z0); continue; }
    const p = 2 / (r.n ?? 2);
    for (let j = 0; j < seg; j++) {
      const th = (j / seg) * Math.PI * 2;
      const c = Math.cos(th), s = Math.sin(th);
      const ex = Math.sign(c) * Math.abs(c) ** p;
      const ez = Math.sign(s) * Math.abs(s) ** p;
      const rx = c >= 0 ? r.rx : (r.rx2 ?? r.rx);
      const rz = s >= 0 ? r.rz : (r.rz2 ?? r.rz);
      const k = r.d ? r.d(th) : 1;
      pos.push(x0 + rx * ex * k, r.y + (r.dy ? r.dy(th) : 0), z0 + rz * ez * k);
    }
  }
  const idx = [];
  const vi = (ri, j) => (rings[ri].pole ? starts[ri] : starts[ri] + (j % seg));
  const n = rings.length;
  const last = closed ? n : n - 1;
  for (let i = 0; i < last; i++) {
    const a = i, b = (i + 1) % n;
    for (let j = 0; j < seg; j++) {
      const a0 = vi(a, j), a1 = vi(a, j + 1), b0 = vi(b, j), b1 = vi(b, j + 1);
      if (a0 !== a1) idx.push(a0, a1, b0);
      if (b0 !== b1) idx.push(a1, b1, b0);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  fixWinding(g);
  g.computeVertexNormals();
  return g;
}

function signedVolume(g) {
  const p = g.attributes.position.array, ix = g.index.array;
  let v = 0;
  for (let i = 0; i < ix.length; i += 3) {
    const a = ix[i] * 3, b = ix[i + 1] * 3, c = ix[i + 2] * 3;
    v += p[a] * (p[b + 1] * p[c + 2] - p[b + 2] * p[c + 1])
      - p[a + 1] * (p[b] * p[c + 2] - p[b + 2] * p[c])
      + p[a + 2] * (p[b] * p[c + 1] - p[b + 1] * p[c]);
  }
  return v;
}

export function flipWinding(g) {
  const ix = g.index.array;
  for (let i = 0; i < ix.length; i += 3) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; }
  g.index.needsUpdate = true;
}

export function fixWinding(g) { if (signedVolume(g) < 0) flipWinding(g); }

/** Mirror a geometry across X (left to right side) keeping outward normals. */
export function mirrorX(g) {
  const m = g.clone();
  m.scale(-1, 1, 1);
  flipWinding(m);
  m.computeVertexNormals();
  return m;
}

/** Closed sweep of an elliptical cross-section along a closed path (collar band etc.).
 *  path(u) -> Vector3 for u in [0,1). cross section: radial half-size a (in the path plane, outward), b (vertical). */
export function sweepClosed(path, { seg = 64, ring = 12, a = 0.008, b = 0.012, center = new THREE.Vector3() } = {}) {
  const pos = [];
  const up = new THREE.Vector3(0, 1, 0);
  for (let i = 0; i < seg; i++) {
    const u = i / seg;
    const P = path(u);
    const out = P.clone().sub(center); out.y = 0; out.normalize();
    for (let j = 0; j < ring; j++) {
      const t = (j / ring) * Math.PI * 2;
      const q = P.clone().addScaledVector(out, Math.cos(t) * a).addScaledVector(up, Math.sin(t) * b);
      pos.push(q.x, q.y, q.z);
    }
  }
  const idx = [];
  for (let i = 0; i < seg; i++) for (let j = 0; j < ring; j++) {
    const i1 = (i + 1) % seg, j1 = (j + 1) % ring;
    const a0 = i * ring + j, a1 = i * ring + j1, b0 = i1 * ring + j, b1 = i1 * ring + j1;
    idx.push(a0, b0, a1, a1, b0, b1);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  fixWinding(g);
  g.computeVertexNormals();
  return g;
}

/** Smooth ellipsoid with indexed (shared) vertices. */
export function blob(rx, ry, rz, ws = 20, hs = 14) {
  const g = mergeSphere(new THREE.SphereGeometry(1, ws, hs));
  g.scale(rx, ry, rz);
  g.computeVertexNormals();
  return g;
}

function mergeSphere(g) {
  // SphereGeometry duplicates the seam and poles; weld so normals are shared.
  const p = g.attributes.position;
  const map = new Map(), pos = [], remap = [];
  for (let i = 0; i < p.count; i++) {
    const key = `${p.getX(i).toFixed(5)},${p.getY(i).toFixed(5)},${p.getZ(i).toFixed(5)}`;
    if (!map.has(key)) { map.set(key, pos.length / 3); pos.push(p.getX(i), p.getY(i), p.getZ(i)); }
    remap.push(map.get(key));
  }
  const idx = [];
  const ix = g.index.array;
  for (let i = 0; i < ix.length; i += 3) {
    const a = remap[ix[i]], b = remap[ix[i + 1]], c = remap[ix[i + 2]];
    if (a !== b && b !== c && a !== c) idx.push(a, b, c);
  }
  const m = new THREE.BufferGeometry();
  m.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  m.setIndex(idx);
  return m;
}

/** Thin ink stroke along points (fold lines, seams). Flat colour, no outline. */
export function strokeGeo(points, radius = 0.0016) {
  const curve = new THREE.CatmullRomCurve3(points.map((p) => new THREE.Vector3(...p)));
  return new THREE.TubeGeometry(curve, Math.max(8, points.length * 6), radius, 5, false);
}

/** Push vertices along their normals by soft ridges/bumps (cloth folds, knuckles), then re-smooth normals.
 *  bumps: [{ a:[x,y,z], b?:[x,y,z], w, amp, taper? }]: distance to point a or to segment a-b, gaussian falloff. */
export function bumpGeo(g, bumps) {
  g.computeVertexNormals();
  const p = g.attributes.position, n = g.attributes.normal;
  const v = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3(), Q = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    let off = 0;
    for (const k of bumps) {
      A.set(...k.a);
      if (k.b) {
        B.set(...k.b);
        const ab = B.clone().sub(A);
        const t = Math.max(0, Math.min(1, v.clone().sub(A).dot(ab) / ab.lengthSq()));
        Q.copy(A).addScaledVector(ab, t);
        const taper = k.taper ? Math.sin(Math.PI * Math.min(1, t * 1.15)) ** 0.6 : 1;
        off += k.amp * taper * Math.exp(-v.distanceToSquared(Q) / (k.w * k.w));
      } else off += k.amp * Math.exp(-v.distanceToSquared(A) / (k.w * k.w));
    }
    if (off) p.setXYZ(i, v.x + n.getX(i) * off, v.y + n.getY(i) * off, v.z + n.getZ(i) * off);
  }
  p.needsUpdate = true;
  g.computeVertexNormals();
  return g;
}

/** Ink stroke that tapers to points at both ends (brush look). */
export function taperStroke(points, radius = 0.002, { tubular = 32, radial = 5 } = {}) {
  const curve = new THREE.CatmullRomCurve3(points.map((q) => new THREE.Vector3(...q)));
  const g = new THREE.TubeGeometry(curve, tubular, radius, radial, false);
  const p = g.attributes.position;
  const fr = curve.computeFrenetFrames(tubular, false);
  const c = new THREE.Vector3(), v = new THREE.Vector3();
  for (let i = 0; i <= tubular; i++) {
    const t = i / tubular;
    const s = Math.max(0.12, Math.sin(Math.PI * t) ** 0.7);
    curve.getPointAt(t, c);
    for (let j = 0; j <= radial; j++) {
      const k = i * (radial + 1) + j;
      v.fromBufferAttribute(p, k).sub(c).multiplyScalar(s).add(c);
      p.setXYZ(k, v.x, v.y, v.z);
    }
  }
  return g;
}

/** Soft-edged painted shape: a grid of points with a per-vertex alpha. rows[i][j] = [x,y,z,alpha].
 *  Use with softMaterial(); colour is a hex. */
export function softPatch(rows, hex) {
  const c = new THREE.Color(hex);
  const pos = [], col = [], idx = [];
  const W = rows[0].length;
  for (const r of rows) for (const [x, y, z, a] of r) { pos.push(x, y, z); col.push(c.r, c.g, c.b, a); }
  for (let i = 0; i < rows.length - 1; i++) for (let j = 0; j < W - 1; j++) {
    const a = i * W + j, b = a + 1, d = a + W, e = d + 1;
    idx.push(a, d, b, b, d, e);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 4));
  g.setIndex(idx);
  return g;
}
export const softMaterial = () => new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide });
