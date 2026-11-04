// White rubber hawai chappal for the LEFT foot: flat foot-shaped sole, thicker at the heel, Y strap. Same frame as foot.js.
// Sole and straps are continuous meshes bent on the CPU by setFootPose (foot.js), so the outline never breaks at the ball.
import * as THREE from 'three';
import { toon } from '../../toon.js';
import { COLORS, LINE } from '../../spec.js';
import { fixWinding, smoothLoft, blob } from './geo.js';
import { GROUND, soleTop, sstep, setInk, inkMat, inkedMesh } from './foot/shape.js';

const INK = inkMat(LINE.body * 0.72, COLORS.line);
const STRAP_INK = inkMat(LINE.body * 0.6, COLORS.line);
const SOLE_MAT = () => toon(COLORS.slipperSole, { threshold: 0.6, soft: 0.01 }); // top lit, rim in the cool shadow tone
const STRAP_MAT = () => toon(COLORS.slipperStrap, { threshold: 0.12, soft: 0.01 });
const BASE_H = 0.003; // navy edge line under the white rubber (sheet v3)

// Outline seen from above (x, z), closed. Inner side is -X, longest at the big toe.
const OUTLINE = [
  [0.001, -0.076], [0.024, -0.069], [0.036, -0.044], [0.039, -0.002], [0.0455, 0.04], [0.0515, 0.08], [0.0555, 0.118], [0.056, 0.142],
  [0.05, 0.168], [0.036, 0.187], [0.012, 0.199], [-0.017, 0.205], [-0.041, 0.199], [-0.055, 0.175], [-0.058, 0.14], [-0.055, 0.1],
  [-0.0475, 0.06], [-0.04, 0.02], [-0.0355, -0.02], [-0.033, -0.048], [-0.021, -0.069],
];

// Rim of constant rounded profile all the way round the outline; top and bottom are zipped across, one z step at a time,
// so vertices are dense along Z and the sole can bend. No poles: a pole leaves a seam on the rim at the toe end.
function soleGeo(y0 = GROUND, topAt = soleTop) {
  const c = new THREE.CatmullRomCurve3(OUTLINE.map(([x, z]) => new THREE.Vector3(x, 0, z)), true, 'centripetal');
  const N = 220, pts = c.getSpacedPoints(N).slice(0, -1);
  const out = pts.map((p, i) => {
    const a = pts[(i + N - 1) % N], b = pts[(i + 1) % N];
    return new THREE.Vector2(b.z - a.z, -(b.x - a.x)).normalize();
  });
  // Outward check: the normal at the widest +X point must point to +X.
  const flip = out[pts.reduce((m, p, i) => (p.x > pts[m].x ? i : m), 0)].x < 0 ? -1 : 1;
  const r = Math.min(0.0034, (topAt(0.05) - y0) * 0.48), IN = 0.009, prof = [[IN, 'b', 0]];
  for (let k = 0; k <= 4; k++) { const a = -Math.PI / 2 + (k / 4) * Math.PI / 2; prof.push([r - Math.cos(a) * r, 'b', r + Math.sin(a) * r]); }
  for (let k = 0; k <= 4; k++) { const a = (k / 4) * Math.PI / 2; prof.push([r - Math.cos(a) * r, 't', -r + Math.sin(a) * r]); }
  prof.push([IN, 't', 0]);
  const pos = [], K = prof.length;
  for (const [d, ref, dy] of prof) pts.forEach((p, i) => {
    const x = p.x - flip * out[i].x * d, z = p.z - flip * out[i].y * d;
    pos.push(x, (ref === 'b' ? y0 : topAt(z)) + dy, z);
  });
  const idx = [], v = (k, i) => k * N + ((i + N) % N);
  const P = (i) => new THREE.Vector3(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]);
  const add = (a, b, c2, want) => {
    const n = P(b).sub(P(a)).cross(P(c2).sub(P(a)));
    if (n.dot(want) < 0) idx.push(a, c2, b); else idx.push(a, b, c2);
  };
  for (let k = 0; k < K - 1; k++) for (let i = 0; i < N; i++) {
    const want = new THREE.Vector3(flip * out[i].x, 0, flip * out[i].y).multiplyScalar(0.5).add(new THREE.Vector3(0, (k - (K - 2) / 2) * 0.2, 0));
    add(v(k, i), v(k, i + 1), v(k + 1, i), want);
    add(v(k, i + 1), v(k + 1, i + 1), v(k + 1, i), want);
  }
  // Zip one ring across: walk both chains from the heel end to the toe end.
  const zip = (k, want) => {
    const zAt = (i) => pos[v(k, i) * 3 + 2];
    let lo = 0;
    for (let i = 0; i < N; i++) if (zAt(i) < zAt(lo)) lo = i;
    let a = lo, b = lo, steps = 0;
    while (steps < N - 1) {
      const na = a + 1, nb = b - 1;
      if (zAt(na) <= zAt(nb)) { add(v(k, a), v(k, na), v(k, b), want); a = na; } else { add(v(k, a), v(k, nb), v(k, b), want); b = nb; }
      steps++;
    }
  };
  zip(0, new THREE.Vector3(0, -1, 0));
  zip(K - 1, new THREE.Vector3(0, 1, 0));
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}

