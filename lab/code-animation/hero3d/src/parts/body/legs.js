// OWNER: legs agent. Shorts and legs from the waist down: geometry, skinning, the knee and hip helpers, painted lines, debug
// poses. body.js only builds the joint Groups (hip, thigh, shin, foot); everything skinned is added here after the right
// side is mirrored. Notes and how animation drives this: notes/legs.md.
//   Shorts: ONE welded surface. Each side is a grid (columns round the leg, rows up it) clipped at x = 0, so the crotch is
//   where the two tubes cross: no seat piece, no leg piece, nothing to tear.
//   Leg: ONE surface per side. Thigh and shin stay rigid; only a short zone at the knee rides a helper at half the bend,
//   stretched by the mitre factor so the knee keeps its width (no rubber, no collapse).
//   Lines and folds: painted in a canvas in the surface's own (angle, height) space and read in the shader, so they ride the
//   skin exactly, cannot z-fight, and each channel has its own smooth fade.
import * as THREE from 'three';
import { toon, outline } from '../../toon.js';
import { ANCHORS as A, COLORS, LINE } from '../../spec.js';
import { Curve1D } from './geo.js';

const RAD = Math.PI / 180;
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const table = (rows) => rows[0].slice(1).map((_, k) => new Curve1D(rows.map((r) => r[0]), rows.map((r) => r[k + 1])));
const spow = (v, p) => Math.sign(v) * Math.abs(v) ** p;

// Black shorts need a lighter lit tone to show folds at all. spec.js stays untouched: these are local.
const SHORTS = [0x2f2f35, 0x1c1c21];
const SHORTS_FOLD = 0x121216;
const SHORTS_INK = 0x0b0a0b;

// ---------- grid surfaces ----------

// Area-weighted normals shared by every vertex at the same position, so wrapped columns and the welded crotch have no crease.
function weldedNormals(pos, index) {
  const n = pos.length / 3, key = new Map(), group = new Int32Array(n), acc = [];
  for (let i = 0; i < n; i++) {
    const k = `${Math.round(pos[i * 3] * 2e5)},${Math.round(pos[i * 3 + 1] * 2e5)},${Math.round(pos[i * 3 + 2] * 2e5)}`;
    if (!key.has(k)) { key.set(k, acc.length / 3); acc.push(0, 0, 0); }
    group[i] = key.get(k);
  }
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (let i = 0; i < index.length; i += 3) {
    a.fromArray(pos, index[i] * 3); b.fromArray(pos, index[i + 1] * 3); c.fromArray(pos, index[i + 2] * 3);
    b.sub(a); c.sub(a); b.cross(c);
    for (const v of [index[i], index[i + 1], index[i + 2]]) { const g = group[v] * 3; acc[g] += b.x; acc[g + 1] += b.y; acc[g + 2] += b.z; }
  }
  const out = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const g = group[i] * 3, l = Math.hypot(acc[g], acc[g + 1], acc[g + 2]) || 1;
    out[i * 3] = acc[g] / l; out[i * 3 + 1] = acc[g + 1] / l; out[i * 3 + 2] = acc[g + 2] / l;
  }
  return out;
}

// Quads of a rows x cols grid; cells that collapsed (clipped columns) lose their zero-area triangles.
function gridIndex(pos, rows, cols, base = 0) {
  const idx = [], same = (a, b) => Math.abs(pos[a * 3] - pos[b * 3]) + Math.abs(pos[a * 3 + 1] - pos[b * 3 + 1]) + Math.abs(pos[a * 3 + 2] - pos[b * 3 + 2]) < 1e-7;
  const tri = (a, b, c) => { if (!same(a, b) && !same(b, c) && !same(a, c)) idx.push(a, b, c); };
  for (let i = 0; i < rows - 1; i++) for (let j = 0; j < cols - 1; j++) {
    const a = base + i * cols + j, b = a + 1, c = a + cols, d = c + 1;
    tri(a, c, b); tri(b, c, d);
  }
  return idx;
}

function skinAttrs(geo, pos, fn) {
  const n = pos.length / 3, si = new Uint16Array(n * 4), sw = new Float32Array(n * 4);
  for (let i = 0; i < n; i++) {
    const w = fn(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2], i).filter((e) => e[1] > 1e-4).sort((a, b) => b[1] - a[1]).slice(0, 4);
    const sum = w.reduce((a, e) => a + e[1], 0);
    w.forEach((e, k) => { si[i * 4 + k] = e[0]; sw[i * 4 + k] = e[1] / sum; });
  }
  geo.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(si, 4));
  geo.setAttribute('skinWeight', new THREE.Float32BufferAttribute(sw, 4));
}

// ---------- painted lines ----------

