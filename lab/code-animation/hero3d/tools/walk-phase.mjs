// Arm-leg phase check of the anime-walk shot. A walk is contralateral: left foot forward = RIGHT hand forward.
//   node tools/walk-phase.mjs            every walk on the real rig in Chrome (needs Vite on 5181), plus the source captures (report only)
//   node tools/walk-phase.mjs "&timing=twos" | "&walk=old" ...   one walk only
// Measures, on every drawing of the shot, the forward position (along his walk, relative to the hip centre) of both ankles and
// both wrists. Reports, per step, which wrist leads at the heel strike and the share of drawings where the arm on the leading
// leg's side is the forward one. Exits 1 if any step of any walk is same-side.
import puppeteer from 'puppeteer-core';
import * as THREE from 'three';
import { readBVH, fk } from './mocap/bvh.mjs';

const DEAD = 0.03; // metres: differences smaller than this are "level", not a lead (arms and feet cross there)
/** rows: [{ f, footL, footR, handL, handR }] forward positions in metres. Returns steps and a verdict. */
export function phase(rows, label, { report = false } = {}) {
  const steps = [];
  // a step = a run where one foot is ahead of the other; its strike = the drawing where the lead is largest
  let run = null;
  const last = rows[rows.length - 1];
  // runs cut by the start or the end of the clip are half steps, judged mid-swing: left out
  const close = (cut) => { if (run && !cut && run.rows[0] !== rows[0] && run.rows.length >= 2 && run.peak > 0.12) steps.push(run); run = null; };
  for (const r of rows) {
    const d = r.footL - r.footR, lead = d > 0 ? 'L' : 'R';
    if (!run || run.lead !== lead) { close(); run = { lead, rows: [], peak: 0, at: r }; }
    run.rows.push(r);
    if (Math.abs(d) > run.peak) { run.peak = Math.abs(d); run.at = r; }
  }
  close(run && run.rows[run.rows.length - 1] === last);
  let bad = 0;
  const out = [];
  for (const s of steps) {
    const sgn = s.lead === 'L' ? 1 : -1;
    const opp = (r) => -sgn * (r.handL - r.handR); // > 0: the hand opposite the leading foot is the forward one
    const judged = s.rows.filter((r) => Math.abs(r.footL - r.footR) > 0.1 && Math.abs(r.handL - r.handR) > DEAD);
    const same = judged.filter((r) => opp(r) < 0).length;
    const atStrike = opp(s.at);
    const ok = atStrike > DEAD && same <= judged.length * 0.25;
    if (!ok) bad++;
    out.push(`  ${ok ? 'ok  ' : 'FAIL'} f${String(s.rows[0].f).padStart(3)} to f${String(s.rows[s.rows.length - 1].f).padStart(3)}: ${s.lead} foot leads (${(s.peak * 100).toFixed(0)} cm at f${s.at.f}); there the ${atStrike > 0 ? (s.lead === 'L' ? 'RIGHT' : 'LEFT') : (s.lead === 'L' ? 'LEFT' : 'RIGHT')} hand is forward by ${(Math.abs(atStrike) * 100).toFixed(0)} cm; same-side on ${same} of ${judged.length} drawings`);
  }
  // one number for the whole clip: correlation of (footL - footR) with (handL - handR). -1 = contralateral, +1 = same side.
  const a = rows.map((r) => r.footL - r.footR), b = rows.map((r) => r.handL - r.handR);
  const m = (x) => x.reduce((s, v) => s + v, 0) / x.length, ma = m(a), mb = m(b);
  const corr = a.reduce((s, v, i) => s + (v - ma) * (b[i] - mb), 0) / Math.sqrt(a.reduce((s, v) => s + (v - ma) ** 2, 0) * b.reduce((s, v) => s + (v - mb) ** 2, 0));
  if (!steps.length) bad++;
  console.log(`${label}: ${steps.length} whole steps, foot-hand correlation ${corr.toFixed(2)} (-1 contralateral, +1 same side) ${bad ? (report ? 'SAME-SIDE (report only: a capture, not what is shown)' : 'FAIL') : 'ok'}`);
  console.log(out.join('\n'));
  return { bad: report ? 0 : bad, corr, steps: steps.length };
}

