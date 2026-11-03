// Hair clump geometry: a tapered, arched ribbon swept along a path that walks over an ellipsoid
// "hair surface" around the skull, then lifts off it toward the tip (spiky anime clump).
// All numbers in metres, world space. The clump mesh is returned with its origin at the root
// (scalp) so Phase 2 can rotate it for sway.
import * as THREE from 'three';
import { ANCHORS } from '../../spec.js';
import { sdfHead, gradient, projectFromCentre } from '../head/sdf.js';

const DEG = Math.PI / 180;

/**
 * The surface the clumps walk on: the head agent's skull SDF (src/parts/head/sdf.js) pushed out by a
 * hair-volume offset (thin at the sides and nape, thicker on top). Reading the real skull keeps the
 * hair fitted when the head changes. World coordinates in, world coordinates out.
 */
export class Shell {
  constructor(center, offset) {
    this.hc = new THREE.Vector3(...ANCHORS.headCenter);
    this.c = new THREE.Vector3(...center); // star centre for projection (world)
    this.offset = offset; // (localX, localY, localZ) -> metres
    this.f = (x, y, z) => sdfHead(x, y, z) - offset(x, y, z);
    this._cl = [this.c.x - this.hc.x, this.c.y - this.hc.y, this.c.z - this.hc.z];
  }
  _proj(dir) {
    const p = projectFromCentre(this.f, this._cl, [dir.x, dir.y, dir.z], 0.3);
    return new THREE.Vector3(p[0], p[1], p[2]).add(this.hc);
  }
  /** az: 0 = front (+Z), +90 = character's left (+X). el: 0 = level with the centre, 90 = top. Degrees. */
  point(az, el) {
    const a = az * DEG, e = el * DEG;
    return this._proj(new THREE.Vector3(Math.cos(e) * Math.sin(a), Math.sin(e), Math.cos(e) * Math.cos(a)));
  }
  normal(p) {
    const g = gradient(this.f, p.x - this.hc.x, p.y - this.hc.y, p.z - this.hc.z, 0.002);
    return new THREE.Vector3(g[0], g[1], g[2]);
  }
  project(p) { return this._proj(p.clone().sub(this.c).normalize()); }
  /** Tangent direction at (az, el): 0 = "south" (down the meridian), +90 = toward +az (east). */
  dir(az, el, flowDeg) {
    const p = this.point(az, el), n = this.normal(p);
    const south = this.point(az, el - 1).sub(this.point(az, el + 1));
    const east = new THREE.Vector3(Math.cos(az * DEG), 0, -Math.sin(az * DEG));
    for (const v of [south, east]) v.sub(n.clone().multiplyScalar(v.dot(n))).normalize();
    const f = flowDeg * DEG;
    return south.multiplyScalar(Math.cos(f)).add(east.multiplyScalar(Math.sin(f))).normalize();
  }
}

/**
 * Build one clump.
 * spec: { az, el, flow, len, w, t, lift, liftPow, root, curl, curlEnd, gravity, arch, twist, wPow, belly }
 *   flow   tangent direction at the root (deg, 0 = down the head, +90 = toward +X side going round)
 *   len    path length (m)
 *   w, t   half width and half thickness at the widest point
 *   lift   how far the tip rises off the surface (m), negative = tucks in
 *   root   offset of the root centre off the surface (m)
 *   curl   bend in the tangent plane (deg per 10 cm), curlEnd extra bend over the last 40%
 *   gravity  pull toward world down while walking (0..1)
 *   twist  rotate the cross section about the path (deg at the tip)
 * Returns { geometry, root (Vector3), path (Vector3[]), frames } with geometry positioned relative to root.
 */
