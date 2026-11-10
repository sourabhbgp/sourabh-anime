// Overlap check of the anime-walk shot (rulebook rule 5): hair clumps, tee hem, sleeve ends, shorts legs.
//   node tools/overlap-check.mjs ["&timing=threes"]        needs Vite on 5181
// physics/measure.mjs judges the sizes; this adds what it cannot see:
//   - which way: every offset must be BEHIND the body's late move (measure.mjs reads sizes and lags without their sign)
//   - smoothness: direction changes a cycle, the biggest step between two drawings, and steps too small to draw (in pixels)
//   - held drawings are held exactly, and a frame gives the same bones whatever was shown before it
// Exits 1 on a wrong sign, a sub-pixel step, a drawing that moves inside its hold, or a frame that depends on history.
import puppeteer from 'puppeteer-core';

const extra = process.argv[2] || '';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1&plain=1&nofinish=1${extra}`, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 60000 });
const data = await page.evaluate(() => {
  const sh = window.__shot, hero = sh.hero, by = (n) => hero.getObjectByName(n);
  const clumps = []; by('hair').traverse((o) => { if (o.userData && o.userData.tip) clumps.push(o); });
  const head = by('head'), pelvis = by('pelvis'), chest = by('chest'), tee = by('teeLift');
  const el = (o) => Array.from(o.matrixWorld.elements);
  const read = (f) => {
    window.__seek((f + 0.01) / 24);
    hero.updateMatrixWorld(true);
    const z0 = hero.position.z, r = { f, D: sh.drawingAt(f).D, head: el(head), chest: el(chest), pelvis: el(pelvis), tee: [tee.scale.y, tee.position.x, tee.rotation.y], tip: {}, px: {}, n: {} };
    for (const c of clumps) {
      const e = c.matrixWorld.elements, t = c.userData.tip, w = [e[0] * t.x + e[4] * t.y + e[8] * t.z, e[1] * t.x + e[5] * t.y + e[9] * t.z, e[2] * t.x + e[6] * t.y + e[10] * t.z];
      r.tip[c.name] = w; r.px[c.name] = [sh.point(e[12], e[13], e[14]), sh.point(e[12] + w[0], e[13] + w[1], e[14] + w[2])];
    }
    for (const n of ['sleeveLagL', 'sleeveLagR', 'upperArmL', 'upperArmR', 'shortsLegL', 'shortsLegR', 'thighL', 'thighR']) r.n[n] = el(by(n));
    r.z0 = z0;
    return r;
  };
  const F = window.__clip.frames, rows = [], rev = [];
  for (let f = 0; f < F; f++) rows.push(read(f));
  for (let f = F - 1; f >= 0; f -= 5) rev.push(read(f));
  const pxPerM = Math.hypot(...[0, 1].map((i) => sh.point(0, 1, hero.position.z)[i] - sh.point(0, 0, hero.position.z)[i]));
  return { walk: sh.walk, rows, rev, pxPerM };
});
await browser.close();

const D = 180 / Math.PI;
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], len = (a) => Math.hypot(...a);
const ang = (a, b) => Math.acos(Math.max(-1, Math.min(1, dot(a, b) / (len(a) * len(b))))) * D;
const mean = (a) => a.reduce((s, v) => s + v, 0) / a.length, p2p = (a) => Math.max(...a) - Math.min(...a);
const corr = (a, b) => { const ma = mean(a), mb = mean(b); return a.reduce((s, v, i) => s + (v - ma) * (b[i] - mb), 0) / Math.sqrt(a.reduce((s, v) => s + (v - ma) ** 2, 0) * b.reduce((s, v) => s + (v - mb) ** 2, 0) || 1); };
const inFrame = (m, v) => [dot([m[0], m[1], m[2]], v), dot([m[4], m[5], m[6]], v), dot([m[8], m[9], m[10]], v)]; // world vector in a bone's frame (unit axes)
const axisY = (m) => [-m[4], -m[5], -m[6]]; // the way a limb bone points (its -y)
function reversals(x, dead) {
  const n = x.length, i0 = x.indexOf(Math.min(...x)); let dir = 1, anchor = x[i0], count = 0;
  for (let i = 1; i <= n; i++) {
    const v = x[(i0 + i) % n];
    if (dir > 0) { if (v > anchor) anchor = v; else if (anchor - v > dead) { count++; dir = -1; anchor = v; } }
    else if (v < anchor) anchor = v; else if (v - anchor > dead) { count++; dir = 1; anchor = v; }
  }
  return count + (dir < 0 ? 1 : 0);
}

const { walk, rows } = data, nD = walk.samples.length, hold = walk.hold;
const bad = [];
console.log(`walk "${walk.name}": ${nD} drawings a cycle held ${hold}; he is ${data.pxPerM.toFixed(0)} px per metre at the start of the shot (his smallest)\n`);

// ---- held drawings are held, frames do not depend on history
const flat = (r) => [...Object.values(r.tip).flat(), ...r.tee, ...Object.values(r.n).flatMap((m) => m.slice(0, 11))];
let holdMove = 0, histMove = 0;
for (let i = 1; i < rows.length; i++) if (rows[i].D === rows[i - 1].D) { const a = flat(rows[i]), b = flat(rows[i - 1]); a.forEach((v, k) => { holdMove = Math.max(holdMove, Math.abs(v - b[k])); }); }
for (const r of data.rev) { const a = flat(r), b = flat(rows[r.f]); a.forEach((v, k) => { histMove = Math.max(histMove, Math.abs(v - b[k])); }); }
console.log(`held drawing moves inside its hold: ${holdMove.toExponential(1)} (must be 0)   same frame asked in reverse order differs by: ${histMove.toExponential(1)} (must be 0)`);
if (holdMove > 1e-9) bad.push('a held drawing moves inside its hold');
if (histMove > 1e-9) bad.push('a frame depends on what was shown before it');

// one whole cycle of drawings, from the second cycle of the shot if there is one (the first is the same by construction)
const draws = rows.filter((r, i) => i === 0 || r.D !== rows[i - 1].D);
const c = draws.slice(0, nD), m = c.length, prev = (i, k = 1) => c[(i - k + m * 4) % m];
const headUp = c.map((r) => r.head[13]), late = c.map((_, i) => prev(i, 1).head[13] - prev(i, 2).head[13]); // the head's rise between the two drawings before this one

// ---- hair
console.log('\nhair (against the head)                swing deg   tip travel px   biggest step px   steps under 0.5 px   turns a cycle   behind the bob');
const fam = {};
for (const nm of Object.keys(c[0].tip)) {
  const g = nm.split('_')[0];
  const dirs = c.map((r) => inFrame(r.head, r.tip[nm])), L = len(dirs[0]);
  let sw = 0; for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) sw = Math.max(sw, ang(dirs[i], dirs[j]));
  // the tip's own move on the head, in pixels at his size on screen (the head's own turn and travel are out of it)
  const steps = dirs.map((d, i) => len(sub(d, dirs[(i - 1 + m) % m])) * data.pxPerM);
  let travel = 0; for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) travel = Math.max(travel, len(sub(dirs[i], dirs[j])) * data.pxPerM);
  const md = [0, 1, 2].map((a) => mean(dirs.map((d) => d[a]))), dev = dirs.map((d) => sub(d, md)), spread = [0, 1, 2].map((a) => p2p(dev.map((d) => d[a]))), main = spread.indexOf(Math.max(...spread));
  const turns = reversals(dev.map((d) => d[main]), spread[main] * 0.08);
  const up = corr(dev.map((d) => d[1]), late); // head rose (late) -> the tip must be left low: negative
  const tiny = steps.filter((s) => s > 0.01 && s < 0.44).length; // keys are made at 0.5 px of his mean size (300 px per metre): 0.45 px at his smallest. Measured on the head, not on screen
  if (process.argv.includes('--steps')) console.log(nm.padEnd(20), steps.map((x) => x.toFixed(4)).join(' '));
  (fam[g] = fam[g] || []).push({ nm, sw, travel, step: Math.max(...steps), tiny, turns, up, upShare: spread[1] / (spread[main] || 1), L });
}
for (const [g, v] of Object.entries(fam)) {
  const r = (k) => `${Math.min(...v.map((o) => o[k])).toFixed(1)} to ${Math.max(...v.map((o) => o[k])).toFixed(1)}`;
  const upC = v.filter((o) => o.upShare > 0.5).map((o) => o.up);
  console.log(`  ${g.padEnd(8)} ${String(v.length).padStart(2)} clumps`.padEnd(38), r('sw').padEnd(11), r('travel').padEnd(15), r('step').padEnd(17), String(v.reduce((s, o) => s + o.tiny, 0)).padEnd(20), `${Math.min(...v.map((o) => o.turns))} to ${Math.max(...v.map((o) => o.turns))}`.padEnd(15), upC.length ? `${Math.max(...upC).toFixed(2)} (worst of ${upC.length})` : 'no clump moves mostly up and down');
  if (upC.some((x) => x > -0.3)) bad.push(`hair ${g}: a clump leads the head instead of trailing it`);
  if (v.some((o) => o.tiny)) bad.push(`hair ${g}: a clump changes by less than half a pixel between two drawings (boil)`);
}
for (const [g, v] of Object.entries(fam)) for (const o of v) if (process.argv.includes('--all')) console.log(`    ${o.nm.padEnd(20)} ${o.sw.toFixed(1)} deg  ${o.travel.toFixed(1)} px  step ${o.step.toFixed(2)}  tiny ${o.tiny}  turns ${o.turns}  up ${o.up.toFixed(2)}`);

// ---- hem
const sy = c.map((r) => r.tee[0]), px = c.map((r) => r.tee[1]), ry = c.map((r) => r.tee[2] * D);
const pv = c.map((_, i) => prev(i, 1).pelvis[13] - prev(i, 2).pelvis[13]), pxv = c.map((_, i) => prev(i, 1).pelvis[12] - prev(i, 2).pelvis[12]);
const yawOf = (e) => Math.atan2(e[8], e[10]) * D, yv = c.map((_, i) => yawOf(prev(i, 1).pelvis) - yawOf(prev(i, 2).pelvis));
console.log(`\ntee hem   stretch ${Math.min(...sy).toFixed(3)} to ${Math.max(...sy).toFixed(3)} (turns ${reversals(sy, p2p(sy) * 0.08)}, behind the hips' rise ${corr(sy, pv).toFixed(2)})   side ${(p2p(px) * 100).toFixed(2)} cm (turns ${reversals(px, p2p(px) * 0.08)}, behind the sway ${corr(px, pxv).toFixed(2)})   turn ${p2p(ry).toFixed(2)} deg (turns ${reversals(ry, p2p(ry) * 0.08)}, behind the hips' turn ${corr(ry, yv).toFixed(2)})`);
if (corr(sy, pv) > -0.3) bad.push('hem lift leads the hips');
if (corr(px, pxv) > -0.3) bad.push('hem side trail leads the sway');
if (corr(ry, yv) > -0.3) bad.push('hem turn leads the hips');

// ---- sleeves and shorts: the cloth bone against its limb, and whether it points back toward where the limb was
for (const [label, cloth, limb, frame] of [['sleeve', 'sleeveLag', 'upperArm', 'chest'], ['shorts leg', 'shortsLeg', 'thigh', 'pelvis']]) {
  for (const k of ['L', 'R']) {
    const limbDir = c.map((r) => inFrame(r[frame], axisY(r.n[limb + k]))), clothDir = c.map((r) => inFrame(r[frame], axisY(r.n[cloth + k])));
    const off = c.map((_, i) => ang(limbDir[i], clothDir[i]));
    const base = mean(off), moved = c.map((_, i) => sub(limbDir[i], limbDir[(i - 1 + m) % m])), offs = c.map((_, i) => sub(clothDir[i], limbDir[i])), offMean = [0, 1, 2].map((a) => mean(offs.map((o) => o[a])));
    const behind = mean(c.map((_, i) => dot(sub(offs[i], offMean), moved[i]))) / (Math.sqrt(mean(moved.map((v) => dot(v, v)))) * Math.sqrt(mean(offs.map((o) => dot(sub(o, offMean), sub(o, offMean))))) || 1);
    const swing = c.map((_, i) => ang(limbDir[i], limbDir[(i - 1 + m) % m]));
    const signed = c.map((_, i) => dot(sub(offs[i], offMean), moved[i]) / (len(moved[i]) || 1) * D);
    if (process.argv.includes('--all')) console.log('   ', signed.map((x) => x.toFixed(1)).join(' '));
    console.log(`${label} ${k}   against the limb ${Math.min(...off).toFixed(1)} to ${Math.max(...off).toFixed(1)} deg (rest ${base.toFixed(1)}); limb moves up to ${Math.max(...swing).toFixed(1)} deg a drawing; behind the limb's move ${behind.toFixed(2)} (must be negative); along the swing ${Math.min(...signed).toFixed(1)} to ${Math.max(...signed).toFixed(1)} deg, turns ${reversals(signed, p2p(signed) * 0.08)}`);
    if (behind > -0.3) bad.push(`${label} ${k} does not trail its limb`);
  }
}
console.log(bad.length ? `\nFAIL: ${bad.join('; ')}` : '\nPASS: every overlap trails the body, held drawings are held, frames are repeatable');
process.exit(bad.length ? 1 : 0);
