// Head shape as a signed distance field in HEAD-LOCAL coordinates (origin = ANCHORS.headCenter, +Z = face).
// Distances are approximate (good enough for bisection and gradient normals).
// The mesh is a star-shaped projection of an icosphere onto this field (see head.js), so it stays one
// clean indexed surface with smooth normals (the ink outline shell does not crack).
// OWNER: head (face structure) agent. The nose's geometry term lives in nose.js (nose agent).
import { noseSDF, NOSE_SHAPE } from './nose.js';

const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
export function smin(a, b, k) { const h = clamp(0.5 + 0.5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h); }
export function smax(a, b, k) { return -smin(-a, -b, k); }

export function ellipsoid(x, y, z, cx, cy, cz, rx, ry, rz) {
  const px = x - cx, py = y - cy, pz = z - cz;
  const k0 = Math.hypot(px / rx, py / ry, pz / rz);
  const k1 = Math.hypot(px / (rx * rx), py / (ry * ry), pz / (rz * rz));
  return k1 < 1e-9 ? -Math.min(rx, ry, rz) : (k0 * (k0 - 1)) / k1;
}

export function capsule(x, y, z, ax, ay, az, bx, by, bz, r) {
  const pax = x - ax, pay = y - ay, paz = z - az, bax = bx - ax, bay = by - ay, baz = bz - az;
  const h = clamp((pax * bax + pay * bay + paz * baz) / (bax * bax + bay * bay + baz * baz), 0, 1);
  return Math.hypot(pax - bax * h, pay - bay * h, paz - baz * h) - r;
}

// Tunables (metres). Exported so notes / Phase 2 can read the real numbers.
export const HEAD_SHAPE = {
  // cranium: superellipse in XZ (boxier at the front = broad flat anime face), ellipse in Y
  cranium: { c: [0, 0.012, -0.012], r: [0.083, 0.104, 0.112], frontPow: 3.0 },
  // gently curved face plane: big sphere far behind the face
  facePlane: { c: [0, -0.03, -0.27], r: 0.373, k: 0.018 },
  jaw: { c: [0, -0.068, 0.022], r: [0.071, 0.06, 0.064] }, // round 3: wider cheeks (master overlay)
  chin: { c: [0.004, -0.12, 0.063], r: [0.03, 0.0145, 0.017] }, // mass only; the jaw planes and flat cut shape it
  // jaw side line in front view: from below the ear to the chin
  // round 4: straight diagonals meeting in a V at the chin (judge: apex (555,788) in the 1080 match frame;
  // half-width 0.073 at mouth level)
  // round 5: k is large near the cheek (one smooth curve from cheek into the straight jaw) and small at the chin
  // round 6: left and right planes differ: the master's chin sits at x 555 in the match frame, 6 mm right of the
  // eye midline, so only the lower right jaw moves. flatY = the flat chin bottom (master: ~30 px wide).
  jawLine: { top: [0.083, -0.068], bottom: [0.0008, -0.1335], topR: [0.0863, -0.0675], bottomR: [0.0072, -0.1335],
    flatY: -0.13, k: 0.005, kCheek: 0.026 },
  // jaw underside in side view: from chin rising toward the nape
  // round 6: flatter, so the jaw runs into the chin (no tab). round 7: `roof` lifts the floor toward the sides: the
  // jaw edge must stay in FRONT of the body's neck or the neck hides the jaw ink in the front view.
  under: { chin: [0.072, -0.1345], slope: 0.5, k: 0.005, roof: 0.42, roofX: 0.008 },
  // round 6: lip and chin rhythm in the profile (height y, half-width, metres pushed out), tuned so the dent under the lip is only about 1 mm
  profile: [[-0.066, 0.007, 0.0016], [-0.084, 0.006, 0.0014], [-0.1, 0.008, 0.0024], [-0.116, 0.009, 0.0004]],
  // brow ridge: a soft shelf above the eyes so the profile has a step at the brow
  brow: { y: 0.03, h: 0.011, amt: 0.0035, w: 0.06 },
  // back of the jaw (ramus) and skull base: behind z = ramusZ the head only reaches down to floorY(x)
  // (low at the centre over the nape, at the ear bottom at the sides), so the profile shows a jaw angle under the ear
  // round 5: the side floor sits at the ear-lobe bottom and the corner is rounded (it showed a square notch)
  ramus: { z: -0.006, floorMid: -0.085, floorSide: -0.066, k: 0.016 },
  neck: { a: [0, -0.06, -0.014], b: [0, -0.115, -0.012], r: 0.03, k: 0.01 },
};

