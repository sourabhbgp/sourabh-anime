// Reads a cloth-scan JSON. Jitter = high-frequency residual: a point minus its own 5-frame smooth, in px of the mocap frame.
// Usage: node tools/cloth-report.mjs scan.json
import fs from 'node:fs';

const PX = 1 / 0.00075;
const K = [1, 4, 6, 4, 1].map((v) => v / 16);
const hf = (X) => X.map((p, f) => {
  let d = 0;
  for (let a = 0; a < 3; a++) {
    let s = 0;
    for (let k = -2; k <= 2; k++) s += K[k + 2] * X[(f + k + X.length) % X.length][a];
    d += (p[a] - s) ** 2;
  }
  return Math.sqrt(d) * PX;
});
const stats = (h) => {
  const s = [...h].sort((a, b) => a - b);
  return { rms: Math.sqrt(h.reduce((a, v) => a + v * v, 0) / h.length), p99: s[Math.floor(s.length * 0.99)], max: s[s.length - 1], at: h.indexOf(s[s.length - 1]) };
};
const pad = (s, n) => String(s).padEnd(n);
const num = (v) => v.toFixed(2).padStart(7);
const d = JSON.parse(fs.readFileSync(process.argv[2]));
const col = (A, i) => A.map((r) => r[i]);
export const out = {};
console.log(pad('joint', 18), '    rms     p99     max   at');
d.joints.forEach((n, i) => { const s = stats(hf(col(d.B, i))); out[n] = s; console.log(pad(n, 18), num(s.rms), num(s.p99), num(s.max), String(s.at).padStart(4)); });
console.log('\n' + pad('cloth point', 18), '    rms     p99     max   at   flips/s');
d.names.forEach((n, i) => {
  const X = col(d.P, i), s = stats(hf(X));
  let fl = 0;
  for (let f = 2; f < X.length; f++) {
    const a = [0, 1, 2].map((k) => X[f - 1][k] - X[f - 2][k]), b = [0, 1, 2].map((k) => X[f][k] - X[f - 1][k]);
    const big = (v) => Math.hypot(...v) * PX > 0.5;
    if (big(a) && big(b) && a[0] * b[0] + a[1] * b[1] + a[2] * b[2] < 0) fl++;
  }
  console.log(pad(n, 18), num(s.rms), num(s.p99), num(s.max), String(s.at).padStart(4), (fl / (X.length / d.fps)).toFixed(1).padStart(7));
});
console.log();
['inkL', 'inkR', 'pitL', 'pitR'].forEach((n, i) => {
  const o = col(d.R, i);
  let rev = 0, mid = 0, cross = 0, mx = 0;
  for (let f = 1; f < o.length; f++) {
    mx = Math.max(mx, Math.abs(o[f] - o[f - 1]));
    if (o[f] > 0.02 && o[f] < 0.98) mid++;
    if ((o[f] > 0.5) !== (o[f - 1] > 0.5)) cross++;
    if (f > 1 && (o[f] - o[f - 1]) * (o[f - 1] - o[f - 2]) < -1e-6) rev++;
  }
  console.log(`${n} opacity: mid-fade frames ${mid}, direction reversals ${rev}, biggest step/frame ${mx.toFixed(2)}, half-way crossings ${cross}`);
});
['L', 'R'].forEach((n, i) => {
  const a = col(d.R, 4 + i);
  if (a[0] == null) return;
  let mx = 0, c6 = 0, c10 = 0;
  for (let f = 1; f < a.length; f++) { mx = Math.max(mx, Math.abs(a[f] - a[f - 1])); if ((a[f] > 0.6) !== (a[f - 1] > 0.6)) c6++; if ((a[f] > 1) !== (a[f - 1] > 1)) c10++; }
  console.log(`angle${n}: ${Math.min(...a).toFixed(2)} to ${Math.max(...a).toFixed(2)} rad, biggest step ${mx.toFixed(3)}, frames in 0.45-1.15 ${a.filter((v) => v > 0.45 && v < 1.15).length}, crossings 0.6: ${c6}, 1.0: ${c10}`);
});
