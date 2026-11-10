// Calm-body check of the anime-walk shot, on the real rig in Chrome (needs Vite on 5181): how much each body part moves per
// cycle, and how much of that is shake. A walk moves the legs and swings the arms; head, chest and shoulders stay quiet.
//   node tools/walk-calm.mjs ["&walk=clean" ...]      default: every walk on the compare page
// DATA (per drawing, in his own travelling frame, so the walk forward is taken out):
//   range  = how far the part travels over one cycle: side / up / forward, cm (rotation: yaw / pitch / roll, degrees)
//   shake  = RMS of what is left after the part's own smooth path (its first 3 harmonics of the cycle) is taken out, cm or degrees.
//            A pendulum, a bob or a sway is smooth and scores near 0; a kink, a pop or noise does not.
//   kink   = the worst single drawing of that residual
// PLAYBACK (per frame, on screen at 1920x1080): the hip centre against the camera. A held drawing under a camera that moves on
//   ones makes the whole figure step back and forth in the frame: judder = RMS of his frame-to-frame screen move about its own
//   6 frame average, px, and the size of the saw (peak to peak).
// &dense=1 draws every sample of the table on ones: the data itself, without the choice of drawings. '&old=1' is the old walk as it
// was shown (camera on ones), kept as the before number.
// Exits 1 if head, chest or shoulders shake more than the limits below, a hand shakes more than 3% of its travel, or a held-camera walk judders.
import puppeteer from 'puppeteer-core';
const LIMIT = { cm: 0.25, deg: 0.6 }; // shake allowed on head, chest, shoulders (position cm, rotation degrees)
const JUDDER = 4; // px RMS allowed with the camera on the drawings (what is left is the walk's own stepping)
const HAND = 0.03; // hands: shake allowed as a share of their own travel (a swing is not a pure sine, so some is shape)
const QUIET = ['head', 'chest', 'shoulderL', 'shoulderR', 'headRot', 'chestRot'];
const list = process.argv.length > 2 ? process.argv.slice(2) : ['&walk=clean&cam=held', '&timing=threes&cam=held', '&timing=twos&cam=held', '&walk=clean&dense=1', '&timing=threes&dense=1', '&old=1'];
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
const rms = (a) => Math.sqrt(a.reduce((s, v) => s + v * v, 0) / Math.max(1, a.length));
/** residual of a cyclic series after its mean and first H harmonics */
function resid(x, H = 3) {
  const n = x.length, out = x.slice(), m = x.reduce((s, v) => s + v, 0) / n;
  for (let i = 0; i < n; i++) out[i] -= m;
  for (let h = 1; h <= Math.min(H, Math.floor((n - 1) / 2)); h++) {
    let a = 0, b = 0;
    for (let i = 0; i < n; i++) { a += x[i] * Math.cos((2 * Math.PI * h * i) / n); b += x[i] * Math.sin((2 * Math.PI * h * i) / n); }
    a *= 2 / n; b *= 2 / n;
    for (let i = 0; i < n; i++) out[i] -= a * Math.cos((2 * Math.PI * h * i) / n) + b * Math.sin((2 * Math.PI * h * i) / n);
  }
  return out;
}
let bad = 0;
for (const extra of list) {
  await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1&plain=1&nofinish=1${extra}`, { waitUntil: 'networkidle0' });
  await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 60000 });
  const R = await page.evaluate(() => {
    const sh = window.__shot, rows = [];
    for (let f = 0; f < window.__clip.frames; f++) {
      window.__seek((f + 0.01) / 24);
      const p = sh.parts(), z = sh.drawingAt(f).z;
      rows.push({ f, D: sh.drawingAt(f).D, p, px: sh.point(p.pelvis[0], p.pelvis[1], p.pelvis[2] + z), cam: sh.camMode || 'ones' });
    }
    return { rows, walk: sh.walk };
  });
  const { rows, walk } = R, nD = walk.samples.length;
  const want = /walk=clean/.test(extra) ? 'clean' : /old=1/.test(extra) ? 'old' : null;
  if (want && !walk.name.startsWith(want)) { console.log(`FAIL: asked for ${extra}, page played "${walk.name}"`); bad++; continue; }
  // one whole cycle of drawings, on the time grid they are shown on (even holds)
  const draws = rows.filter((r, i) => i === 0 || r.D !== rows[i - 1].D).slice(0, nD);
  console.log(`\n=== ${extra}: walk "${walk.name}", ${nD} drawings a cycle, hold ${walk.hold}, camera on ${rows[0].cam}`);
  console.log('  part        range side/up/fwd      shake   kink   (cm; Rot rows: yaw/pitch/roll, degrees)');
  for (const n of ['pelvis', 'chest', 'head', 'shoulderL', 'shoulderR', 'handL', 'handR', 'footL', 'footR', 'pelvisRot', 'chestRot', 'headRot']) {
    const rot = n.endsWith('Rot'), k = rot ? 1 : 100;
    const ax = [0, 1, 2].map((c) => draws.map((r) => r.p[n][c] * k));
    const range = ax.map((x) => Math.max(...x) - Math.min(...x));
    const res = ax.map((x) => resid(x)), mag = res[0].map((_, i) => Math.hypot(res[0][i], res[1][i], res[2][i]));
    const shake = rms(mag), kink = Math.max(...mag), lim = rot ? LIMIT.deg : LIMIT.cm;
    const hand = n.startsWith('hand'), travel = Math.max(...range);
    const fail = walk.name !== 'old' && ((QUIET.includes(n) && shake > lim) || (hand && shake > HAND * travel)); // the old walk as it was is the before number, not gated
    if (fail) bad++;
    console.log(`  ${n.padEnd(10)} ${range.map((v) => v.toFixed(1).padStart(6)).join(' ')}   ${shake.toFixed(2).padStart(6)} ${kink.toFixed(2).padStart(6)}${hand ? '   ' + (100 * shake / travel).toFixed(1) + '% of travel' : ''}${fail ? '   FAIL: over ' + (hand ? 100 * HAND + '% of travel' : lim) : ''}`);
  }
  const dx = rows.slice(1).map((r, i) => Math.hypot(r.px[0] - rows[i].px[0], 0) * Math.sign(r.px[0] - rows[i].px[0]));
  const dev = dx.map((v, i) => { const a = Math.max(0, i - 3), b = Math.min(dx.length, a + 6), w = dx.slice(a, b); return v - w.reduce((s, q) => s + q, 0) / w.length; });
  const jud = rms(dev), held = rows[0].cam !== 'ones' && walk.hold > 1;
  if (held && jud > JUDDER) bad++;
  console.log(`  playback: figure against the frame, judder ${jud.toFixed(2)} px RMS${held && jud > JUDDER ? ' FAIL: over ' + JUDDER : ''}, saw ${(Math.max(...dev) - Math.min(...dev)).toFixed(1)} px peak to peak; screen drift over the shot ${(rows[rows.length - 1].px[0] - rows[0].px[0]).toFixed(0)} px`);
}
await browser.close();
if (bad) { console.log(`\nFAIL: ${bad}`); process.exit(1); }
console.log('\nPASS: head, chest and shoulders are calm in every walk');