// toon() plus a canvas with three channels. Each channel has a colour and a fade (per side on the shorts: x < 0.5 is the left).
function paintedToon(pair, canvas, cols, opts) {
  const m = toon(pair, opts);
  const tex = new THREE.CanvasTexture(canvas);
  tex.generateMipmaps = false; tex.minFilter = THREE.LinearFilter; tex.magFilter = THREE.LinearFilter;
  tex.wrapS = THREE.RepeatWrapping;
  const U = {
    uPaint: { value: tex },
    uColR: { value: new THREE.Color(cols[0]) }, uColG: { value: new THREE.Color(cols[1]) }, uColB: { value: new THREE.Color(cols[2]) },
    uFadeL: { value: new THREE.Vector3(1, 1, 1) }, uFadeR: { value: new THREE.Vector3(1, 1, 1) },
  };
  m.userData.paint = U;
  const base = m.onBeforeCompile;
  m.onBeforeCompile = (sh) => {
    base(sh);
    m.userData.uniforms.uIsFace.value = 0; // toon() reads a changed cache key as "this is the face"
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nattribute vec2 aPaint;\nvarying vec2 vPaint;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvPaint = aPaint;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>
        uniform sampler2D uPaint; uniform vec3 uColR; uniform vec3 uColG; uniform vec3 uColB; uniform vec3 uFadeL; uniform vec3 uFadeR;
        varying vec2 vPaint;`)
      .replace('#include <tonemapping_fragment>', `{
          vec3 pt = texture2D(uPaint, vPaint).rgb;
          vec3 fw = clamp(fwidth(pt) * 0.75, 0.02, 0.45);
          vec3 a = smoothstep(0.5 - fw, 0.5 + fw, pt) * (fract(vPaint.x) < 0.5 ? uFadeL : uFadeR);
          gl_FragColor.rgb = mix(gl_FragColor.rgb, uColR, a.r);
          gl_FragColor.rgb = mix(gl_FragColor.rgb, uColG, a.g);
          gl_FragColor.rgb = mix(gl_FragColor.rgb, uColB, a.b);
        }
        #include <tonemapping_fragment>`);
  };
  m.customProgramCacheKey = () => 'toon5paint';
  return m;
}

const CH = { r: '#ff0000', g: '#00ff00', b: '#0000ff' };
// Tapered shape through pixel points. shape: 'mid' pointed at both ends, 'fat' fattest near the start, thin fast (tension point).
function brush(ctx, pts, hw, ch, shape = 'mid') {
  const curve = new THREE.CatmullRomCurve3(pts.map(([x, y]) => new THREE.Vector3(x, y, 0)));
  const n = 40, a = [], b = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, q = curve.getPoint(t), tg = curve.getTangent(t);
    const w = shape === 'fat' ? hw * Math.min(1, t / 0.08) * (1 - t) ** 1.3 : shape === 'even' ? hw * Math.min(1, t / 0.04, (1 - t) / 0.04) : hw * Math.sin(Math.PI * t ** 0.75) ** 0.85;
    a.push([q.x - tg.y * w, q.y + tg.x * w]); b.push([q.x + tg.y * w, q.y - tg.x * w]);
  }
  ctx.fillStyle = CH[ch];
  ctx.beginPath();
  a.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
  b.reverse().forEach(([x, y]) => ctx.lineTo(x, y));
  ctx.closePath();
  ctx.fill();
}
function paintCanvas(w, h) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, w, h);
  ctx.globalCompositeOperation = 'lighter';
  return { c, ctx };
}

// ---------- shorts ----------
// Measured on public/ref/model-sheet-v3.png (the approved sheet; pixel scans in notes/legs.md). Its head is large, so widths are
// scaled by our tee hem (0.177) and heights by hem to ground (0.535). Depths scale by our tee depth. World metres, left side.
export const HEM_Y = 0.535;
const WAIST_Y = 0.985;
const CROTCH_Y = 0.716;
// y, outer x, inner x (negative above the crotch: the tubes overlap and are clipped at x = 0), centre x
const S_X = table([
  [0.535, 0.197, 0.015, 0.106],
  [0.55, 0.1985, 0.014, 0.1062],
  [0.572, 0.2, 0.013, 0.1065],
  [0.594, 0.2, 0.0115, 0.1058],
  [0.616, 0.198, 0.0105, 0.1042],
  [0.638, 0.196, 0.0085, 0.1022],
  [0.661, 0.195, 0.0065, 0.1008],
  [0.683, 0.193, 0.005, 0.099],
  [0.705, 0.19, 0.0025, 0.096],
  [0.716, 0.188, 0.0003, 0.092],
  [0.725, 0.186, -0.012, 0.084],
  [0.75, 0.1795, -0.04, 0.06],
  [0.79, 0.1755, -0.075, 0.036],
  [0.83, 0.173, -0.108, 0.018],
  [0.87, 0.1665, -0.13, 0.006],
  [0.93, 0.15, -0.15, 0],
  [0.985, 0.136, -0.136, 0],
]);
// y, front half depth, back half depth, centre z, superellipse exponent
const S_Z = table([
  [0.535, 0.104, 0.11, -0.003, 2.2],
  [0.6, 0.105, 0.111, -0.003, 2.2],
  [0.68, 0.106, 0.113, -0.003, 2.2],
  [0.74, 0.107, 0.116, -0.005, 2.25],
  [0.8, 0.106, 0.118, -0.008, 2.35],
  [0.862, 0.099, 0.113, -0.011, 2.4],
  [0.93, 0.095, 0.1, -0.012, 2.5],
  [0.985, 0.09, 0.096, -0.012, 2.5],
]);
const sField = (y) => {
  const [xo, xi, cx] = S_X.map((c) => c.at(y)), [rf, rb, cz, n] = S_Z.map((c) => c.at(y));
  return { xo, xi, cx, rf, rb, cz, n };
};
// Point on the plain surface. th: 0 outer side, 90 front, 180 inner, 270 back.
function shortsPoint(th, y, inset = 0) {
  const f = sField(y), c = Math.cos(th * RAD), s = Math.sin(th * RAD), p = 2 / f.n;
  const rx = (c >= 0 ? f.xo - f.cx : f.cx - f.xi) - inset, rz = (s >= 0 ? f.rf : f.rb) - inset;
  return [f.cx + rx * spow(c, p), y, f.cz + rz * spow(s, p)];
}
// Height where an inner column reaches x = 0 (the crotch curve); Infinity for columns that never do.
function shortsTop(th) {
  if (Math.cos(th * RAD) >= -1e-6) return Infinity;
  let lo = null;
  for (let y = HEM_Y; y <= WAIST_Y; y += 0.004) { if (shortsPoint(th, y)[0] <= 0) { lo = y; break; } }
  if (lo === null) return Infinity;
  let a = lo - 0.004, b = lo;
  for (let k = 0; k < 18; k++) { const m = (a + b) / 2; if (shortsPoint(th, m)[0] <= 0) b = m; else a = m; }
  return b;
}
// Angle of the point at world x on the front (or back) of the left tube, for painting by world position.
function shortsTheta(x, y, back) {
  let a = 0, b = 180;
  for (let k = 0; k < 24; k++) { const m = (a + b) / 2; if (shortsPoint(m, y)[0] > x) a = m; else b = m; }
  const t = (a + b) / 2;
  return back ? -t : t;
}