function cranium(x, y, z) {
  const { c, r, frontPow } = HEAD_SHAPE.cranium;
  const px = Math.abs(x - c[0]) / r[0], py = (y - c[1]) / r[1], pz = (z - c[2]) / r[2];
  const n = pz > 0 ? frontPow : 2.0;
  const xz = Math.pow(Math.pow(px, n) + Math.pow(Math.abs(pz), n), 1 / n);
  const f = Math.hypot(xz, py);
  return (f - 1) * 0.085;
}

/** Head without neck and nose: used for the smooth proxy normals on the face. */
export function sdfFace(x, y, z) {
  const S = HEAD_SHAPE;
  let d = cranium(x, y, z);
  d = smin(d, ellipsoid(x, y, z, ...S.jaw.c, ...S.jaw.r), 0.03);
  d = smin(d, ellipsoid(x, y, z, ...S.chin.c, ...S.chin.r), 0.02);
  // face plane
  const fp = S.facePlane;
  const dp = Math.hypot(x - fp.c[0], y - fp.c[1], z - fp.c[2]) - fp.r;
  d = smax(d, dp, fp.k);
  // jaw sides (mirrored)
  const J = S.jawLine;
  const plane = (t, b, sx) => { // sx = +1 right side (picture right), -1 left; both half-spaces apply everywhere
    let nx = t[1] - b[1], ny = -(t[0] - b[0]);
    const nl = Math.hypot(nx, ny); nx /= nl; ny /= nl;
    return (sx * x - sx * (sx > 0 ? b[0] : -b[0])) * nx + (y - b[1]) * ny;
  };
  const dL = plane(J.top, J.bottom, -1), dR = plane(J.topR, J.bottomR, 1);
  { const t = clamp((y + 0.105) / 0.04, 0, 1), kj = J.k + (J.kCheek - J.k) * t * t * (3 - 2 * t);
    d = smax(d, dL, kj); d = smax(d, dR, kj); }
  d = smax(d, J.flatY - y, 0.004); // flat chin bottom
  // jaw underside (side view line chin -> nape)
  const { chin, slope } = S.under; // line: y = chin.y + (chin.z - z) * slope
  let uz = -slope, uy = -1; const ul = Math.hypot(uz, uy); uz /= ul; uy /= ul;
  const du = (z - chin[0]) * uz + (y - chin[1] - S.under.roof * Math.max(0, Math.abs(x) - S.under.roofX)) * uy;
  const R = S.ramus;
  const ax = Math.abs(x), tt = clamp((ax - 0.032) / 0.024, 0, 1), sm = tt * tt * (3 - 2 * tt);
  const tb = clamp((-0.03 - z) / 0.03, 0, 1);
  const floorY = R.floorMid + (R.floorSide - R.floorMid) * sm + 0.05 * sm * tb * tb * (3 - 2 * tb); // rises behind the ear
  // two separate cuts: the jaw floor stays crisp (chin point), the ramus corner under the ear is rounded
  d = smax(d, du, S.under.k);
  d = smax(d, Math.min(R.z - z, floorY - y), R.k);
  return d;
}

/** Height of the jaw floor at (x, z), head-local: below it the head is cut away. */
export function jawFloorY(x, z) {
  const U = HEAD_SHAPE.under;
  return U.chin[1] + (U.chin[0] - z) * U.slope + U.roof * Math.max(0, Math.abs(x) - U.roofX);
}

