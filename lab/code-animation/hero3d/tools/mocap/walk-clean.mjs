#!/usr/bin/env node
// The old walk (CMU 35_02, src/walk/walk.json) cleaned -> src/walk/walkClean.json. The old views keep walk.json untouched.
//   node tools/mocap/walk-clean.mjs
// What was measured before touching it (tools/walk-calm.mjs, NOTES.md "Job 3b"): the table itself is smooth (it was already
// low-passed at 3 to 5 Hz in walk-bake.mjs; nothing above the 5th harmonic is larger than 0.06 cm or 0.07 degrees). The
// "vibration" seen in the shot is playback: drawings held on twos under a camera on ones, so the whole figure steps back and
// forth in the frame at 12 Hz. That is fixed by ?cam=held in the shot, not by filtering this data, which would only cost character.
// Cleaned here: the strike jolt in the pelvis height (below), and through flat stance the foot roll rings by up to 0.8 degrees around zero (the low-pass on a
// dead zone), flipping the foot between "heel pivot" and "ball pivot" every frame. Those frames become truly flat.
import fs from 'node:fs';
const d = JSON.parse(fs.readFileSync('src/walk/walk.json', 'utf8'));
const N = d.N, EPS = 1.0 * Math.PI / 180, step = d.v / d.fps;
let flat = 0;
for (const k of ['L', 'R']) {
  const rows = d.legs[k];
  const isFlat = rows.map((r) => r[6] !== 0 && Math.abs(r[3]) < EPS);
  const ref = rows.reduce((m, r, i) => (isFlat[i] && Math.abs(r[3]) < Math.abs(rows[m][3]) ? i : m), isFlat.indexOf(true));
  for (let i = 0; i < N; i++) {
    if (!isFlat[i]) continue;
    let n = i - ref; if (n > N / 2) n -= N; if (n < -N / 2) n += N; // frames from the reference, the short way round
    rows[i] = [rows[ref][0], rows[ref][1], +(rows[ref][2] - step * n).toFixed(5), 0, 0, 0, 2];
    flat++;
  }
}
// Pelvis height: at each heel strike the hips drop 4.7 cm inside 4 frames and rebound (a 4th harmonic of 0.45 cm), and the
// chest, shoulders and head ride it: a small jolt on every step. Only the first 3 harmonics of the height are kept (the bob
// itself), then the curve is lowered until it is nowhere above the old one, so no leg is asked to reach further than it did.
{
  const y = d.pelvis.map((r) => r[1]), m = y.reduce((a, b) => a + b, 0) / N, sm = new Array(N).fill(m);
  for (let h = 1; h <= 3; h++) {
    let a = 0, b = 0;
    for (let i = 0; i < N; i++) { a += y[i] * Math.cos((2 * Math.PI * h * i) / N); b += y[i] * Math.sin((2 * Math.PI * h * i) / N); }
    for (let i = 0; i < N; i++) sm[i] += (2 / N) * (a * Math.cos((2 * Math.PI * h * i) / N) + b * Math.sin((2 * Math.PI * h * i) / N));
  }
  const down = Math.max(...sm.map((v, i) => v - y[i]));
  d.pelvis.forEach((r, i) => { r[1] = +(sm[i] - down).toFixed(5); });
  console.log(`pelvis height: 3 harmonics kept, lowered ${(down * 100).toFixed(2)} cm; bob ${((Math.max(...y) - Math.min(...y)) * 100).toFixed(1)} -> ${((Math.max(...sm) - Math.min(...sm)) * 100).toFixed(1)} cm`);
}
d.source = d.source + ', cleaned (tools/mocap/walk-clean.mjs)';
fs.writeFileSync('src/walk/walkClean.json', JSON.stringify(d));
console.log(`wrote src/walk/walkClean.json: ${flat} stance frames made truly flat`);
for (const k of ['L', 'R']) console.log(k, 'stance', d.legs[k].map((r) => r[6]).join(''));
