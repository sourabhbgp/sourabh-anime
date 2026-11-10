// node refsurvey.mjs <hero3d dir> <out.json> file.bvh ...
const [H, OUT, ...files] = process.argv.slice(2);
const { readBVH, fk } = await import(H + '/tools/mocap/bvh.mjs');
import fs from 'node:fs';
const MAP = {
  cmu: { hip: 'Hips', chest: 'Spine1', neck: 'Neck', head: 'Head', L: ['LeftUpLeg', 'LeftLeg', 'LeftFoot', 'LeftToeBase'], R: ['RightUpLeg', 'RightLeg', 'RightFoot', 'RightToeBase'], LA: ['LeftArm', 'LeftForeArm', 'LeftHand'], RA: ['RightArm', 'RightForeArm', 'RightHand'] },
  sty: { hip: 'Hips', chest: 'Chest4', neck: 'Neck', head: 'Head', L: ['LeftHip', 'LeftKnee', 'LeftAnkle', 'LeftToe'], R: ['RightHip', 'RightKnee', 'RightAnkle', 'RightToe'], LA: ['LeftShoulder', 'LeftElbow', 'LeftWrist'], RA: ['RightShoulder', 'RightElbow', 'RightWrist'] },
};
const res = {};
for (const file of files) {
  const b = readBVH(file), m = b.byName.LeftUpLeg !== undefined ? MAP.cmu : MAP.sty;
  const names = [m.hip, m.chest, m.neck, m.head, ...m.L, ...m.R, ...m.LA, ...m.RA]; // 0 hip 1 chest 2 neck 3 head 4-7 L leg 8-11 R leg 12-14 LA 15-17 RA
  const idx = names.map((n) => b.byName[n]);
  const step = Math.max(1, Math.round(1 / 30 / b.dt)), dt = b.dt * step;
  const F = [];
  for (let f = 0; f < b.n; f += step) { const { P } = fk(b, f); F.push(idx.map((k) => [P[k].x, P[k].y, P[k].z])); }
  const n = F.length, leg = Math.hypot(...F[0][4].map((v, i) => v - F[0][5][i])) + Math.hypot(...F[0][5].map((v, i) => v - F[0][6][i]));
  // straightest fast window of W seconds
  const W = Math.round(3.2 / dt); let best = null;
  const seg = F.map((p, i) => i ? Math.hypot(p[0][0] - F[i - 1][0][0], p[0][2] - F[i - 1][0][2]) : 0), cum = [0]; seg.forEach((s, i) => { if (i) cum.push(cum[i - 1] + s); });
  const SK=(process.env.SKIP||'').split(',').filter(Boolean).map(r=>r.split('-').map(Number));
  for (let a = 0; a + W < n; a += 3) {
    if (SK.some(([p,q])=>a*dt<q&&(a+W)*dt>p)) continue;
    const d = Math.hypot(F[a + W][0][0] - F[a][0][0], F[a + W][0][2] - F[a][0][2]), path = cum[a + W] - cum[a];
    // worst sideways deviation from the chord
    const ux = (F[a + W][0][0] - F[a][0][0]) / d, uz = (F[a + W][0][2] - F[a][0][2]) / d; let dev = 0;
    for (let i = a; i <= a + W; i += 2) dev = Math.max(dev, Math.abs((F[i][0][0] - F[a][0][0]) * -uz + (F[i][0][2] - F[a][0][2]) * ux));
    const score = d / leg - 6 * dev / leg;
    if (d / (W * dt) > 0.6 * leg && (!best || score > best.score)) best = { a, score, d, path, dev, ux, uz };
  }
  if (!best) { res[file] = { err: 'no straight window' }; continue; }
  const { a, ux, uz } = best, v = best.d / (W * dt);
  const loc = (p, h) => [(p[0] - h[0]) * ux + (p[2] - h[2]) * uz, p[1], (p[0] - h[0]) * -uz + (p[2] - h[2]) * ux]; // fwd, up, side
  const L = []; for (let i = a; i <= a + W; i++) L.push(F[i].map((p) => loc(p, F[i][0])));
  // heel strikes: ankle forward of hip peaks
  const strikes = (k) => { const s = []; for (let i = 1; i < L.length - 1; i++) if (L[i][k][0] > L[i - 1][k][0] && L[i][k][0] >= L[i + 1][k][0] && L[i][k][0] > 0.15 * leg) { if (!s.length || i - s[s.length - 1] > 0.5 / dt) s.push(i); } return s; };
  const sl = strikes(6), sr = strikes(10);
  const cyc = sl.slice(1).map((t, i) => (t - sl[i]) * dt), T = cyc.reduce((x, y) => x + y, 0) / (cyc.length || 1);
  const ang = (p, q, r) => { const u = p.map((x, i) => x - q[i]), w = r.map((x, i) => x - q[i]); return Math.acos(u.reduce((s, x, i) => s + x * w[i], 0) / Math.hypot(...u) / Math.hypot(...w)) * 180 / Math.PI; };
  const rng = (arr) => Math.max(...arr) - Math.min(...arr);
  const c0 = sl[0], c1 = sl[1] ?? L.length - 1, C = L.slice(c0, c1 + 1), Cabs = F.slice(a + c0, a + c1 + 1);
  const knee = [...sl.map((i) => 180 - ang(L[i][4], L[i][5], L[i][6])), ...sr.map((i) => 180 - ang(L[i][8], L[i][9], L[i][10]))];
  const yaw = (p, q) => Math.atan2(p[0] - q[0], p[2] - q[2]) * 180 / Math.PI;
  const out = {
    fps: (1 / b.dt).toFixed(0), dur: +(b.n * b.dt).toFixed(1), window: [+(a * dt).toFixed(2), +((a + W) * dt).toFixed(2)], dev_pct: +(best.dev / leg * 100).toFixed(1),
    speed_legs_s: +(v / leg).toFixed(2), cycle_s: +T.toFixed(2), cycles: cyc.map((c) => +c.toFixed(2)), stride_legs: +(v * T / leg).toFixed(2),
    hip_bob_pct: +(rng(C.map((p) => p[0][1])) / leg * 100).toFixed(1), head_bob_pct: +(rng(C.map((p) => p[3][1])) / leg * 100).toFixed(1),
    hip_sway_pct: +(rng(Cabs.map((p) => (p[0][0] - Cabs[0][0][0]) * -uz + (p[0][2] - Cabs[0][0][2]) * ux)) / leg * 100).toFixed(1),
    knee_bend_at_strike_deg: knee.map((k) => +k.toFixed(0)),
    wristL_swing_pct: +(rng(C.map((p) => p[14][0] - p[1][0])) / leg * 100).toFixed(0), wristR_swing_pct: +(rng(C.map((p) => p[17][0] - p[1][0])) / leg * 100).toFixed(0),
    wrist_out_pct: +(C.reduce((s, p) => s + (Math.abs(p[14][2] - p[1][2]) + Math.abs(p[17][2] - p[1][2])) / 2, 0) / C.length / leg * 100).toFixed(0),
    elbow_bend_mean_deg: +(C.reduce((s, p) => s + (180 - ang(p[12], p[13], p[14])) / 2 + (180 - ang(p[15], p[16], p[17])) / 2, 0) / C.length).toFixed(0),
    chest_lean_deg: +(C.reduce((s, p) => s + Math.atan2(p[2][0] - p[0][0], p[2][1] - p[0][1]), 0) / C.length * 180 / Math.PI).toFixed(1),
    shoulder_twist_deg: +rng(C.map((p) => yaw(p[12], p[15]))).toFixed(0), pelvis_twist_deg: +rng(C.map((p) => yaw(p[4], p[8]))).toFixed(0),
    step_width_pct: +(Math.abs(C.reduce((s, p) => s + p[6][2] - p[10][2], 0) / C.length) / leg * 100).toFixed(0),
    toe_out_deg: +(C.reduce((s, p) => s + Math.abs(Math.atan2(p[7][2] - p[6][2], p[7][0] - p[6][0])) , 0) / C.length * 180 / Math.PI).toFixed(0),
  };
  // 12 poses over one cycle
  const poses = []; for (let k = 0; k < 12; k++) { const i = Math.round(c0 + (c1 - c0) * k / 12); poses.push(L[i].map((p) => [p[0] / leg, (p[1]) / leg, p[2] / leg])); }
  res[file.split('/').pop().replace('.bvh', '')+(process.env.TAG||'')] = { ...out, poses };
  console.log(file.split('/').pop(), JSON.stringify(out));
}
fs.writeFileSync(OUT, JSON.stringify(res));