const TH0 = -180; // column wrap: the inseam, so strokes round the crotch never cross it
const S_Y0 = 0.5, S_Y1 = 1.0;
const sU = (th, side) => (((((th - TH0) % 360) + 360) % 360) / 360) * 0.5 + side * 0.5;
const sV = (y) => (y - S_Y0) / (S_Y1 - S_Y0);

const hemDy = (th, sd) => (0.0035 * Math.sin((th * 2 + 40 + 70 * sd) * RAD) + 0.002 * Math.sin((th * 3 + 200 * sd) * RAD));
// Real shape: soft ridges for the silhouette (cel and ink keep the plain normals).
function shortsDisp(th, y, sd) {
  const low = 1 - sstep(HEM_Y, HEM_Y + 0.17, y);
  return low * (0.0042 * Math.sin((th * 3 + 25 + 80 * sd) * RAD) + 0.0024 * Math.sin((th * 5 + 130 * sd) * RAD));
}

function shortsHalf(sd) { // sd 0 left, 1 right
  const M = 112, ths = [];
  for (let j = 0; j <= M; j++) ths.push(TH0 + (j / M) * 360);
  const tops = ths.map(shortsTop);
  const ys = [];
  for (let y = HEM_Y; y < WAIST_Y; y += 0.005) ys.push(y);
  ys.push(WAIST_Y);
  const rows = [
    { y: HEM_Y + 0.034, inset: 0.013, lining: true },
    { y: HEM_Y + 0.003, inset: 0.012, lining: true },
    { y: HEM_Y - 0.0012, inset: 0.0035, lining: true },
    { y: HEM_Y, inset: 0.0002, rim: true },
    ...ys.slice(1).map((y) => ({ y, inset: 0 })),
  ];
  const cols = M + 1, pos = [], plain = [], paint = [];
  for (const r of rows) {
    ths.forEach((th, j) => {
      const y = Math.min(r.y, tops[j]);
      const clipped = r.y >= tops[j];
      const q = shortsPoint(th, y, r.inset);
      if (clipped) q[0] = 0;
      const dy = hemDy(th, sd) * (1 - sstep(HEM_Y, HEM_Y + 0.1, y));
      q[1] += dy;
      plain.push(sd ? -q[0] : q[0], q[1], q[2]);
      paint.push((j / M) * 0.5 + sd * 0.5, r.lining ? 0.012 : sV(y));
    });
  }
  return { pos: plain, paint, cols, rows: rows.length, ths, rowsDef: rows };
}

function shortsGeo() {
  const H = [shortsHalf(0), shortsHalf(1)];
  const pos = new Float32Array([...H[0].pos, ...H[1].pos]);
  const n0 = H[0].pos.length / 3;
  const i0 = gridIndex(pos, H[0].rows, H[0].cols, 0), i1 = gridIndex(pos, H[1].rows, H[1].cols, n0);
  for (let i = 0; i < i1.length; i += 3) { const t = i1[i + 1]; i1[i + 1] = i1[i + 2]; i1[i + 2] = t; } // mirrored half
  const index = [...i0, ...i1];
  const normal = weldedNormals(pos, index);
  // Outward check on the outermost column.
  let far = 0;
  for (let i = 0; i < n0; i++) if (pos[i * 3] > pos[far * 3]) far = i;
  if (normal[far * 3] < 0) {
    for (let i = 0; i < index.length; i += 3) { const t = index[i + 1]; index[i + 1] = index[i + 2]; index[i + 2] = t; }
    for (let i = 0; i < normal.length; i++) normal[i] *= -1;
  }
  // Silhouette ridges after the normals: cel and ink read the plain surface.
  const disp = pos.slice();
  H.forEach((h, sd) => {
    const base = sd ? n0 : 0, cols = h.cols;
    for (let i = 0; i < h.rows; i++) for (let j = 0; j < cols; j++) {
      const v = base + i * cols + j, y = pos[v * 3 + 1];
      if (Math.abs(pos[v * 3]) < 1e-7) continue; // the welded centre line stays put
      if (i < 3) continue; // the lining stays behind the ridges
      const k = shortsDisp(h.ths[j], y, sd);
      for (let a = 0; a < 3; a++) disp[v * 3 + a] = pos[v * 3 + a] + normal[v * 3 + a] * k;
    }
  });
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(disp, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(normal, 3));
  g.setAttribute('aPaint', new THREE.BufferAttribute(new Float32Array([...H[0].paint, ...H[1].paint]), 2));
  g.setIndex(index);
  skinAttrs(g, pos, shortsWeights);
  return g;
}

