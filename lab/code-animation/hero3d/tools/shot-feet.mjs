// Planted-feet check of the anime-walk shot, on the real rig in Chrome, every frame of the shot.
//   node tools/shot-feet.mjs ["&timing=twos"]
// For each stance run (foot on the ground across consecutive drawings) it follows the point that carries the weight (heel while
// the foot rolls on its heel, ball while it rolls on its ball, both while flat) and reports how far it moves: in the world (cm)
// and on screen against the ground point it started on (px at 1920x1080, camera on ones included). Also the knee at each strike.
import puppeteer from 'puppeteer-core';
const extra = process.argv[2] || '';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 600000, args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1920, height: 1080 });
const errs = [];
page.on('pageerror', (e) => errs.push(String(e)));
await page.goto(`http://127.0.0.1:5181/?shot=anime-walk&snap=1&plain=1&nofinish=1${extra}`, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.__ready === true && !!window.__seek', { timeout: 60000 });
const R = await page.evaluate(() => {
  const sh = window.__shot, rows = [];
  for (let f = 0; f < window.__clip.frames; f++) {
    window.__seek((f + 0.01) / 24);
    const r = { f, D: sh.drawingAt(f).D, s: ((sh.drawingAt(f).sample % sh.walk.M) + sh.walk.M) % sh.walk.M };
    for (const k of ['L', 'R']) { const so = sh.sole(k); r[k] = { st: sh.stance(k, f), heel: so.heel, ball: so.ball, knee: sh.knee(k) }; }
    rows.push(r);
  }
  // screen position, at every frame, of the ground point under each pivot at the frame the run started: done in a second pass
  return { rows, walk: sh.walk, keys: sh.data.keys };
});
const { rows, walk, keys } = R;
console.log(`timing ${walk.name}: hold ${walk.hold}, ${walk.samples.length} drawings a cycle (${walk.cycleFrames} frames), samples ${walk.samples.join(' ')}, pace ${walk.v.toFixed(2)} m/s`);
let worstW = 0, worstPx = 0, low = 1;
for (const k of ['L', 'R']) {
  let run = null;
  const close = () => {
    if (!run) return;
    for (const n of ['heel', 'ball']) {
      const P = run[n]; if (P.length < 2) continue;
      const rng = (c) => Math.max(...P.map((p) => p.world[c])) - Math.min(...P.map((p) => p.world[c]));
      const slide = Math.hypot(rng(0), rng(2)) * 100, ys = P.map((p) => p.world[1]);
      console.log(`  ${k} ${n}: frames ${P[0].f} to ${P[P.length - 1].f}, world slide ${slide.toFixed(3)} cm, height ${(Math.min(...ys) * 100).toFixed(2)} to ${(Math.max(...ys) * 100).toFixed(2)} cm`);
      worstW = Math.max(worstW, slide); low = Math.min(low, ...ys);
    }
    run = null;
  };
  for (const r of rows) {
    const st = r[k].st;
    if (st === 0) { close(); continue; }
    if (!run) run = { heel: [], ball: [] };
    if (st <= 2) run.heel.push({ f: r.f, ...r[k].heel });
    if (st >= 2) run.ball.push({ f: r.f, ...r[k].ball });
  }
  close();
}
// screen: the pivot's ground spot seen by the moving camera
const px = await page.evaluate((rows) => {
  const sh = window.__shot; let worst = 0;
  for (const k of ['L', 'R']) {
    let anchor = null;
    for (const r of rows) {
      const st = r[k].st;
      if (st === 0) { anchor = null; continue; }
      const n = st === 3 ? 'ball' : 'heel';
      if (!anchor || anchor.n !== n) anchor = { n, w: r[k][n].world };
      window.__seek((r.f + 0.01) / 24);
      const g = sh.ground(anchor.w[0], anchor.w[2]), p = sh.sole(k)[n].px;
      worst = Math.max(worst, Math.hypot(g[0] - p[0], 0)); // along the ground line; height is the sole's own thickness
    }
  }
  return worst;
}, rows);
worstPx = px;
for (const k of keys ? ['L', 'R'] : []) { // the old walk tables carry no key samples
  const o = k === 'L' ? 'R' : 'L'; void o;
  const hits = rows.filter((r, i) => r.s === keys[k].strike && (i === 0 || rows[i - 1].s !== r.s));
  console.log(`  ${k} knee at the strike drawing (sample ${keys[k].strike}): ${hits.map((r) => `f${r.f} ${r[k].knee.toFixed(1)}`).join(', ') || 'strike sample is not a drawing'} degrees`);
}
console.log(`worst world slide ${worstW.toFixed(3)} cm; worst on screen ${worstPx.toFixed(2)} px; lowest pivot ${(low * 100).toFixed(2)} cm`);
await browser.close();
console.log(errs.length ? 'ERRORS ' + errs.join('\n') : 'no page errors');