export function sdfHead(x, y, z) {
  const S = HEAD_SHAPE;
  let d = sdfFace(x, y, z);
  // brow shelf: push the front surface out a little in a band at brow height, fading toward the temples
  const B = S.brow;
  const front = clamp((z - 0.06) / 0.03, 0, 1);
  d -= B.amt * Math.exp(-(((y - B.y) / B.h) ** 2)) * Math.exp(-((x / B.w) ** 4)) * front;
  const pw = Math.exp(-((x / 0.035) ** 2)) * clamp((z - 0.05) / 0.02, 0, 1);
  if (pw > 0.001) for (const [py, ph, pa] of S.profile) d -= pw * pa * Math.exp(-(((y - py) / ph) ** 2));
  d = smin(d, noseSDF(x, y, z), NOSE_SHAPE.k); // nose term: nose.js (nose agent)
  d = smin(d, capsule(x, y, z, ...S.neck.a, ...S.neck.b, S.neck.r), S.neck.k);
  return d;
}

export function gradient(f, x, y, z, e = 0.0006) {
  // tetrahedral gradient
  const a = f(x + e, y - e, z - e), b = f(x - e, y - e, z + e), c = f(x - e, y + e, z - e), d = f(x + e, y + e, z + e);
  const gx = a - b - c + d, gy = -a - b + c + d, gz = -a + b - c + d;
  const l = Math.hypot(gx, gy, gz) || 1;
  return [gx / l, gy / l, gz / l];
}

/** First surface point along a ray (origin o, unit dir d), by marching then bisection. null if no hit. */
export function rayHit(f, o, d, maxT = 0.4, step = 0.002) {
  let t0 = 0, f0 = f(o[0], o[1], o[2]);
  if (f0 < 0) return null;
  for (let t = step; t <= maxT; t += step) {
    const f1 = f(o[0] + d[0] * t, o[1] + d[1] * t, o[2] + d[2] * t);
    if (f1 < 0) {
      let a = t0, b = t;
      for (let i = 0; i < 24; i++) {
        const m = (a + b) / 2;
        if (f(o[0] + d[0] * m, o[1] + d[1] * m, o[2] + d[2] * m) < 0) b = m; else a = m;
      }
      const tt = (a + b) / 2;
      return [o[0] + d[0] * tt, o[1] + d[1] * tt, o[2] + d[2] * tt];
    }
    t0 = t; f0 = f1;
  }
  return null;
}

/** Like projectFromCentre, but returns the OUTERMOST crossing along the ray (marches in from maxT), so thin
 *  parts in front of the face (the nose bridge) are not skipped by the bisection. */
export function projectOutermost(f, c, d, maxT = 0.3, step = 0.0008, reach = 0.03) {
  const p0 = projectFromCentre(f, c, d, maxT);
  const t0 = Math.hypot(p0[0] - c[0], p0[1] - c[1], p0[2] - c[2]);
  // look a little further out for another inside region (a thin part the bisection jumped over)
  let t = -1;
  for (let s = t0 + reach; s > t0 + step; s -= step) {
    if (f(c[0] + d[0] * s, c[1] + d[1] * s, c[2] + d[2] * s) < 0) { t = s; break; }
  }
  if (t < 0) return p0;
  let a = t, b = t + step;
  for (let i = 0; i < 24; i++) {
    const m = (a + b) / 2;
    if (f(c[0] + d[0] * m, c[1] + d[1] * m, c[2] + d[2] * m) < 0) a = m; else b = m;
  }
  const tt = (a + b) / 2;
  return [c[0] + d[0] * tt, c[1] + d[1] * tt, c[2] + d[2] * tt];
}

/** Surface point in direction d from an interior centre (star-shaped projection). */
export function projectFromCentre(f, c, d, maxT = 0.3) {
  let a = 0, b = maxT;
  // ensure outside at b
  for (let i = 0; i < 30; i++) {
    const m = (a + b) / 2;
    if (f(c[0] + d[0] * m, c[1] + d[1] * m, c[2] + d[2] * m) < 0) a = m; else b = m;
  }
  const t = (a + b) / 2;
  return [c[0] + d[0] * t, c[1] + d[1] * t, c[2] + d[2] * t];
}