// Bones: 0 pelvis, 1 hipHelperL, 2 shortsLegL, 3 hipHelperR, 4 shortsLegR, 5 crotch.
// World rest position. Leg tube rigid on the thigh; half-angle helper across the hip; the centre line stays on the pelvis, and
// the crotch itself rides its own bone (it rises when a thigh lifts, so the cloth between the legs never webs).
function shortsWeights(x, y) {
  const a = sstep(0.69, 0.85, y), b = sstep(0.85, 0.965, y);
  let wl = 1 - a, wh = a * (1 - b);
  const near = 1 - (1 - sstep(0, 0.085, Math.abs(x))) * sstep(0.61, 0.69, y);
  wl *= near; wh *= near;
  const rest = 1 - wl - wh, wc = (1 - near) * (1 - sstep(0.76, 0.85, y)), wp = rest - wc;
  return x >= 0 ? [[0, wp], [1, wh], [2, wl], [5, wc]] : [[0, wp], [3, wh], [4, wl], [5, wc]];
}

function shortsPaint() {
  const W = 4096, Hh = 2048, { c, ctx } = paintCanvas(W, Hh);
  // World position to canvas pixels: [x, y] with x signed; back = true for the rear face.
  const px = ([x, y], back) => {
    const sd = x < 0 ? 1 : 0, th = shortsTheta(Math.abs(x), y, back);
    return [sU(th, sd) * W, (1 - sV(y)) * Hh];
  };
  const pxTh = (th, y, sd) => [sU(th, sd) * W, (1 - sV(y)) * Hh];
  const mpp = (S_Y1 - S_Y0) / Hh; // metres per pixel
  const F = (pts, w, shape, ch = 'r', back = false) => brush(ctx, pts.map((p) => px(p, back)), w / mpp, ch, shape);
  // lining: dark band
  ctx.fillStyle = CH.b; ctx.fillRect(0, (1 - 0.03) * Hh, W, 0.03 * Hh);
  // hem stitch, all the way round each leg
  for (const sd of [0, 1]) {
    const y = HEM_Y + 0.0165, pts = [];
    for (let i = 0; i <= 30; i++) pts.push(pxTh(TH0 + 0.5 + (i / 30) * 359, y, sd));
    brush(ctx, pts, 0.0007 / mpp, 'b', 'even');
  }
  const line = (pts, back = false, w = 0.0008) => F(pts, w, 'even', 'b', back);
  // Fold shapes: fat at the tension point, thin fast. Picture right = character left = +x. Never mirrored.
  // front: wings out of the crotch, up and down
  F([[0.011, 0.717], [0.052, 0.743], [0.098, 0.757]], 0.0085, 'fat');
  F([[0.013, 0.705], [0.036, 0.663], [0.06, 0.603]], 0.007, 'fat');
  F([[-0.011, 0.719], [-0.056, 0.747], [-0.112, 0.771]], 0.0092, 'fat');
  F([[-0.013, 0.703], [-0.042, 0.657], [-0.076, 0.593]], 0.0078, 'fat');
  F([[-0.024, 0.691], [-0.05, 0.685], [-0.09, 0.697]], 0.0042, 'fat');
  // front: hip pulls from the pocket, hem pipes
  F([[0.158, 0.812], [0.136, 0.776], [0.128, 0.74]], 0.0052, 'mid');
  F([[-0.158, 0.8], [-0.14, 0.77], [-0.136, 0.742]], 0.0044, 'mid');
  F([[0.148, 0.543], [0.139, 0.59], [0.146, 0.64]], 0.0048, 'mid');
  F([[-0.066, 0.543], [-0.078, 0.58], [-0.074, 0.615]], 0.0042, 'mid');
  F([[-0.158, 0.543], [-0.15, 0.578], [-0.153, 0.61]], 0.0038, 'mid');
  // back: same wings, seat pull, hem pipes
  F([[0.011, 0.721], [0.058, 0.743], [0.112, 0.751]], 0.0105, 'fat', 'r', true);
  F([[0.012, 0.707], [0.032, 0.665], [0.052, 0.615]], 0.0075, 'fat', 'r', true);
  F([[-0.011, 0.719], [-0.052, 0.737], [-0.104, 0.739]], 0.0105, 'fat', 'r', true);
  F([[-0.012, 0.705], [-0.04, 0.659], [-0.066, 0.605]], 0.0085, 'fat', 'r', true);
  F([[0.15, 0.545], [0.143, 0.59], [0.15, 0.625]], 0.0044, 'mid', 'r', true);
  F([[-0.07, 0.545], [-0.08, 0.59], [-0.074, 0.63]], 0.004, 'mid', 'r', true);
  // Only with the thigh forward: creases where the hip folds, a pull across the seat.
  F([[0.165, 0.822], [0.11, 0.797], [0.05, 0.79]], 0.008, 'fat', 'g');
  F([[0.16, 0.778], [0.11, 0.752], [0.06, 0.748]], 0.0055, 'fat', 'g');
  F([[-0.165, 0.815], [-0.105, 0.792], [-0.045, 0.788]], 0.0085, 'fat', 'g');
  F([[-0.158, 0.772], [-0.105, 0.75], [-0.065, 0.75]], 0.005, 'fat', 'g');
  F([[0.165, 0.79], [0.1, 0.74], [0.035, 0.725]], 0.0055, 'mid', 'g', true);
  F([[-0.165, 0.782], [-0.1, 0.736], [-0.03, 0.724]], 0.005, 'mid', 'g', true);
  // Thin lines: waistband just under the tee, fly, pockets, side seam, seat seam.
  for (const sd of [0, 1]) {
    const pts = [];
    for (let i = 0; i <= 24; i++) pts.push(pxTh(-110 + (i / 24) * 220, 0.8475, sd));
    brush(ctx, pts, 0.0008 / mpp, 'b', 'even');
    const seam = [];
    for (let i = 0; i <= 10; i++) seam.push(pxTh(-4, HEM_Y + 0.003 + (i / 10) * 0.31, sd));
    brush(ctx, seam, 0.00065 / mpp, 'b', 'even');
  }
  line([[0.0035, 0.848], [0.003, 0.78], [0.0035, 0.72]]);
  line([[0.03, 0.848], [0.03, 0.79], [0.024, 0.755], [0.006, 0.738]], false, 0.0006);
  line([[0.128, 0.848], [0.15, 0.81], [0.168, 0.762]]);
  line([[-0.128, 0.848], [-0.15, 0.81], [-0.168, 0.762]]);
  line([[0.0035, 0.848], [0.0035, 0.78], [0.0035, 0.72]], true);
  for (const sx of [1, -1]) {
    line([[sx * 0.045, 0.822], [sx * 0.09, 0.824], [sx * 0.138, 0.822]], true, 0.0009);
    line([[sx * 0.047, 0.822], [sx * 0.05, 0.795], [sx * 0.058, 0.776], [sx * 0.092, 0.764]], true, 0.0006);
    line([[sx * 0.136, 0.822], [sx * 0.132, 0.795], [sx * 0.124, 0.776], [sx * 0.092, 0.764]], true, 0.0006);
  }
  return c;
}