export function clumpGeometry(shell, s) {
  const N = 28, SEG = 10; // rings along, points around
  const sp = {
    lift: 0.01, liftPow: 2, root: 0.004, curl: 0, curlEnd: 0, gravity: 0, arch: 0.35, twist: 0, wPow: 0.9,
    belly: 0.3, t: 0.006, ...s,
  };
  let surf, nrm, path;
  if (sp.tip) ({ surf, nrm, path } = aimedPath(shell, sp, N));
  else ({ surf, nrm, path } = walkedPath(shell, sp, N));
  // 3) sweep an arched lens cross-section
  const pos = [];
  const idx = [];
  const frames = [];
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1);
    const T = (i < N - 1 ? path[i + 1].clone().sub(path[i]) : path[i].clone().sub(path[i - 1])).normalize();
    const Nn = nrm[i].clone().sub(T.clone().multiplyScalar(nrm[i].dot(T))).normalize();
    const B = new THREE.Vector3().crossVectors(T, Nn).normalize();
    const tw = sp.twist * DEG * u;
    const Bt = B.clone().multiplyScalar(Math.cos(tw)).add(Nn.clone().multiplyScalar(Math.sin(tw)));
    const Nt = Nn.clone().multiplyScalar(Math.cos(tw)).sub(B.clone().multiplyScalar(Math.sin(tw)));
    frames.push({ T, N: Nt, B: Bt });
    // width: swells a little after the root, then tapers to a point
    const shape = Math.pow(1 - u, sp.wPow) * (1 + sp.belly * Math.sin(Math.PI * Math.min(u * 1.6, 1)));
    const w = sp.w * shape;
    const t = sp.t * (0.12 + 0.88 * Math.pow(1 - u, 0.7));
    if (i === N - 1) { pos.push(path[i].x, path[i].y, path[i].z); continue; }
    for (let j = 0; j < SEG; j++) {
      const th = (j / SEG) * Math.PI * 2;
      const c = Math.cos(th), sn = Math.sin(th);
      const archDrop = sp.arch * w * c * c; // edges sit lower than the ridge
      const q = path[i].clone()
        .add(Bt.clone().multiplyScalar(w * c))
        .add(Nt.clone().multiplyScalar(t * sn - archDrop));
      pos.push(q.x, q.y, q.z);
    }
  }
  const tip = (N - 1) * SEG;
  for (let i = 0; i < N - 2; i++) {
    for (let j = 0; j < SEG; j++) {
      const a = i * SEG + j, b = i * SEG + ((j + 1) % SEG);
      const c = a + SEG, e = b + SEG;
      idx.push(a, c, b, b, c, e);
    }
  }
  const last = (N - 2) * SEG;
  for (let j = 0; j < SEG; j++) idx.push(last + j, tip, last + ((j + 1) % SEG));
  // root cap (buried in the scalp, but closes the mesh for the outline)
  const rc = pos.length / 3;
  pos.push(path[0].x, path[0].y, path[0].z);
  for (let j = 0; j < SEG; j++) idx.push(rc, j, (j + 1) % SEG);

  const root = surf[0].clone();
  for (let k = 0; k < pos.length; k += 3) { pos[k] -= root.x; pos[k + 1] -= root.y; pos[k + 2] -= root.z; }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return { geometry: g, root, path, frames, spec: sp };
}

function walkedPath(shell, sp, N) {
  // 1) walk on the shell
  let p = shell.point(sp.az, sp.el);
  let d = shell.dir(sp.az, sp.el, sp.flow);
  const ds = sp.len / (N - 1);
  const surf = [], nrm = [];
  for (let i = 0; i < N; i++) {
    const n = shell.normal(p);
    surf.push(p.clone());
    nrm.push(n.clone());
    const u = i / (N - 1);
    const bend = (sp.curl + (u > 0.6 ? sp.curlEnd * 2.5 : 0)) * DEG * (ds / 0.1);
    d.applyAxisAngle(n, bend);
    if (sp.gravity) d.add(new THREE.Vector3(0, -sp.gravity * ds * 10, 0));
    d.sub(n.clone().multiplyScalar(d.dot(n))).normalize();
    p = shell.project(p.clone().add(d.clone().multiplyScalar(ds)));
  }
  // 2) lift off the surface toward the tip
  const path = surf.map((q, i) => {
    const u = i / (N - 1);
    const off = sp.root + sp.lift * Math.pow(u, sp.liftPow);
    return q.clone().add(nrm[i].clone().multiplyScalar(off));
  });
  return { surf, nrm, path };
}

/**
 * Round 3 "aimed" clump: root on the scalp at (az, el), tip at a given WORLD point (sp.tip), so the front
 * silhouette can be matched to the master drawing. The path is a quadratic curve that arcs outward
 * (sp.bulge, fraction of the span) and is pushed back out wherever it would dip under the hair surface.
 */
function aimedPath(shell, sp, N) {
  const p0 = shell.point(sp.az, sp.el);
  const n0 = shell.normal(p0);
  const P0 = p0.clone().add(n0.clone().multiplyScalar(sp.root));
  const P2 = new THREE.Vector3(...sp.tip);
  const span = P2.distanceTo(P0);
  const mid = P0.clone().lerp(P2, 0.5);
  const out = mid.clone().sub(shell.c).normalize();
  const C = mid.add(out.multiplyScalar(span * (sp.bulge ?? 0.18)));
  // bulgeUp < 0 drops the control point so the tip flicks UP (outward-bursting spikes)
  if (sp.bulgeUp) C.y += span * sp.bulgeUp;
  const surf = [], nrm = [], path = [];
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1);
    const a = (1 - u) * (1 - u), b = 2 * u * (1 - u), c = u * u;
    let p = P0.clone().multiplyScalar(a).add(C.clone().multiplyScalar(b)).add(P2.clone().multiplyScalar(c));
    // keep the path outside the hair surface (thickness of the clump), except the very tip may tuck in
    const q = shell.project(p);
    const rq = q.distanceTo(shell.c), rp = p.distanceTo(shell.c);
    const minOff = sp.root * (1 - 0.7 * u) + sp.t * (1 - u);
    if (rp < rq + minOff) p = shell.c.clone().add(p.clone().sub(shell.c).normalize().multiplyScalar(rq + minOff));
    path.push(p);
    surf.push(q);
    nrm.push(p.clone().sub(shell.c).normalize());
  }
  return { surf, nrm, path };
}
