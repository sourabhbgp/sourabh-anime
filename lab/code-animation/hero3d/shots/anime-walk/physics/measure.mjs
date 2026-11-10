// Walk physics check: measures a walk on the real rig against shots/anime-walk/physics/RULEBOOK.md and prints every rule as
// PASS, FAIL, INFO or NOT MEASURED, with the number. Read-only: it loads the live page headless and reads bone matrices.
//
//   node shots/anime-walk/physics/measure.mjs                 export + judge the three walks (needs Vite on 5181, already running)
//   node shots/anime-walk/physics/measure.mjs proud old       only these (names: proud, old, clean, or name=&query, e.g. twos=&timing=twos)
//   node shots/anime-walk/physics/measure.mjs --from data     judge only, from the JSON already in physics/data/
//
// Each walk is read twice: DENSE (&dense=1, every sample of the cycle, no holds) for the gait rules, and SHIPPED (the timing the
// shot plays, on threes or twos) for the drawing rules: overlap of hair and cloth, contact drawing, spacing.
// Limits come from the sources in RULEBOOK.md and were written before the first run, with three changes made after it, all listed
// in RULEBOOK.md ("How to read the tables"): V4 re-derived, S1 re-based on the walk table, V6 turned from info into a rule.
// Do not tune a limit to make a walk pass or fail.
// Own maths on purpose: it does not import tools/walk-calm.mjs or tools/walk-phase.mjs (another job edits those).
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../../..');
const DATA = path.join(HERE, 'data');
const WALKS = { proud: '', proudheld: '&cam=held', old: '&old=1', clean: '&walk=clean', cleanheld: '&walk=clean&cam=held' };
const LABEL = { proud: 'Proud (100STYLE, on threes, camera on ones: what ?shot=anime-walk plays)', proudheld: 'Proud, camera on the drawings (?cam=held, the compare page)', old: 'old (CMU 35_02, on twos, camera on ones: the walk Sourabh saw vibrate)', clean: 'clean (job 3b: CMU 35_02 cleaned), camera on ones', cleanheld: 'clean, camera on the drawings (?cam=held, the compare page)' };
const NODES = ['pelvis', 'chest', 'neck', 'head', 'shoulderL', 'shoulderR', 'upperArmL', 'upperArmR', 'forearmL', 'forearmR', 'handL', 'handR',
  'thighL', 'thighR', 'shinL', 'shinR', 'footL', 'footR', 'footRollL', 'footRollR', 'slipperL', 'slipperR', 'sleeveLagL', 'sleeveLagR', 'shortsLegL', 'shortsLegR', 'teeLift'];

// ---------------------------------------------------------------- limits (sources: RULEBOOK.md, section "Sources")
const L = {
  bobPct: [1.0, 3.0], // pelvis up and down, peak to peak, % of height. Real 2.7 to 4.8 cm (Orendurff 2004); anime ref 2% (308866)
  bobLowAfterStrike: [0, 15], // lowest point, % of cycle after a heel strike (double support)
  bobHighAfterStrike: [20, 40], // highest point, % of cycle after a heel strike (mid stance, passing)
  swayPct: [1.5, 6.0], // pelvis side to side, % of height. Real 3.9 to 7.0 cm (Orendurff 2004); anime ref 6% on a slow stroll
  pelvisYaw: [4, 14], // hip line turn, peak to peak, degrees (textbook about 4 each side)
  pelvisRoll: [3, 12], // hip line drop, peak to peak, degrees (textbook about 5 each side)
  pelvisPitch: [0, 6],
  shoulderYaw: [3, 14], // shoulder line turn, peak to peak, degrees
  shoulderRoll: [0, 6], // shoulders stay level
  thoraxPhaseMin: 60, // shoulder line against hip line, relative phase, degrees. Real about 100 (SD 39) at 1.1 m/s; 180 = full opposite
  headBobRatio: [0.7, 1.3], // head bob / pelvis bob: the head rides the body, it does not add its own bounce
  headRot: 6, // head yaw, pitch, roll in space, peak to peak, degrees ("within a few degrees", Pozzo 1990)
  headSwayPct: 6,
  armCorr: -0.7, // (handL - handR) forward against (footL - footR) forward: -1 = opposite arm and leg
  armPhaseMin: 150,
  armSwing: [15, 45], // upper arm front to back, degrees
  armAsym: 0.35, // left against right swing, share
  elbowMin: 3, elbowMax: 60, // never locked, never a marching forearm
  kneeStrike: [0, 10], kneeLoad: [10, 25], kneeSwing: [55, 70], stancePct: [58, 64],
  footStrikePitch: [10, 30], // toes up at heel strike, degrees
  footOffPitch: 25, // heel raised at least this much on the last stance sample, degrees
  toeOut: [0, 15], stepWidthPct: [3, 9], // % of height (about 5 to 15 cm)
  slideCm: 0.5, floorCm: -0.3,
  stepTimeAsym: 4, kneeLoadAsym: 8, bobLowAsymCm: 0.5,
  shakeCm: 0.15, shakeDeg: 0.5, // what is left above the 4th harmonic of the cycle (about 3.5 Hz), RMS. 0.15 cm is half a pixel at shot size
  rev: { bob: 4, sway: 2, rot: 4 }, // direction changes allowed per cycle: a bob has 2 ups and 2 downs, a sway 1 left and 1 right
  quietShare: 0.4, // head travel per cycle against hand travel. Real: head path about 4 x bob + 2 x sway = 25 cm, hand path 2 x (20 to 35% of height) = 70 to 120 cm, so 0.2 to 0.36
  spacing: 1.6, // biggest against smallest forward gap between drawings
  holdDriftPx: 1, // a held drawing is held on screen: move of the figure in the frame between two frames of one hold, px
  hair: { fringe: [0.5, 4], top: [1, 6], side: [1.5, 8], back: [1.5, 8] }, // clump swing against the head, peak to peak, degrees
  hairLag: [1, 2], // drawings late
  hemCm: [0.5, 3], sleeveDeg: [2, 12], slipperOpen: 0.5, slipperClosed: 0.15, // slipper: lag value of the walk table, 0 = on the foot, 1 = hanging
};