// ---------- leg ----------
const KNEE_Y = A.kneeL[1];
// y, outer half width, inner half width, front half depth, back half depth. Widths from the reference scan, depths anatomical.
const L_R = table([
  [0.64, 0.058, 0.056, 0.06, 0.06],
  [0.59, 0.0545, 0.0535, 0.058, 0.058],
  [0.545, 0.051, 0.05, 0.0555, 0.053],
  [0.527, 0.0495, 0.0485, 0.0545, 0.0515],
  [0.505, 0.0478, 0.0465, 0.054, 0.05],
  [0.482, 0.0462, 0.0452, 0.053, 0.05],
  [0.46, 0.0468, 0.0452, 0.0505, 0.0515],
  [0.438, 0.05, 0.048, 0.047, 0.056],
  [0.416, 0.0535, 0.0505, 0.045, 0.0605],
  [0.393, 0.0565, 0.053, 0.044, 0.0645],
  [0.371, 0.0565, 0.053, 0.043, 0.0655],
  [0.349, 0.053, 0.05, 0.0425, 0.063],
  [0.326, 0.0485, 0.046, 0.0415, 0.059],
  [0.304, 0.0435, 0.0415, 0.0405, 0.0535],
  [0.282, 0.0395, 0.0378, 0.039, 0.048],
  [0.26, 0.036, 0.0345, 0.0375, 0.0425],
  [0.237, 0.0335, 0.0322, 0.0355, 0.039],
  [0.215, 0.031, 0.0302, 0.034, 0.0365],
  [0.193, 0.0292, 0.0286, 0.0328, 0.0345],
  [0.17, 0.0282, 0.0278, 0.032, 0.0335],
  [0.148, 0.0285, 0.028, 0.0318, 0.0335],
  [0.126, 0.029, 0.0288, 0.032, 0.034],
  [0.1, 0.03, 0.03, 0.033, 0.035],
  [0.07, 0.031, 0.031, 0.0355, 0.037],
  [0.05, 0.03, 0.03, 0.035, 0.036],
]);
const kx = (a, b, y) => a[0] + ((b[0] - a[0]) * (y - a[1])) / (b[1] - a[1]);
const kz = (a, b, y) => a[2] + ((b[2] - a[2]) * (y - a[1])) / (b[1] - a[1]);
const boneX = (y) => (y >= KNEE_Y ? kx(A.hipL, A.kneeL, y) : kx(A.kneeL, A.ankleL, y));
const boneZ = (y) => (y >= KNEE_Y ? kz(A.hipL, A.kneeL, y) : kz(A.kneeL, A.ankleL, y));
const gaussA = (d, w) => { const k = ((d + 540) % 360) - 180; return Math.exp(-((k / w) ** 2)); };
const LEG_BUMPS = [ // th, y, angular width, height width, amp
  [90, 0.5, 34, 0.024, 0.0032], // kneecap
  [90, 0.452, 22, 0.012, 0.0014], // tendon end under it
  [270, 0.5, 46, 0.02, -0.0035], // back of the knee hollow
  [-4, 0.094, 30, 0.015, 0.0048], // outer ankle bone (lower)
  [186, 0.104, 30, 0.015, 0.0048], // inner ankle bone
];
const legRadii = (y, plain) => {
  if (!plain) return L_R.map((c) => c.at(y));
  return L_R.map((c) => { let a = 0; for (let k = -4; k <= 4; k++) a += c.at(y + k * 0.018); return a / 9; });
};
function legPoint(th, y, scale = 1, plain = false) {
  const [ro, ri, rf, rb] = legRadii(y, plain);
  const c = Math.cos(th * RAD), s = Math.sin(th * RAD), p = 2 / 2.12;
  const shin = sstep(0.5, 0.45, y) * sstep(0.08, 0.14, y);
  const cx = boneX(y) + 0.0035 * shin * Math.sin((Math.PI * (0.5 - y)) / 0.42);
  const cz = boneZ(y) + 0.006 * shin * Math.sin((Math.PI * (0.5 - y)) / 0.42);
  let k = 0;
  if (!plain) for (const [bt, by, wt, wy, amp] of LEG_BUMPS) k += amp * gaussA(th - bt, wt) * Math.exp(-(((y - by) / wy) ** 2));
  const ex = spow(c, p), ez = spow(s, p);
  return [cx + ((c >= 0 ? ro : ri) * ex + k * c) * scale, y, cz + ((s >= 0 ? rf : rb) * ez + k * s) * scale];
}
const L_TH0 = -135, L_Y0 = 0.03, L_Y1 = 0.8; // column wrap: back of the inner calf, where nothing is painted
const lV = (y) => (y - L_Y0) / (L_Y1 - L_Y0);