// Flat ribbon along points with a surface normal each: superellipse rings, closed ends.
function ribbon(P, N, widthAt, thick) {
  const SEG = 14, pos = [], idx = [], T = new THREE.Vector3(), W = new THREE.Vector3(), n = new THREE.Vector3();
  const starts = [];
  P.forEach((p, i) => {
    T.copy(P[Math.min(i + 1, P.length - 1)]).sub(P[Math.max(i - 1, 0)]).normalize();
    // Width direction is carried along the path, so the band never twists where it leaves the skin.
    if (i === 0) W.crossVectors(T, N[0]).normalize();
    else W.addScaledVector(T, -W.dot(T)).normalize();
    n.crossVectors(W, T).normalize();
    if (n.dot(N[i]) < 0) n.negate();
    const a = widthAt(i / (P.length - 1));
    starts.push(pos.length / 3);
    for (let j = 0; j < SEG; j++) {
      const th = (j / SEG) * Math.PI * 2, c = Math.cos(th), s = Math.sin(th);
      const ex = Math.sign(c) * Math.abs(c) ** 0.55, ey = Math.sign(s) * Math.abs(s) ** 0.55;
      pos.push(p.x + W.x * a * ex + n.x * thick * ey, p.y + W.y * a * ex + n.y * thick * ey, p.z + W.z * a * ex + n.z * thick * ey);
    }
  });
  for (let i = 0; i < P.length - 1; i++) for (let j = 0; j < SEG; j++) {
    const a = starts[i] + j, b = starts[i] + (j + 1) % SEG, c = starts[i + 1] + j, d = starts[i + 1] + (j + 1) % SEG;
    idx.push(a, c, b, b, c, d);
  }
  const p0 = P[0], p1 = P[P.length - 1], s0 = starts[0], s1 = starts[P.length - 1];
  const pole0 = pos.length / 3; pos.push(p0.x, p0.y, p0.z);
  const pole1 = pos.length / 3; pos.push(p1.x, p1.y, p1.z);
  for (let j = 0; j < SEG; j++) {
    idx.push(pole0, s0 + j, s0 + (j + 1) % SEG);
    idx.push(pole1, s1 + (j + 1) % SEG, s1 + j);
  }
  return { pos, idx };
}
function merge(parts) {
  const pos = [], idx = [];
  for (const p of parts) { const o = pos.length / 3; pos.push(...p.pos); for (const i of p.idx) idx.push(i + o); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  fixWinding(g);
  g.computeVertexNormals();
  return g;
}

// APEX: where the two arms meet over the web of the big toe. The arms run over the foot and into the sole near the ball.
const APEX = { x: -0.0205, z: 0.146 };
const ANCHOR = { inner: { x: -0.0325, z: 0.02 }, outer: { x: 0.0335, z: 0.012 } }; // about 31% forward from the heel, as measured on sheet v3
const AXIS_Y = -0.072, PHI0 = Math.atan2(APEX.x, 0.03), LIFT = 0.0017;

function armPath(hit, side) {
  // Polar walk around the foot axis, so the arm stays on the skin down the side of the foot.
  const A = ANCHOR[side], phi1 = side === 'inner' ? -1.2 : 1.2;
  const P = [], N = [], STEPS = 26;
  for (let i = 0; i <= STEPS; i++) {
    const t = i / STEPS;
    const h = hit(PHI0 + (phi1 - PHI0) * t ** 0.8, APEX.z + (A.z - APEX.z) * t);
    if (!h) continue;
    P.push(h.p.clone().addScaledVector(h.n, LIFT));
    N.push(h.n.clone());
  }
  // Last stretch: off the skin, down into the rubber.
  const end = new THREE.Vector3(A.x, soleTop(A.z) - 0.007, A.z), last = P[P.length - 1], ln = N[N.length - 1];
  for (let i = 1; i <= 4; i++) { P.push(last.clone().lerp(end, i / 4)); N.push(ln.clone()); }
  return { P, N };
}

/** footMesh: the bare skin, used to lay the strap on the surface. Returns { slipper, post }; post rides the toes. */
export function buildSlipperL(footMesh) {
  const g = new THREE.Group();
  g.name = 'slipperL';
  g.add(inkedMesh(soleGeo(GROUND + BASE_H * 0.8), 'slipperSoleL', SOLE_MAT(), INK));
  g.add(inkedMesh(soleGeo(GROUND, () => GROUND + BASE_H), 'slipperBaseL', STRAP_MAT(), INK));

  const ray = new THREE.Raycaster(), dir = new THREE.Vector3(), o = new THREE.Vector3();
  footMesh.updateMatrixWorld(true);
  const hit = (phi, z) => {
    dir.set(Math.sin(phi), Math.cos(phi), 0);
    o.set(0, AXIS_Y, z).addScaledVector(dir, 0.4);
    ray.set(o, dir.clone().negate());
    const r = ray.intersectObject(footMesh, false)[0];
    return r ? { p: r.point.clone(), n: r.face.normal.clone() } : null;
  };
  const width = (t) => (0.0042 + 0.0046 * sstep(0, 0.45, t)) * (1 - 0.45 * sstep(0.8, 1, t)); // wide on the foot, narrow at both ends
  const parts = ['inner', 'outer'].map((s) => { const a = armPath(hit, s); return ribbon(a.P, a.N, width, 0.0017); });
  const strapGeo = merge(parts);
  setInk(strapGeo, (x, y, z) => sstep(soleTop(z) - 0.001, soleTop(z) + 0.004, y)); // no ink blot where the band goes into the rubber
  g.add(inkedMesh(strapGeo, 'slipperStrapL', STRAP_MAT(), STRAP_INK));

  // Post between the toes and the round head where the arms meet: in front of the bend zone, so rigid with the toes.
  const post = new THREE.Group();
  post.name = 'slipperPostL';
  const tip = hit(PHI0, APEX.z);
  const headY = tip ? tip.p.y + LIFT : -0.044;
  const stem = smoothLoft([{ y: soleTop(APEX.z) - 0.002, rx: 0.0028, rz: 0.0036 }, { y: headY, rx: 0.0024, rz: 0.0032 }], { seg: 12, step: 0.004, minRings: 6 });
  stem.translate(APEX.x, 0, APEX.z);
  post.add(inkedMesh(stem, 'slipperStemL', STRAP_MAT(), STRAP_INK));
  const head = blob(0.0044, 0.002, 0.0048, 14, 10);
  head.translate(APEX.x, headY, APEX.z);
  post.add(inkedMesh(head, 'slipperHeadL', STRAP_MAT(), STRAP_INK));
  return { slipper: g, post };
}