/** The capture itself: forward positions from the BVH by FK, heading taken from the hips' travel over the stretch. */
export function sourceRows(file, f0, f1, names) {
  const b = readBVH(file), J = (n) => b.byName[n];
  f1 = Math.min(f1, b.n - 1);
  const P0 = fk(b, f0).P, P1 = fk(b, f1).P;
  const mid = (P) => P[J(names.hipL)].clone().add(P[J(names.hipR)]).multiplyScalar(0.5);
  const dir = mid(P1).sub(mid(P0)); dir.y = 0; dir.normalize();
  const leg = P0[J(names.hipL)].distanceTo(P0[J(names.kneeL)]) + P0[J(names.kneeL)].distanceTo(P0[J(names.ankleL)]);
  const S = 0.86 / leg; // to about our metres, so the same dead zone applies
  const rows = [];
  for (let f = f0; f <= f1; f++) {
    const { P } = fk(b, f), c = mid(P), z = (n) => P[J(n)].clone().sub(c).dot(dir) * S;
    rows.push({ f, footL: z(names.ankleL), footR: z(names.ankleR), handL: z(names.wristL), handR: z(names.wristR) });
  }
  return rows;
}
const N100 = { hipL: 'LeftHip', hipR: 'RightHip', kneeL: 'LeftKnee', ankleL: 'LeftAnkle', ankleR: 'RightAnkle', wristL: 'LeftWrist', wristR: 'RightWrist' };
const CMU = [150, 900]; // a straight run of the clip (120 fps)
const NCMU = { hipL: 'LeftUpLeg', hipR: 'RightUpLeg', kneeL: 'LeftLeg', ankleL: 'LeftFoot', ankleR: 'RightFoot', wristL: 'LeftHand', wristR: 'RightHand' };

async function heroRows(page, extra) {
  await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1&plain=1&nofinish=1${extra}`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 60000 });
  return page.evaluate(() => {
    const rows = [], sh = window.__shot;
    for (let f = 0; f < window.__clip.frames; f++) {
      window.__seek((f + 0.01) / 24);
      rows.push({ f, ...sh.limbs() });
    }
    return { name: sh.walk.name, rows: rows.filter((r, i) => i === 0 || sh.drawingAt(r.f).D !== sh.drawingAt(rows[i - 1].f).D) };
  });
}

if (import.meta.url === `file://${process.argv[1]}`) {
  let bad = 0;
  const only = process.argv[2];
  if (!only) {
    console.log('--- source captures (FK of the BVH, no rig)');
    phase(sourceRows('shots/anime-walk/refs/100style_Proud_FW.bvh', 636, 840, N100), '100STYLE Proud_FW frames 636 to 840', { report: true });
    try { phase(sourceRows('data/cmu/35_02.bvh', CMU[0], CMU[1], NCMU), 'CMU 35_02', { report: true }); } catch (e) { console.log('CMU 35_02 source not checked:', e.message.split('\n')[0]); }
  }
  console.log('--- hero as rendered (real rig, every drawing of the shot)');
  const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1920, height: 1080 });
  const list = only ? [only] : ['&timing=threes', '&timing=twos', '&timing=threes6', '&timing=twos6', '&walk=clean', '&old=1'];
  for (const extra of list) {
    const { name, rows } = await heroRows(page, extra);
    const want = /walk=clean/.test(extra) ? 'clean' : /old=1/.test(extra) ? 'old' : (extra.match(/timing=(\w+)/) || [])[1];
    if (want && name !== want) { console.log(`FAIL: asked for ${extra}, the page played "${name}"`); bad++; continue; }
    bad += phase(rows, `hero ${extra} (walk "${name}")`).bad;
  }
  await browser.close();
  if (bad) { console.log(`FAIL: ${bad} same-side or unreadable steps`); process.exit(1); }
  console.log('PASS: every step of every walk is contralateral');
}