function legGeo() {
  const M = 64, ths = [];
  for (let j = 0; j <= M; j++) ths.push(L_TH0 + (j / M) * 360);
  const rows = [];
  const yB = 0.05, yT = 0.64;
  for (let k = 4; k >= 1; k--) { const f = k / 5; rows.push({ y: yB - 0.012 * Math.sin((f * Math.PI) / 2), at: yB, sc: Math.cos((f * Math.PI) / 2) ** 0.85 }); }
  for (let y = yB; y < yT - 1e-6;) { rows.push({ y, at: y, sc: 1 }); y += y > 0.4 && y < 0.6 ? 0.0035 : 0.007; }
  rows.push({ y: yT, at: yT, sc: 1 });
  for (let k = 1; k <= 4; k++) { const f = k / 5; rows.push({ y: yT + 0.02 * Math.sin((f * Math.PI) / 2), at: yT, sc: Math.cos((f * Math.PI) / 2) ** 0.85 }); }
  const cols = M + 1, pos = [], smooth = [], paint = [];
  for (const r of rows) ths.forEach((th, j) => {
    const q = legPoint(th, r.at, r.sc);
    pos.push(q[0], r.y, q[2]);
    const b = legPoint(th, r.at, r.sc, true);
    smooth.push(b[0], r.y, b[2]);
    paint.push((j / M) * 0.4999, lV(r.y));
  });
  const P = new Float32Array(pos);
  const index = gridIndex(P, rows.length, cols);
  const normal = weldedNormals(new Float32Array(smooth), index);
  const probe = Math.floor(rows.length / 2) * cols + Math.round((-L_TH0 / 360) * M); // th 0: outer side
  if (normal[probe * 3] < 0) {
    for (let i = 0; i < index.length; i += 3) { const t = index[i + 1]; index[i + 1] = index[i + 2]; index[i + 2] = t; }
    for (let i = 0; i < normal.length; i++) normal[i] *= -1;
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(normal, 3));
  g.setAttribute('aPaint', new THREE.BufferAttribute(new Float32Array(paint), 2));
  g.setIndex(index);
  skinAttrs(g, P, legWeights);
  return g;
}
// Bones: 0 thigh, 1 kneeHelper (front, stretched by the mitre), 2 shin, 3 kneeBack (same half bend, no stretch: the crook folds
// in instead of bulging, and its normals stay honest). A short zone, longer at the back where the fold needs room.
function legWeights(x, y, z) {
  const back = sstep(0.012, -0.022, z - boneZ(y));
  const h = 0.05 + 0.03 * back, s = (y - KNEE_Y) / h;
  const wt = sstep(0, 1, s), ws = sstep(0, 1, -s), wk = 1 - wt - ws;
  return [[0, wt], [1, wk * (1 - back)], [3, wk * back], [2, ws]];
}
const mirrorGeo = (g) => {
  const m = g.clone(), p = m.attributes.position, n = m.attributes.normal;
  for (let i = 0; i < p.count; i++) { p.setX(i, -p.getX(i)); n.setX(i, -n.getX(i)); }
  const ix = m.index.array;
  for (let i = 0; i < ix.length; i += 3) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; }
  return m;
};

function legPaint() {
  const W = 2048, Hh = 2048, { c, ctx } = paintCanvas(W, Hh);
  const pt = ([th, y]) => [((th - L_TH0) / 360) * W * 0.4999, (1 - lV(y)) * Hh];
  const mpp = (L_Y1 - L_Y0) / Hh;
  const S = (pts, w, ch = 'r', shape = 'mid') => brush(ctx, pts.map(pt), w / mpp, ch, shape);
  // Shadow the hem drops on the knee: skin shadow tone, wavy lower edge.
  ctx.fillStyle = CH.g;
  ctx.beginPath();
  ctx.moveTo(0, (1 - lV(0.6)) * Hh);
  ctx.lineTo(W, (1 - lV(0.6)) * Hh);
  for (let i = 40; i >= 0; i--) {
    const th = L_TH0 + (i / 40) * 360, y = HEM_Y - 0.0135 - 0.0035 * Math.sin((th * 2 + 50) * RAD) - 0.002 * Math.sin((th * 3) * RAD);
    ctx.lineTo((i / 40) * W * 0.5, (1 - lV(y)) * Hh);
  }
  ctx.closePath(); ctx.fill();
  // Knee: the inner arc round the kneecap, a short outer tick, the small line under it.
  S([[128, 0.526], [141, 0.502], [132, 0.474], [108, 0.458]], 0.0017);
  S([[52, 0.508], [44, 0.486], [54, 0.466]], 0.0012);
  S([[100, 0.452], [86, 0.447], [72, 0.452]], 0.0009);
  // End of the calf muscle, Achilles, ankle bones.
  S([[-48, 0.345], [-58, 0.31], [-54, 0.278]], 0.0011);
  S([[-86, 0.185], [-90, 0.15], [-86, 0.115]], 0.0009);
  S([[-26, 0.102], [2, 0.113], [26, 0.094]], 0.0012);
  S([[156, 0.114], [182, 0.125], [206, 0.106]], 0.0012);
  // Only with a bent knee: the crease behind it, the kneecap's top edge.
  S([[-126, 0.5], [-90, 0.492], [-54, 0.5]], 0.0019, 'b');
  S([[58, 0.53], [90, 0.546], [122, 0.53]], 0.0013, 'b');
  return c;
}

