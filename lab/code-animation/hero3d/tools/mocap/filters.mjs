// Zero-phase low-pass: 2nd order Butterworth run forward and backward. The ends are padded by odd reflection (wrap: true pads
// with the other end instead, for a clip that loops). Forward-backward squares the response: -6 dB at fc, no time shift.
import * as THREE from 'three';

function pass(x, b0, b1, b2, a1, a2) {
  const y = new Array(x.length);
  let x1 = x[0], x2 = x[0], y1 = x[0], y2 = x[0];
  for (let i = 0; i < x.length; i++) {
    const v = b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
    x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v;
  }
  return y;
}

export function lowpass(x, fc, fs, { wrap = false } = {}) {
  const n = x.length, K = Math.tan(Math.PI * fc / fs), nrm = 1 / (1 + Math.SQRT2 * K + K * K);
  const b0 = K * K * nrm, a1 = 2 * (K * K - 1) * nrm, a2 = (1 - Math.SQRT2 * K + K * K) * nrm;
  const pad = Math.min(n - 1, Math.ceil(3 * fs / fc));
  const head = [], tail = [];
  for (let i = pad; i >= 1; i--) head.push(wrap ? x[n - 1 - i] : 2 * x[0] - x[i]);
  for (let i = 1; i <= pad; i++) tail.push(wrap ? x[i] : 2 * x[n - 1] - x[n - 1 - i]);
  const f = pass([...head, ...x, ...tail], b0, 2 * b0, b0, a1, a2).reverse();
  return pass(f, b0, 2 * b0, b0, a1, a2).reverse().slice(pad, pad + n);
}

/** Quaternions as [x, y, z, w] arrays: aligned to one hemisphere, each component filtered, renormalised. Fine for the small
 *  steps between neighbouring frames (nlerp-like), and it keeps the signal in rotation space with no Euler flips. */
export function lowpassQuats(Q, fc, fs, opt) {
  const a = Q.map((q) => [...q]);
  for (let i = 1; i < a.length; i++) {
    const p = a[i - 1], c = a[i];
    if (p[0] * c[0] + p[1] * c[1] + p[2] * c[2] + p[3] * c[3] < 0) for (let k = 0; k < 4; k++) c[k] = -c[k];
  }
  const ch = [0, 1, 2, 3].map((k) => lowpass(a.map((q) => q[k]), fc, fs, opt));
  return a.map((_, i) => { const v = ch.map((c) => c[i]), l = Math.hypot(...v); return v.map((x) => x / l); });
}
export { THREE };
