// Head shape as a signed distance field in HEAD-LOCAL coordinates (origin = ANCHORS.headCenter, +Z = face).
// Distances are approximate (good enough for bisection and gradient normals).
// The mesh is a star-shaped projection of an icosphere onto this field (see head.js), so it stays one
// clean indexed surface with smooth normals (the ink outline shell does not crack).

const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
function smin(a, b, k) { const h = clamp(0.5 + 0.5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h); }
function smax(a, b, k) { return -smin(-a, -b, k); }

function ellipsoid(x, y, z, cx, cy, cz, rx, ry, rz) {
  const px = x - cx, py = y - cy, pz = z - cz;
  const k0 = Math.hypot(px / rx, py / ry, pz / rz);
  const k1 = Math.hypot(px / (rx * rx), py / (ry * ry), pz / (rz * rz));
  return k1 < 1e-9 ? -Math.min(rx, ry, rz) : (k0 * (k0 - 1)) / k1;
}

function capsule(x, y, z, ax, ay, az, bx, by, bz, r) {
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
  jaw: { c: [0, -0.068, 0.022], r: [0.062, 0.06, 0.064] },
  chin: { c: [0, -0.107, 0.046], r: [0.025, 0.021, 0.019] },
  // jaw side line in front view: from below the ear to the chin
  jawLine: { top: [0.082, -0.052], bottom: [0.019, -0.127], k: 0.016 },
  // jaw underside in side view: from chin rising toward the nape
  under: { chin: [0.058, -0.128], slope: 0.62, k: 0.012 },
  nose: { c: [0, -0.047, 0.097], r: [0.0045, 0.01, 0.0065], k: 0.006 },
  neck: { a: [0, -0.06, -0.014], b: [0, -0.115, -0.012], r: 0.03, k: 0.018 },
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
  const [tx, ty] = S.jawLine.top, [bx, by] = S.jawLine.bottom;
  let nx = ty - by, ny = -(tx - bx); // perpendicular, pointing out-down
  const nl = Math.hypot(nx, ny); nx /= nl; ny /= nl;
  const dj = (Math.abs(x) - bx) * nx + (y - by) * ny;
  d = smax(d, dj, S.jawLine.k);
  // jaw underside (side view line chin -> nape)
  const { chin, slope } = S.under; // line: y = chin.y + (chin.z - z) * slope
  let uz = -slope, uy = -1; const ul = Math.hypot(uz, uy); uz /= ul; uy /= ul;
  const du = (z - chin[0]) * uz + (y - chin[1]) * uy;
  d = smax(d, du, S.under.k);
  return d;
}

export function sdfHead(x, y, z) {
  const S = HEAD_SHAPE;
  let d = sdfFace(x, y, z);
  d = smin(d, ellipsoid(x, y, z, ...S.nose.c, ...S.nose.r), S.nose.k);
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