// ---------- assembly ----------
function skinned(name, parent, geo, material, skeleton, root) {
  parent.updateMatrixWorld(true);
  geo.applyMatrix4(new THREE.Matrix4().copy(parent.matrixWorld).invert());
  const m = new THREE.SkinnedMesh(geo, material);
  m.name = name; m.frustumCulled = false;
  parent.add(m);
  root.updateMatrixWorld(true);
  m.bind(skeleton, m.matrixWorld);
  return m;
}
const group = (name, parent, pos, quat) => {
  const g = new THREE.Group();
  g.name = name;
  g.position.copy(pos);
  if (quat) g.quaternion.copy(quat);
  parent.add(g);
  return g;
};

/** Call after both leg joint chains exist. Adds shorts, legs and helpers, and hooks the per-frame update on the pelvis. */
export function buildLowerBody(root, pelvis) {
  const sides = ['L', 'R'].map((t) => {
    const hip = root.getObjectByName('hip' + t), thigh = root.getObjectByName('thigh' + t), shin = root.getObjectByName('shin' + t);
    return {
      t, hip, thigh, shin,
      thigh0: thigh.quaternion.clone(), thigh0i: thigh.quaternion.clone().invert(), shin0: shin.quaternion.clone(), shin0i: shin.quaternion.clone().invert(),
      kneeH: group('kneeHelper' + t, thigh, shin.position, shin.quaternion),
      kneeB: group('kneeBack' + t, thigh, shin.position, shin.quaternion),
      hipH: group('hipHelper' + t, pelvis, hip.position),
      leg: group('shortsLeg' + t, pelvis, hip.position, thigh.quaternion),
    };
  });
  for (const s of sides) s.leg0 = s.leg.position.clone();
  const crotch = group('shortsCrotch', pelvis, new THREE.Vector3(0, CROTCH_Y, 0).sub(pelvis.position));
  root.updateMatrixWorld(true);

  const skinCanvas = legPaint();
  sides.forEach((s, i) => {
    const skel = new THREE.Skeleton([s.thigh, s.kneeH, s.shin, s.kneeB]);
    const geo = i ? mirrorGeo(legGeo()) : legGeo();
    const mat = paintedToon(COLORS.skin, skinCanvas, [COLORS.lineSkin, COLORS.skin[1], COLORS.lineSkin], {});
    s.legMesh = skinned('legSkin' + s.t, pelvis, geo, mat, skel, root);
    outline(s.legMesh, LINE.body * 0.8);
    s.legMat = mat;
  });

  const sk = new THREE.Skeleton([pelvis, sides[0].hipH, sides[0].leg, sides[1].hipH, sides[1].leg, crotch]);
  const sMat = paintedToon(SHORTS, shortsPaint(), [SHORTS_FOLD, SHORTS_FOLD, SHORTS_INK], { threshold: -0.05 });
  const shorts = skinned('shorts', pelvis, shortsGeo(), sMat, sk, root);
  outline(shorts, LINE.body * 0.8, { color: SHORTS_INK });

  // Per frame, before the pelvis subtree updates. Everything is a pure function of the pose: no state, so nothing can buzz.
  const crotch0 = crotch.position.clone(), I = new THREE.Quaternion(), dq = new THREE.Quaternion(), down = new THREE.Vector3();
  const rideDir = new THREE.Vector3(), hang = new THREE.Quaternion();
  const mitre = (ang, k) => 1 + k * (1 / Math.cos(Math.min(ang, 2.5) / 2) - 1);
  const signal = {};
  const update = () => {
    let lift = 0;
    for (const s of sides) {
      // knee
      dq.copy(s.shin.quaternion).multiply(s.shin0i);
      const bend = 2 * Math.acos(Math.min(1, Math.abs(dq.w)));
      s.kneeH.quaternion.copy(I).slerp(dq, 0.5).multiply(s.shin0);
      s.kneeH.scale.z = mitre(bend, 0.8);
      s.kneeB.quaternion.copy(s.kneeH.quaternion);
      // thigh in the pelvis frame
      dq.copy(s.thigh.quaternion).multiply(s.thigh0i).premultiply(s.hip.quaternion);
      const swing = 2 * Math.acos(Math.min(1, Math.abs(dq.w)));
      s.hipH.quaternion.copy(I).slerp(dq, 0.5);
      s.hipH.scale.z = mitre(swing, 0.3);
      s.leg.quaternion.copy(s.hip.quaternion).multiply(s.thigh.quaternion);
      down.set(0, -1, 0).applyQuaternion(dq);
      const fwd = Math.atan2(down.z, -down.y);
      const up = sstep(0.2, 1.2, fwd);
      // A lifted tube hangs: it trails the thigh by a few degrees and its bottom wall droops, its top wall rests on the thigh.
      s.leg.quaternion.premultiply(hang.copy(I).slerp(dq.clone().invert(), 0.05 * sstep(0.3, 1.3, fwd)));
      if (s.leg.userData.trail) s.leg.quaternion.premultiply(s.leg.userData.trail); // a shot may key the tube trailing the thigh (src/shot/hairKeys.js), pelvis frame
      // The hem rides up the thigh as it lifts (cloth pulled over the bent hip, training 51 and 53).
      s.leg.position.copy(s.leg0);
      s.leg.position.y -= 0.006 * up;
      s.leg.position.addScaledVector(rideDir.set(0, 1, 0).applyQuaternion(s.leg.quaternion), 0.075 * sstep(0.5, 1.5, fwd));
      lift = lift + up - lift * up;
      // A lifted tube loses its hang: the top wall settles on the thigh, so it is not a drum round the leg.
      s.leg.scale.set(1 - 0.08 * up, 1, 1 - 0.12 * up);
      const fade = s.t === 'L' ? sMat.userData.paint.uFadeL : sMat.userData.paint.uFadeR;
      fade.value.set(1 - sstep(0.55, 1.3, fwd), sstep(0.3, 1.0, fwd), 1);
      signal[s.t] = { bend, fwd };
      const crease = sstep(0.35, 0.95, bend);
      s.legMat.userData.paint.uFadeL.value.set(1, 1 - sstep(0.25, 0.8, bend), crease);
    }
    crotch.position.y = crotch0.y + 0.1 * lift;
    crotch.position.z = crotch0.z + 0.02 * lift;
  };
  const prev = pelvis.updateMatrixWorld;
  pelvis.updateMatrixWorld = function (force) { update(); prev.call(this, force); };
  return { sides, signal };
}