// ---------------------------------------------------------------- export (in the page)
async function exportWalk(page, query) {
  await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1&plain=1&nofinish=1${query}`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 60000 });
  return page.evaluate((NODES) => {
    const sh = window.__shot, hero = sh.hero, r5 = (v) => Math.round(v * 1e5) / 1e5;
    const node = Object.fromEntries(NODES.map((n) => [n, hero.getObjectByName(n)]));
    const clumps = []; hero.getObjectByName('hair').traverse((o) => { if (o.userData && o.userData.tip) clumps.push(o); });
    const rows = [];
    for (let f = 0; f < window.__clip.frames; f++) {
      window.__seek((f + 0.01) / 24);
      hero.updateMatrixWorld(true);
      const d = sh.drawingAt(f), z0 = hero.position.z, r = { f, D: d.D, sample: d.sample, z: r5(z0), n: {}, tip: {}, st: {}, knee: {}, sole: {} };
      for (const n of NODES) {
        const o = node[n]; if (!o) continue;
        const e = o.matrixWorld.elements, s = [Math.hypot(e[0], e[1], e[2]), Math.hypot(e[4], e[5], e[6]), Math.hypot(e[8], e[9], e[10])];
        r.n[n] = [e[12], e[13], e[14] - z0, e[0] / s[0], e[1] / s[0], e[2] / s[0], e[4] / s[1], e[5] / s[1], e[6] / s[1], e[8] / s[2], e[9] / s[2], e[10] / s[2]].map(r5);
      }
      for (const c of clumps) { // root and tip of each hair clump, world
        const e = c.matrixWorld.elements, t = c.userData.tip;
        r.tip[c.name] = [e[12], e[13], e[14] - z0, e[0] * t.x + e[4] * t.y + e[8] * t.z + e[12], e[1] * t.x + e[5] * t.y + e[9] * t.z + e[13], e[2] * t.x + e[6] * t.y + e[10] * t.z + e[14] - z0].map(r5);
      }
      for (const k of ['L', 'R']) {
        const so = sh.sole(k);
        r.st[k] = sh.stance(k, f); r.knee[k] = r5(sh.knee(k));
        const M = sh.walk.M, row = sh.data && sh.data.legs && sh.data.legs[k][((d.sample % M) + M) % M]; (r.lag = r.lag || {})[k] = row ? r5(row[5]) : null; // slipper lag as the walk table asks for it (0 on the foot, 1 hanging)
        r.sole[k] = { heel: so.heel.world.map((v, i) => r5(i === 2 ? v - z0 : v)), ball: so.ball.world.map((v, i) => r5(i === 2 ? v - z0 : v)), heelW: so.heel.world.map(r5), ballW: so.ball.world.map(r5) };
      }
      const tl = node.teeLift; r.tee = tl ? [r5(tl.scale.y), r5(tl.position.x), r5(tl.position.y)] : null;
      r.px = sh.point(r.n.pelvis[0], r.n.pelvis[1], r.n.pelvis[2] + z0).map(r5); // pelvis on screen
      r.gpx = sh.ground(0, z0).map(r5); // his ground spot on screen
      rows.push(r);
    }
    return { walk: sh.walk, H: sh.S && sh.S.H, camMode: sh.camMode || 'ones', rows };
  }, NODES);
}

// ---------------------------------------------------------------- maths
const D = 180 / Math.PI;
const mean = (a) => a.reduce((s, v) => s + v, 0) / a.length;
const rms = (a) => Math.sqrt(mean(a.map((v) => v * v)));
const p2p = (a) => Math.max(...a) - Math.min(...a);
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const len = (a) => Math.hypot(a[0], a[1], a[2]);
const ang = (a, b) => Math.acos(Math.max(-1, Math.min(1, dot(a, b) / (len(a) * len(b))))) * D;
const fx = (v, d = 1) => (Number.isFinite(v) ? v.toFixed(d) : 'n/a');
/** harmonic h of a cyclic series: amplitude and phase (radians) */
function harm(x, h) {
  const n = x.length; let a = 0, b = 0;
  for (let i = 0; i < n; i++) { a += x[i] * Math.cos((2 * Math.PI * h * i) / n); b += x[i] * Math.sin((2 * Math.PI * h * i) / n); }
  return { a: (2 * a) / n, b: (2 * b) / n, amp: (2 / n) * Math.hypot(a, b), ph: Math.atan2(b, a) };
}
/** what is left of a cyclic series after its mean and first H harmonics */
function resid(x, H = 4) {
  const n = x.length, m = mean(x), out = x.map((v) => v - m);
  for (let h = 1; h <= Math.min(H, Math.floor((n - 1) / 2)); h++) {
    const k = harm(x, h);
    for (let i = 0; i < n; i++) out[i] -= k.a * Math.cos((2 * Math.PI * h * i) / n) + k.b * Math.sin((2 * Math.PI * h * i) / n);
  }
  return out;
}
/** relative phase of the first harmonics of two cyclic series, 0 (together) to 180 (opposite), degrees */
function relPhase(x, y) { let d = Math.abs(harm(x, 1).ph - harm(y, 1).ph) * D; d %= 360; return d > 180 ? 360 - d : d; }
function corr(a, b) { const ma = mean(a), mb = mean(b); return a.reduce((s, v, i) => s + (v - ma) * (b[i] - mb), 0) / Math.sqrt(a.reduce((s, v) => s + (v - ma) ** 2, 0) * b.reduce((s, v) => s + (v - mb) ** 2, 0) || 1); }
/** direction changes over one cycle, ignoring moves smaller than dead. A clean sine gives 2, a two-beat bob gives 4. */
function reversals(x, dead) {
  const n = x.length, i0 = x.indexOf(Math.min(...x)); let dir = 1, anchor = x[i0], count = 0;
  for (let i = 1; i <= n; i++) {
    const v = x[(i0 + i) % n];
    if (dir > 0) { if (v > anchor) anchor = v; else if (anchor - v > dead) { count++; dir = -1; anchor = v; } }
    else if (v < anchor) anchor = v; else if (v - anchor > dead) { count++; dir = 1; anchor = v; }
  }
  return count + (dir < 0 ? 1 : 0); // the turn at the lowest point closes the loop
}
/** cyclic lag (in samples, 0..max) at which y best follows x, by absolute correlation */
function bestLag(x, y, max) {
  let best = { lag: 0, c: 0 };
  for (let l = 0; l <= max; l++) { const c = corr(x, y.map((_, i) => y[(i + l) % y.length])); if (Math.abs(c) > Math.abs(best.c) + 1e-9) best = { lag: l, c }; }
  return best;
}
const relRot = (a, b) => { // angle between two world rotations (rows 3..11 of a node record), degrees
  const tr = a[3] * b[3] + a[4] * b[4] + a[5] * b[5] + a[6] * b[6] + a[7] * b[7] + a[8] * b[8] + a[9] * b[9] + a[10] * b[10] + a[11] * b[11];
  return Math.acos(Math.max(-1, Math.min(1, (tr - 1) / 2))) * D;
};
const euler = (m) => ({ yaw: Math.atan2(m[9], m[11]) * D, pitch: Math.asin(Math.max(-1, Math.min(1, -m[10]))) * D, roll: Math.asin(Math.max(-1, Math.min(1, m[4]))) * D });
const unwrap = (a) => { const o = [a[0]]; for (let i = 1; i < a.length; i++) { let v = a[i]; while (v - o[i - 1] > 180) v -= 360; while (v - o[i - 1] < -180) v += 360; o.push(v); } return o; };

// ---------------------------------------------------------------- judge
function cycleOf(exp) { // one whole cycle of drawings
  const nD = exp.walk.samples.length, draws = exp.rows.filter((r, i) => i === 0 || r.D !== exp.rows[i - 1].D);
  return draws.length >= nD ? draws.slice(0, nD) : null;
}
function judge(name, dense, ship) {
  const out = [], add = (id, part, rule, verdict, value, limit) => out.push({ id, part, rule, verdict, value, limit });
  const inR = (v, r) => v >= r[0] && v <= r[1], pf = (ok) => (ok ? 'PASS' : 'FAIL');
  const c = cycleOf(dense);
  if (!c) { add('X0', 'all', 'one whole cycle in the dense export', 'NOT MEASURED', 'cycle longer than the shot', ''); return { out, info: {} }; }
  const n = c.length, P = (nm) => c.map((r) => r.n[nm]), col = (nm, i) => c.map((r) => r.n[nm][i]);
  const legLen = len(sub(c[0].n.thighL, c[0].n.shinL)) + len(sub(c[0].n.shinL, c[0].n.footL));
  const H = dense.H || 1.72, cm = 100, pct = (m) => (m / H) * 100;
  const T = dense.walk.name.startsWith('old') || dense.walk.name.startsWith('clean') ? dense.walk.M / 24 : 1.25; // seconds per cycle as performed
  const side = Math.sign(mean(col('footL', 0)) - mean(col('footR', 0))) || 1; // +1: his left is +x
  const pctOf = (i) => (((i % n) + n) % n / n) * 100;
  // heel strikes: first stance sample after swing
  const strike = {}, off = {};
  for (const k of ['L', 'R']) for (let i = 0; i < n; i++) { const a = c[(i + n - 1) % n].st[k], b = c[i].st[k]; if (a === 0 && b !== 0) strike[k] = i; if (a !== 0 && b === 0) off[k] = (i + n - 1) % n; }
  const info = { n, T, legLen, H, side, strike, off };
  if (strike.L === undefined || strike.R === undefined) { add('X0', 'all', 'heel strikes found', 'NOT MEASURED', 'no stance labels', ''); return { out, info }; }
  const after = (k, p) => (strike[k] + Math.round((p / 100) * n)) % n; // index p% of the cycle after foot k strikes
  const win = (k, p0, p1) => { const a = []; for (let i = Math.round((p0 / 100) * n); i <= Math.round((p1 / 100) * n); i++) a.push((strike[k] + i) % n); return a; };

  // ---- pelvis
  const py = col('pelvis', 1), pxs = col('pelvis', 0).map((v) => v * side);
  const bob = p2p(py);
  add('P1', 'pelvis', 'bob: up and down, peak to peak, % of height', pf(inR(pct(bob), L.bobPct)), `${fx(pct(bob), 2)}% (${fx(bob * cm)} cm)`, L.bobPct.join(' to '));
  const lows = [], highs = [], lowY = {};
  for (const k of ['L', 'R']) {
    const w = win(k, 0, 45), ys = w.map((i) => py[i]);
    const iLo = w[ys.indexOf(Math.min(...ys.slice(0, Math.ceil(ys.length * 0.5))))], iHi = w[ys.indexOf(Math.max(...ys))];
    lows.push(pctOf(iLo - strike[k])); highs.push(pctOf(iHi - strike[k])); lowY[k] = py[iLo];
  }
  add('P2', 'pelvis', 'lowest just after each heel strike, % of cycle after the strike (L, R)', pf(lows.every((v) => inR(v, L.bobLowAfterStrike))), lows.map((v) => fx(v, 0)).join(', '), L.bobLowAfterStrike.join(' to '));
  add('P3', 'pelvis', 'highest at passing, % of cycle after the strike (L, R)', pf(highs.every((v) => inR(v, L.bobHighAfterStrike))), highs.map((v) => fx(v, 0)).join(', '), L.bobHighAfterStrike.join(' to '));
  const h1 = harm(py, 1).amp, h2 = harm(py, 2).amp;
  add('P4', 'pelvis', 'bob is two even beats a cycle (2nd harmonic bigger than the 1st)', pf(h2 > h1), `2nd ${fx(h2 * cm, 2)} cm, 1st ${fx(h1 * cm, 2)} cm`, '2nd > 1st');
  const sway = p2p(pxs);
  add('P5', 'pelvis', 'sway: side to side, peak to peak, % of height', pf(inR(pct(sway), L.swayPct)), `${fx(pct(sway), 2)}% (${fx(sway * cm)} cm)`, L.swayPct.join(' to '));
  const mx = mean(pxs), overL = mean(win('L', 20, 40).map((i) => pxs[i])) - mx, overR = mean(win('R', 20, 40).map((i) => pxs[i])) - mx;
  add('P6', 'pelvis', 'sways over the standing leg (cm toward it at mid stance: L, R)', pf(overL > 0 && overR < 0), `${fx(overL * cm)}, ${fx(-overR * cm)}`, 'both > 0');
  const hipDx = c.map((r) => (r.n.thighL[0] - r.n.thighR[0]) * side), hipYaw = c.map((r, i) => Math.atan2(r.n.thighL[2] - r.n.thighR[2], hipDx[i]) * D); // + = left hip forward
  const hipRoll = c.map((r, i) => Math.atan2(r.n.thighL[1] - r.n.thighR[1], hipDx[i]) * D); // + = left hip higher
  add('P7', 'pelvis', 'turn: hip line yaw, peak to peak, degrees', pf(inR(p2p(hipYaw), L.pelvisYaw)), fx(p2p(hipYaw)), L.pelvisYaw.join(' to '));
  const yawM = mean(hipYaw), yL = hipYaw[strike.L] - yawM, yR = hipYaw[strike.R] - yawM;
  add('P8', 'pelvis', 'the hip of the leading leg is forward at its heel strike (degrees: L, R)', pf(yL > 0 && yR < 0), `${fx(yL)}, ${fx(-yR)}`, 'both > 0');
  add('P9', 'pelvis', 'drop: hip line roll, peak to peak, degrees', pf(inR(p2p(hipRoll), L.pelvisRoll)), fx(p2p(hipRoll)), L.pelvisRoll.join(' to '));
  const rM = mean(hipRoll), dL = mean(win('L', 10, 30).map((i) => hipRoll[i])) - rM, dR = mean(win('R', 10, 30).map((i) => hipRoll[i])) - rM;
  add('P10', 'pelvis', 'the hip of the swinging leg drops in early stance (degrees: on L stance, on R stance)', pf(dL > 0 && dR < 0), `${fx(dL)}, ${fx(-dR)}`, 'both > 0');
  const pe = P('pelvis').map(euler), pPitch = p2p(pe.map((e) => e.pitch));
  add('P11', 'pelvis', 'forward and back tilt, peak to peak, degrees', pf(inR(pPitch, L.pelvisPitch)), fx(pPitch), L.pelvisPitch.join(' to '));

  // ---- chest and shoulders
  const shDx = c.map((r) => (r.n.upperArmL[0] - r.n.upperArmR[0]) * side), shYaw = c.map((r, i) => Math.atan2(r.n.upperArmL[2] - r.n.upperArmR[2], shDx[i]) * D);
  const shRoll = c.map((r, i) => Math.atan2(r.n.upperArmL[1] - r.n.upperArmR[1], shDx[i]) * D);
  add('C1', 'shoulders', 'turn: shoulder line yaw, peak to peak, degrees', pf(inR(p2p(shYaw), L.shoulderYaw)), fx(p2p(shYaw)), L.shoulderYaw.join(' to '));
  const tph = relPhase(hipYaw, shYaw);
  add('C2', 'shoulders', 'shoulders turn against the hips: relative phase, degrees (180 = fully opposite)', pf(tph >= L.thoraxPhaseMin), `${fx(tph, 0)} (correlation ${fx(corr(hipYaw, shYaw), 2)})`, `>= ${L.thoraxPhaseMin}`);
  const syM = mean(shYaw), sL = shYaw[strike.L] - syM, sR = shYaw[strike.R] - syM;
  add('C3', 'shoulders', 'the shoulder on the leading leg side is back at its heel strike (degrees back: L, R). Craft rule; real gait is looser', pf(sL < 0 && sR > 0), `${fx(-sL)}, ${fx(sR)}`, 'both > 0');
  add('C4', 'shoulders', 'shoulders stay level: shoulder line roll, peak to peak, degrees', pf(inR(p2p(shRoll), L.shoulderRoll)), fx(p2p(shRoll)), `<= ${L.shoulderRoll[1]}`);
  const ce = P('chest').map(euler), cYaw = p2p(unwrap(ce.map((e) => e.yaw))), cPitch = p2p(ce.map((e) => e.pitch));
  add('C5', 'chest', 'chest pitch (nodding forward and back), peak to peak, degrees', pf(cPitch <= 4), fx(cPitch), '<= 4');

  // ---- head and neck
  const hy = col('head', 1), hx = col('head', 0).map((v) => v * side), he = P('head').map(euler);
  const hYaw = p2p(unwrap(he.map((e) => e.yaw))), hPitch = p2p(he.map((e) => e.pitch)), hRoll = p2p(he.map((e) => e.roll));
  add('H1', 'head', 'bob rides the body: head bob / pelvis bob', pf(inR(p2p(hy) / bob, L.headBobRatio)), `${fx(p2p(hy) / bob, 2)} (head ${fx(p2p(hy) * cm)} cm, ${fx(pct(p2p(hy)), 2)}% of height)`, L.headBobRatio.join(' to '));
  add('H2', 'head', 'no shake: yaw / pitch / roll in space, peak to peak, degrees', pf(Math.max(hYaw, hPitch, hRoll) <= L.headRot), `${fx(hYaw)} / ${fx(hPitch)} / ${fx(hRoll)}`, `each <= ${L.headRot}`);
  add('H3', 'head', 'side sway, peak to peak, % of height', pf(pct(p2p(hx)) <= L.headSwayPct), `${fx(pct(p2p(hx)), 2)}% (${fx(p2p(hx) * cm)} cm)`, `<= ${L.headSwayPct}`);
  add('H4', 'neck', 'neck takes the turn out: head yaw is no bigger than chest yaw, degrees', pf(hYaw <= cYaw + 1), `head ${fx(hYaw)}, chest ${fx(cYaw)}`, 'head <= chest + 1');

  // ---- arms
  const hz = (k) => c.map((r) => r.n['hand' + k][2] - r.n.pelvis[2]), fz = (k) => c.map((r) => r.n['foot' + k][2] - r.n.pelvis[2]);
  const handD = hz('L').map((v, i) => v - hz('R')[i]), footD = fz('L').map((v, i) => v - fz('R')[i]);
  const ac = corr(handD, footD), aph = relPhase(handD, footD);
  add('A1', 'arms', 'opposite arm and leg: hand lead against foot lead, correlation (-1 = opposite, +1 = same side)', pf(ac <= L.armCorr), fx(ac, 2), `<= ${L.armCorr}`);
  add('A2', 'arms', 'arm and leg swing half a cycle apart: relative phase, degrees', pf(aph >= L.armPhaseMin), fx(aph, 0), `>= ${L.armPhaseMin}`);
  const swing = {}, elbow = {};
  for (const k of ['L', 'R']) {
    const u = c.map((r) => sub(r.n['forearm' + k], r.n['upperArm' + k])), a = u.map((v) => Math.atan2(v[2], -v[1]) * D); // + = forward
    swing[k] = p2p(a);
    const el = c.map((r, i) => ang(u[i], sub(r.n['hand' + k], r.n['forearm' + k])));
    const iF = a.indexOf(Math.max(...a)), iB = a.indexOf(Math.min(...a)), wz = hz(k), iW = wz.indexOf(Math.max(...wz));
    elbow[k] = { min: Math.min(...el), max: Math.max(...el), front: el[iF], back: el[iB], lagPct: pctOf(iW - iF) > 50 ? pctOf(iW - iF) - 100 : pctOf(iW - iF), reach: p2p(wz), outMax: Math.max(...c.map((r) => (r.n['forearm' + k][0] - r.n['upperArm' + k][0]) * side * (k === 'L' ? 1 : -1))), cross: Math.min(...c.map((r) => (r.n['hand' + k][0] - r.n.pelvis[0]) * side * (k === 'L' ? 1 : -1))) };
  }
  add('A3', 'upper arm', 'swing front to back, degrees (L, R)', pf(inR(swing.L, L.armSwing) && inR(swing.R, L.armSwing)), `${fx(swing.L)}, ${fx(swing.R)}`, L.armSwing.join(' to '));
  const asym = Math.abs(swing.L - swing.R) / Math.max(swing.L, swing.R);
  add('A4', 'upper arm', 'left and right swing alike: difference as a share', pf(asym <= L.armAsym), fx(asym, 2), `<= ${L.armAsym}`);
  add('A5', 'forearm', 'elbow never locked and never a marching forearm: bend min to max, degrees (L; R)', pf(['L', 'R'].every((k) => elbow[k].min >= L.elbowMin && elbow[k].max <= L.elbowMax)), ['L', 'R'].map((k) => `${fx(elbow[k].min)} to ${fx(elbow[k].max)}`).join('; '), `${L.elbowMin} to ${L.elbowMax}`);
  add('A6', 'forearm', 'elbow bends more at the front of the swing than at the back, degrees front / back (L; R)', pf(['L', 'R'].every((k) => elbow[k].front > elbow[k].back)), ['L', 'R'].map((k) => `${fx(elbow[k].front)} / ${fx(elbow[k].back)}`).join('; '), 'front > back');
  add('A7', 'hand', 'hand drags: wrist reaches its front after the upper arm does, % of cycle late (L, R)', pf(['L', 'R'].every((k) => elbow[k].lagPct >= 0 && elbow[k].lagPct <= 15)), ['L', 'R'].map((k) => fx(elbow[k].lagPct, 0)).join(', '), '0 to 15');
  add('A8', 'hand', 'hand never crosses the body centre line: closest, cm outside the centre (L, R)', pf(['L', 'R'].every((k) => elbow[k].cross > 0)), ['L', 'R'].map((k) => fx(elbow[k].cross * cm)).join(', '), '> 0');
  add('A9', 'hand', 'wrist travel front to back, % of height (L, R)', 'INFO', ['L', 'R'].map((k) => fx(pct(elbow[k].reach))).join(', '), 'real about 20 to 35');

  // ---- legs
  const knee = (k) => c.map((r) => r.knee[k]);
  const kS = {}, kL = {}, kW = {};
  for (const k of ['L', 'R']) { const kn = knee(k); kS[k] = kn[strike[k]]; kL[k] = Math.max(...win(k, 0, 25).map((i) => kn[i])); kW[k] = Math.max(...kn); }
  add('L1', 'legs', 'front knee nearly straight at heel strike, degrees (L, R)', pf(inR(kS.L, L.kneeStrike) && inR(kS.R, L.kneeStrike)), `${fx(kS.L)}, ${fx(kS.R)}`, L.kneeStrike.join(' to '));
  add('L2', 'legs', 'knee gives under the weight after the strike (the down pose), peak in early stance, degrees (L, R)', pf(inR(kL.L, L.kneeLoad) && inR(kL.R, L.kneeLoad)), `${fx(kL.L)}, ${fx(kL.R)}`, L.kneeLoad.join(' to '));
  add('L3', 'legs', 'knee folds in swing, peak, degrees (L, R)', pf(inR(kW.L, L.kneeSwing) && inR(kW.R, L.kneeSwing)), `${fx(kW.L)}, ${fx(kW.R)}`, L.kneeSwing.join(' to '));
  const stPct = (k) => (c.filter((r) => r.st[k] !== 0).length / n) * 100;
  add('L4', 'legs', 'foot on the ground this share of the cycle, % (L, R)', pf(inR(stPct('L'), L.stancePct) && inR(stPct('R'), L.stancePct)), `${fx(stPct('L'), 0)}, ${fx(stPct('R'), 0)}`, L.stancePct.join(' to '));
  const stepLR = pctOf(strike.R - strike.L);
  add('L5', 'legs', 'left and right steps take the same time: L to R step, % of cycle', pf(Math.abs(stepLR - 50) <= L.stepTimeAsym), fx(stepLR, 0), `50 +/- ${L.stepTimeAsym}`);
  add('L6', 'legs', 'no limp: early-stance knee, L against R, degrees apart', pf(Math.abs(kL.L - kL.R) <= L.kneeLoadAsym), fx(Math.abs(kL.L - kL.R)), `<= ${L.kneeLoadAsym}`);
  add('L7', 'legs', 'no limp: lowest pelvis after L strike against after R strike, cm apart', pf(Math.abs(lowY.L - lowY.R) * cm <= L.bobLowAsymCm), fx(Math.abs(lowY.L - lowY.R) * cm, 2), `<= ${L.bobLowAsymCm}`);

  // ---- feet
  const pitch = (r, k) => { const h = r.sole[k].heel, b = r.sole[k].ball; return Math.atan2(b[1] - h[1], Math.hypot(b[0] - h[0], b[2] - h[2])) * D; }; // + = toes up
  const fS = {}, fO = {}, toe = {}, wid = {}, slide = {}; let floor = 1;
  for (const k of ['L', 'R']) {
    fS[k] = pitch(c[strike[k]], k); fO[k] = -pitch(c[off[k]], k);
    let flat = c.filter((r) => r.st[k] === 2);
    if (!flat.length) flat = c.filter((r) => r.st[k] !== 0 && Math.abs(pitch(r, k)) < 3); // walks whose table has no 'flat' label
    toe[k] = flat.length ? mean(flat.map((r) => Math.atan2((r.sole[k].ball[0] - r.sole[k].heel[0]) * side * (k === 'L' ? 1 : -1), r.sole[k].ball[2] - r.sole[k].heel[2]) * D)) : NaN;
    wid[k] = flat.length ? mean(flat.map((r) => r.sole[k].heel[0] * side)) : NaN;
    let worst = 0;
    for (const [nm, ok] of [['heelW', (q) => q === 1 || q === 2], ['ballW', (q) => q === 2 || q === 3]]) {
      let run = []; // one stance run at a time, over every exported row (a cycle wraps in the middle of a stance)
      const close = () => { if (run.length > 1) worst = Math.max(worst, Math.hypot(p2p(run.map((p) => p[0])), p2p(run.map((p) => p[2])))); for (const p of run) floor = Math.min(floor, p[1]); run = []; };
      for (const r of dense.rows) { if (ok(r.st[k])) run.push(r.sole[k][nm]); else close(); }
      close();
    }
    slide[k] = worst;
  }
  add('F1', 'feet', 'heel first: toes up at heel strike, degrees (L, R)', pf(inR(fS.L, L.footStrikePitch) && inR(fS.R, L.footStrikePitch)), `${fx(fS.L)}, ${fx(fS.R)}`, L.footStrikePitch.join(' to '));
  add('F2', 'feet', 'pushes off the ball: heel raised on the last planted sample, degrees (L, R)', pf(fO.L >= L.footOffPitch && fO.R >= L.footOffPitch), `${fx(fO.L)}, ${fx(fO.R)}`, `>= ${L.footOffPitch}`);
  add('F3', 'feet', 'toes point slightly out when flat, degrees (L, R)', pf(inR(toe.L, L.toeOut) && inR(toe.R, L.toeOut)), `${fx(toe.L)}, ${fx(toe.R)}`, L.toeOut.join(' to '));
  const sw = pct(wid.L - wid.R);
  add('F4', 'feet', 'step width: heel to heel across, % of height', pf(inR(sw, L.stepWidthPct)), `${fx(sw)}% (${fx((wid.L - wid.R) * cm)} cm)`, L.stepWidthPct.join(' to '));
  add('F5', 'feet', 'planted foot does not slide, cm (L, R)', pf(slide.L * cm <= L.slideCm && slide.R * cm <= L.slideCm), `${fx(slide.L * cm, 2)}, ${fx(slide.R * cm, 2)}`, `<= ${L.slideCm}`);
  add('F6', 'feet', 'never under the floor: lowest planted point, cm', pf(floor * cm >= L.floorCm), fx(floor * cm, 2), `>= ${L.floorCm}`);

  // ---- vibration 1: shake in the pose itself (dense)
  const quietPos = ['pelvis', 'chest', 'head', 'upperArmL', 'upperArmR'], shake = {};
  for (const q of quietPos) { const r3 = [0, 1, 2].map((i) => resid(col(q, i))); shake[q] = rms(r3[0].map((_, i) => Math.hypot(r3[0][i], r3[1][i], r3[2][i]))) * cm; }
  const worstPos = Object.entries(shake).sort((a, b) => b[1] - a[1])[0];
  add('V1', 'pelvis, chest, head, shoulders', `shake in position: what is left above the 4th harmonic (${fx(4 / T)} Hz), RMS cm`, pf(worstPos[1] <= L.shakeCm), Object.entries(shake).map(([k, v]) => `${k.replace('upperArm', 'shoulder')} ${fx(v, 2)}`).join(', '), `each <= ${L.shakeCm}`);
  const rotS = { hipYaw, hipRoll, shoulderYaw: shYaw, shoulderRoll: shRoll, headYaw: unwrap(he.map((e) => e.yaw)), headPitch: he.map((e) => e.pitch), headRoll: he.map((e) => e.roll), chestPitch: ce.map((e) => e.pitch) };
  const rsh = Object.fromEntries(Object.entries(rotS).map(([k, v]) => [k, rms(resid(v))]));
  add('V2', 'pelvis, chest, head, shoulders', 'shake in rotation: same residue, RMS degrees', pf(Math.max(...Object.values(rsh)) <= L.shakeDeg), Object.entries(rsh).map(([k, v]) => `${k} ${fx(v, 2)}`).join(', '), `each <= ${L.shakeDeg}`);
  const rv = { headUp: reversals(hy, 0.0005), pelvisUp: reversals(py, 0.0005), headSide: reversals(hx, 0.0005), headYaw: reversals(rotS.headYaw, 0.15), headPitch: reversals(rotS.headPitch, 0.15), headRoll: reversals(rotS.headRoll, 0.15), shoulderYaw: reversals(shYaw, 0.15) };
  const rvOk = rv.headUp <= L.rev.bob && rv.pelvisUp <= L.rev.bob && rv.headSide <= L.rev.sway && rv.shoulderYaw <= L.rev.sway && rv.headYaw <= L.rev.rot && rv.headPitch <= L.rev.rot && rv.headRoll <= L.rev.rot;
  add('V3', 'head, pelvis, shoulders', 'direction changes per cycle (a bob has 4, a sway or a turn has 2; more is wobble)', pf(rvOk), Object.entries(rv).map(([k, v]) => `${k} ${v}`).join(', '), `up ${L.rev.bob}, side and shoulder turn ${L.rev.sway}, head rotation ${L.rev.rot}`);
  const pathLen = (nm) => { let s = 0; for (let i = 0; i < n; i++) s += len(sub(c[(i + 1) % n].n[nm], c[i].n[nm])); return s; };
  const travel = Object.fromEntries(['head', 'chest', 'pelvis', 'upperArmL', 'handL', 'handR', 'footL', 'footR'].map((q) => [q, pathLen(q)]));
  const share = travel.head / Math.min(travel.handL, travel.handR);
  add('V4', 'whole body', 'only a few things move: head travel per cycle against the quieter hand', pf(share <= L.quietShare), `${fx(share, 2)} (travel per cycle, % of height: ${Object.entries(travel).map(([k, v]) => `${k.replace('upperArm', 'shoulder')} ${fx(pct(v), 0)}`).join(', ')})`, `<= ${L.quietShare}`);

  // ---- shipped timing: drawings
  const s = ship && cycleOf(ship);
  if (!s) { add('T0', 'timing', 'shipped timing export', 'NOT MEASURED', 'no whole cycle', ''); return { out, info }; }
  const m = s.length, hold = ship.walk.hold;
  info.ship = { drawings: m, hold, name: ship.walk.name };
  const sStrike = {};
  for (const k of ['L', 'R']) for (let i = 0; i < m; i++) if (s[(i + m - 1) % m].st[k] === 0 && s[i].st[k] !== 0) sStrike[k] = i;
  const per = [((sStrike.R - sStrike.L + m) % m), ((sStrike.L - sStrike.R + m) % m)];
  add('T1', 'timing', `held on ${hold}s: drawings per step (L step, R step), frames per step`, 'INFO', `${per[0]}, ${per[1]} drawings; ${per[0] * hold}, ${per[1] * hold} frames; ${fx((m * hold) / 24, 2)} s a cycle`, 'anime ref 308866: on threes, about 8 a step');
  add('T2', 'timing', 'the contact drawing shows a straight front leg: knee on the first planted drawing, degrees (L, R)', pf(['L', 'R'].every((k) => inR(s[sStrike[k]].knee[k], L.kneeStrike))), ['L', 'R'].map((k) => fx(s[sStrike[k]].knee[k])).join(', '), L.kneeStrike.join(' to '));
  const gaps = s.map((r, i) => { const b = s[(i + 1) % m]; return i + 1 < m ? b.z - r.z : null; }).filter((v) => v !== null);
  add('T3', 'timing', 'even spacing: biggest / smallest forward gap between drawings', pf(Math.max(...gaps) / Math.min(...gaps) <= L.spacing), `${fx(Math.max(...gaps) / Math.min(...gaps), 2)} (${fx(Math.min(...gaps) * cm)} to ${fx(Math.max(...gaps) * cm)} cm)`, `<= ${L.spacing}`);
  // held drawing against a camera on ones
  const rowsS = ship.rows, rel = rowsS.map((r) => r.px[0] - r.gpx[0]);
  let slip = 0; for (let i = 1; i < rowsS.length; i++) if (rowsS[i].D === rowsS[i - 1].D) slip = Math.max(slip, Math.abs(rel[i] - rel[i - 1]));
  add('V5', 'whole body', 'held drawing stays on its ground spot while the camera moves on ones: slip inside a hold, px', pf(slip <= 0.5), fx(slip, 2), '<= 0.5');
  let drift = 0; for (let i = 1; i < rowsS.length; i++) if (rowsS[i].D === rowsS[i - 1].D) drift = Math.max(drift, Math.hypot(rowsS[i].px[0] - rowsS[i - 1].px[0], rowsS[i].px[1] - rowsS[i - 1].px[1]));
  const dx = rowsS.slice(1).map((r, i) => r.px[0] - rowsS[i].px[0]), dev = dx.map((v, i) => { const a = Math.max(0, i - 3), w = dx.slice(a, Math.min(dx.length, a + 6)); return v - mean(w); });
  add('V6', 'whole body', `a held drawing is held on screen (camera on ${ship.camMode || 'ones'}): move of the figure in the frame inside a hold, px a frame; and the saw it makes, px peak to peak`, pf(drift <= L.holdDriftPx), `${fx(drift)} px a frame; saw ${fx(p2p(dev))} (RMS ${fx(rms(dev), 2)})`, `<= ${L.holdDriftPx} px a frame`);

  // ---- hair (shipped timing: the overlap is keyed per drawing)
  const headS = s.map((r) => r.n.head), hyS = headS.map((h) => h[1]), vel = hyS.map((v, i) => v - hyS[(i + m - 1) % m]);
  const toHead = (h, v) => [dot([h[3], h[4], h[5]], v), dot([h[6], h[7], h[8]], v), dot([h[9], h[10], h[11]], v)];
  const groups = { fringe: [], top: [], side: [], back: [] };
  let hairLagAll = [];
  for (const nm of Object.keys(s[0].tip)) {
    const g = nm.split('_')[0]; if (!groups[g]) continue;
    const dirs = s.map((r, i) => { const t = r.tip[nm]; return toHead(headS[i], [t[3] - t[0], t[4] - t[1], t[5] - t[2]]); });
    let sw = 0; for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) sw = Math.max(sw, ang(dirs[i], dirs[j]));
    groups[g].push(sw);
    const md = [0, 1, 2].map((a) => mean(dirs.map((d) => d[a]))), dev3 = dirs.map((d) => sub(d, md)), ax = [0, 1, 2].map((a) => rms(dev3.map((d) => d[a]))), main = ax.indexOf(Math.max(...ax));
    if (sw > 0.3) hairLagAll.push(bestLag(vel, dev3.map((d) => d[main]), 3).lag);
  }
  for (const g of Object.keys(groups)) {
    const v = groups[g]; if (!v.length) { add('R-' + g, `hair ${g}`, 'clump swing against the head', 'NOT MEASURED', 'no such clumps', ''); continue; }
    add('R-' + g, `hair ${g}`, `clump swing against the head, peak to peak, degrees (smallest to biggest of ${v.length})`, pf(Math.min(...v) >= L.hair[g][0] && Math.max(...v) <= L.hair[g][1]), `${fx(Math.min(...v))} to ${fx(Math.max(...v))}`, L.hair[g].join(' to '));
  }
  const fr = groups.fringe.length ? mean(groups.fringe) : NaN, bk = mean([...groups.side, ...groups.back]);
  add('R5', 'hair', 'fringe moves less than side and back clumps (mean degrees)', pf(fr < bk), `fringe ${fx(fr)}, side and back ${fx(bk)}`, 'fringe < side and back');
  if (hairLagAll.length) { const lg = mean(hairLagAll); add('R6', 'hair', 'hair answers the head late: drawings behind the head bob (mean over moving clumps)', pf(lg >= L.hairLag[0] && lg <= L.hairLag[1]), fx(lg), L.hairLag.join(' to ')); } else add('R6', 'hair', 'hair answers the head late', 'FAIL', 'no clump moves', L.hairLag.join(' to '));

  // ---- cloth and slippers (bone level only)
  if (s[0].tee) {
    const sy = s.map((r) => r.tee[0]), hemLen = Math.max(0.05, mean(s.map((r) => r.n.teeLift[1])) - 0.755), hem = p2p(sy) * hemLen * cm, pv = s.map((r, i) => r.n.pelvis[1] - s[(i + m - 1) % m].n.pelvis[1]);
    add('K1', 'tee hem', 'hem lags the hips: lift of the hem bone, cm peak to peak (approximate: bone scale times hem distance)', pf(inR(hem, L.hemCm)), `${fx(hem)} (scale ${fx(Math.min(...sy), 3)} to ${fx(Math.max(...sy), 3)}, side shift ${fx(p2p(s.map((r) => r.tee[1])) * cm)} cm)`, L.hemCm.join(' to '));
    const lg = bestLag(pv, sy, 3);
    add('K2', 'tee hem', 'hem is late: drawings behind the hip move', pf(lg.lag >= 1 && lg.lag <= 2 && Math.abs(lg.c) > 0.5), `${lg.lag} (correlation ${fx(lg.c, 2)})`, '1 to 2');
  } else add('K1', 'tee hem', 'hem lags the hips', 'NOT MEASURED', 'no teeLift bone', '');
  const sl = ['L', 'R'].map((k) => (s[0].n['sleeveLag' + k] ? p2p(s.map((r) => relRot(r.n['sleeveLag' + k], r.n['shoulder' + k]))) : NaN));
  add('K3', 'tee sleeves', 'sleeve lags the arm: sleeve bone against the shoulder, degrees peak to peak (L, R)', Number.isFinite(sl[0]) ? pf(sl.every((v) => inR(v, L.sleeveDeg))) : 'NOT MEASURED', sl.map((v) => fx(v)).join(', '), L.sleeveDeg.join(' to '));
  const so = ['L', 'R'].map((k) => (s[0].n['shortsLeg' + k] ? p2p(s.map((r) => relRot(r.n['shortsLeg' + k], r.n['thigh' + k]))) : NaN));
  add('K4', 'shorts hem', 'shorts leg against the thigh, degrees peak to peak (L, R). Bone only: the cloth mesh is not read', 'INFO', so.map((v) => fx(v)).join(', '), 'rulebook: hem trails the thigh a little');
  add('K5', 'tee body, folds', 'cloth surface buzz and fold flicker', 'NOT MEASURED', 'needs pixels, not bones (see tools/cloth-buzz.py)', '');
  // the slipper's lag is a bend of the sole mesh (foot.js), not a bone: read what the walk table asks for, 0 = on the foot, 1 = hanging
  if (c[0].lag && c[0].lag.L !== null && c[0].lag.L !== undefined) {
    const v = {};
    for (const k of ['L', 'R']) {
      const g = c.map((r) => r.lag[k]);
      v[k] = { open: Math.max(...g), flat: Math.max(0, ...c.map((r, i) => (r.st[k] === 2 || (r.st[k] !== 0 && Math.abs(pitch(r, k)) < 3) ? g[i] : 0))), strike: g[strike[k]], at: pctOf(g.indexOf(Math.max(...g)) - off[k]), shut: pctOf(g.findIndex((x, i) => x < 0.1 && c[i].st[k] === 0 && pctOf(i - off[k]) < 45 && pctOf(i - off[k]) > 0) - off[k]) };
    }
    const ok = ['L', 'R'].every((k) => v[k].open >= L.slipperOpen && v[k].flat <= L.slipperClosed && v[k].strike <= L.slipperClosed);
    add('S1', 'flip-flops', 'sole hangs off the heel after push off, is back on the foot at the strike and when flat: lag asked for by the walk table, 0 to 1: widest / at strike / flat (L; R)', pf(ok), ['L', 'R'].map((k) => `${fx(v[k].open, 2)} / ${fx(v[k].strike, 2)} / ${fx(v[k].flat, 2)}`).join('; '), `widest >= ${L.slipperOpen}, others <= ${L.slipperClosed}`);
    add('S2', 'flip-flops', 'widest gap, % of cycle after toe off (L, R)', 'INFO', ['L', 'R'].map((k) => fx(v[k].at, 0)).join(', '), 'rulebook: at or just after toe off, shut by mid swing');
    add('S3', 'flip-flops', 'how the sole mesh shows that lag on screen', 'NOT MEASURED', 'mesh bend, needs pixels', '');
  } else add('S1', 'flip-flops', 'sole lag', 'NOT MEASURED', 'the walk table carries no lag column', '');
  return { out, info };
}

// ---------------------------------------------------------------- run
const args = process.argv.slice(2), fromDisk = args[0] === '--from';
const want = (fromDisk ? args.slice(2) : args).length ? (fromDisk ? args.slice(2) : args) : Object.keys(WALKS);
const sha = (f) => { try { return crypto.createHash('sha1').update(fs.readFileSync(path.join(ROOT, f))).digest('hex').slice(0, 10); } catch { return 'missing'; } };
const git = (cmd) => { try { return execSync(cmd, { cwd: ROOT }).toString().trim(); } catch { return 'n/a'; } };
fs.mkdirSync(DATA, { recursive: true });
const sets = {};
if (!fromDisk) {
  const puppeteer = (await import(path.join(ROOT, 'node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js'))).default;
  const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1920, height: 1080 });
  for (const w of want) {
    const [name, q] = w.includes('=') && !WALKS[w] ? [w.slice(0, w.indexOf('=')), w.slice(w.indexOf('=') + 1)] : [w, WALKS[w]];
    if (q === undefined) { console.log(`unknown walk "${w}"`); continue; }
    const dense = await exportWalk(page, q + '&dense=1'), ship = await exportWalk(page, q);
    sets[name] = { query: q, dense, ship };
    fs.writeFileSync(path.join(DATA, `${name}.json`), JSON.stringify(sets[name]));
  }
  await browser.close();
} else for (const w of want) { const f = path.join(DATA, `${w}.json`); if (fs.existsSync(f)) sets[w] = JSON.parse(fs.readFileSync(f)); }

const lines = [];
const say = (t = '') => { console.log(t); lines.push(t); };
say('# Walk physics report');
say();
say(`Made by \`shots/anime-walk/physics/measure.mjs\` on ${new Date().toISOString().slice(0, 16).replace('T', ' ')} UTC. Rules and limits: \`RULEBOOK.md\`.`);
say(`Code state: commit ${git('git rev-parse --short HEAD')} plus the working tree as served by Vite. Walk data (sha1, first 10): walkAnime.json ${sha('src/walk/walkAnime.json')}${git('git status --porcelain src/walk/walkAnime.json') ? ' (uncommitted edits by job 3b)' : ''}, walk.json ${sha('src/walk/walk.json')}, walkClean.json ${sha('src/walk/walkClean.json')}.`);
say();
const summary = [];
for (const [name, set] of Object.entries(sets)) {
  const { out, info } = judge(name, set.dense, set.ship);
  const cnt = (v) => out.filter((r) => r.verdict === v).length;
  summary.push({ name, pass: cnt('PASS'), fail: cnt('FAIL'), nm: cnt('NOT MEASURED'), fails: out.filter((r) => r.verdict === 'FAIL').map((r) => r.id) });
  say(`## ${LABEL[name] || name}`);
  say();
  say(`Page: \`?shot=anime-walk${set.query}\`. Page says walk "${set.ship.walk.name}", ${set.ship.walk.samples.length} drawings a cycle held ${set.ship.walk.hold}, camera on ${set.ship.camMode || 'ones'}. Dense read: ${info.n} samples a cycle, ${fx(info.T, 2)} s as performed. Height ${info.H} m, leg ${fx(info.legLen, 3)} m, his left is ${info.side > 0 ? '+x' : '-x'}; L strike at sample ${info.strike && info.strike.L}, R at ${info.strike && info.strike.R}.`);
  say();
  say(`**${cnt('PASS')} pass, ${cnt('FAIL')} fail, ${cnt('NOT MEASURED')} not measured, ${cnt('INFO')} info.**`);
  say();
  say('| Id | Part | Rule | Result | Measured | Limit |');
  say('|---|---|---|---|---|---|');
  for (const r of out) say(`| ${r.id} | ${r.part} | ${r.rule} | ${r.verdict === 'FAIL' ? '**FAIL**' : r.verdict} | ${r.value} | ${r.limit} |`);
  say();
}
say('## Summary');
say();
say('| Walk | Pass | Fail | Not measured | Failed rules |');
say('|---|---|---|---|---|');
for (const r of summary) say(`| ${r.name} | ${r.pass} | ${r.fail} | ${r.nm} | ${r.fails.join(' ') || 'none'} |`);
fs.writeFileSync(path.join(HERE, 'REPORT.md'), lines.join('\n') + '\n');