// ---------- debug poses ----------
// ?pose=step | stepback | kneeup | squat | sit | relaxed. Angles in degrees: thigh + forward, knee flex, sole + toes up (leg-spec.md
// frames 1, 3, 15). Feet: stance foot is put back on its rest spot and the pelvis follows, like a planted foot.
const LEG_POSES = {
  step: { L: { thigh: 23, knee: 2, sole: 18 }, R: { thigh: -14, knee: 26, sole: -22 }, plant: 'both' },
  stepback: { L: { thigh: -15, knee: 38, sole: -40 }, R: { thigh: 24, knee: 18, sole: 0 }, plant: 'both' },
  kneeup: { L: { thigh: 90, knee: 96, sole: -12 }, R: { thigh: 0, knee: 3, sole: 0 }, plant: 'R' },
  squat: { L: { thigh: 72, knee: 112, sole: 0, out: 9 }, R: { thigh: 72, knee: 112, sole: 0, out: 9 }, plant: 'both' },
  sit: { L: { thigh: 90, knee: 90, sole: 0 }, R: { thigh: 90, knee: 90, sole: 0 }, plant: 'both' },
  relaxed: { L: { thigh: 1, knee: 2, sole: 0, out: 3.5, turn: 12 }, R: { thigh: -1, knee: 4, sole: 0, out: 3.5, turn: 12 }, plant: 'both' },
};
export function legPose(root, name) {
  const P = LEG_POSES[name];
  if (!P) return;
  const X = new THREE.Vector3(1, 0, 0);
  const pelvis = root.getObjectByName('pelvis');
  const rest = {};
  root.updateMatrixWorld(true);
  for (const t of ['L', 'R']) rest[t] = new THREE.Vector3().setFromMatrixPosition(root.getObjectByName('foot' + t).matrixWorld);
  const sgn = { L: 1, R: -1 };
  if (P.tilt) pelvis.quaternion.setFromAxisAngle(X, P.tilt * RAD);
  const pq = pelvis.quaternion.clone().invert();
  for (const t of ['L', 'R']) {
    const p = P[t], s = sgn[t];
    const hip = root.getObjectByName('hip' + t), shin = root.getObjectByName('shin' + t), foot = root.getObjectByName('foot' + t);
    // thigh direction in world: forward swing, then out, then turn out; the pelvis tilt is undone so the angle stays world
    const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), s * (p.turn || 0) * RAD);
    q.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), s * (p.out || 0) * RAD));
    q.multiply(new THREE.Quaternion().setFromAxisAngle(X, -p.thigh * RAD));
    hip.quaternion.copy(pq).multiply(q);
    shin.quaternion.premultiply(new THREE.Quaternion().setFromAxisAngle(X, p.knee * RAD));
    root.updateMatrixWorld(true);
    const parentQ = new THREE.Quaternion();
    foot.parent.getWorldQuaternion(parentQ);
    const want = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), s * (p.turn || 0) * RAD).multiply(new THREE.Quaternion().setFromAxisAngle(X, -p.sole * RAD));
    foot.quaternion.copy(parentQ.invert().multiply(want));
  }
  root.updateMatrixWorld(true);
  const at = {};
  for (const t of ['L', 'R']) at[t] = new THREE.Vector3().setFromMatrixPosition(root.getObjectByName('foot' + t).matrixWorld);
  // Sole height at the lowest point of each foot (heel on a strike, toe on a push).
  const soleDrop = (t) => { const a = P[t].sole * RAD; return a > 0 ? -0.08 * Math.cos(a) - 0.07 * Math.sin(a) : -0.08 * Math.cos(a) + 0.18 * Math.sin(a); };
  const plant = P.plant === 'both' ? ['L', 'R'] : [P.plant];
  const off = new THREE.Vector3();
  let dy = Infinity;
  for (const t of plant) { off.x += (rest[t].x - at[t].x) / plant.length; off.z += (rest[t].z - at[t].z) / plant.length; dy = Math.min(dy, -(at[t].y + soleDrop(t))); }
  off.y = dy === Infinity ? 0 : dy;
  // The head is a sibling of the body, so the whole hero shifts. It is not parented yet: wait for main.js to finish.
  queueMicrotask(() => { root.parent?.position.add(off); });
}
