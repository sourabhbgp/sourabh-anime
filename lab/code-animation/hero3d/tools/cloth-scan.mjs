// Per-frame cloth scan (body agent). Seeks a clip frame by frame in ONE Chrome and records bones, rig outputs and the skinned
// world position of chosen tee and sleeve vertices. Usage: CLIP=mocap node tools/cloth-scan.mjs out.json [query]
import puppeteer from 'puppeteer-core';
import fs from 'node:fs';

const out = process.argv[2], extra = process.argv[3] || '';
const clip = process.env.CLIP || 'mocap';
const browser = await puppeteer.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: 'new', protocolTimeout: 900000,
  args: ['--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist'],
});
const page = await browser.newPage();
await page.setViewport({ width: 540, height: 960 });
page.on('pageerror', (e) => console.log('PAGE', String(e)));
await page.goto(`http://127.0.0.1:5181/?view=${clip}&snap=1${extra}`, { waitUntil: 'networkidle0', timeout: 120000 });
await page.waitForFunction('window.__ready === true && !!window.__seek && !!window.__heroBody', { timeout: 60000 });
const dir = process.env.FRAMES_DIR;
if (dir) fs.mkdirSync(dir, { recursive: true });
const res = await page.evaluate(() => {
  const body = window.__heroBody, hero = body.parent;
  const by = (n) => hero.getObjectByName(n);
  const tee = by('tee'), sl = { L: by('sleeveL'), R: by('sleeveR') };
  const THREE_V = tee.position.constructor; // Vector3
  // choose vertices at rest
  const nearest = (mesh, target) => {
    const p = mesh.geometry.attributes.position, v = new THREE_V();
    let best = 0, bd = 1e9;
    for (let i = 0; i < p.count; i++) {
      mesh.getVertexPosition(i, v); mesh.localToWorld(v);
      const d = v.distanceToSquared(target);
      if (d < bd) { bd = d; best = i; }
    }
    return best;
  };
  window.__seek(0);
  const T = {};
  const add = (name, mesh, x, y, z) => { T[name] = { mesh, i: nearest(mesh, new THREE_V(x, y, z)) }; };
  for (const [k, s] of [['L', 1], ['R', -1]]) {
    add('shoulderTop' + k, tee, s * 0.17, 1.375, -0.01);
    add('shoulderIn' + k, tee, s * 0.12, 1.385, -0.01);
    add('overhang' + k, tee, s * 0.225, 1.31, 0);
    add('armpit' + k, tee, s * 0.18, 1.2, 0.08);
    add('flank' + k, tee, s * 0.178, 1.05, 0);
    add('hemSide' + k, tee, s * 0.177, 0.87, 0);
    add('slvOut' + k, sl[k], s * 0.26, 1.2, 0);
    add('slvFront' + k, sl[k], s * 0.2, 1.2, 0.05);
    add('slvIn' + k, sl[k], s * 0.14, 1.2, 0);
    add('slvRootTop' + k, sl[k], s * 0.22, 1.33, 0);
  }
  add('chestFront', tee, 0, 1.2, 0.11);
  add('hemFront', tee, 0, 0.87, 0.11);
  const J = ['chest', 'spine', 'neck', 'upperArmL', 'upperArmR', 'forearmL', 'forearmR', 'handL', 'handR', 'shoulderHelperL', 'shoulderHelperR', 'shoulderLiftL', 'shoulderLiftR', 'teeLift', 'collar', 'sleeveLagL', 'sleeveLagR', 'cuffL', 'cuffR'];
  const frames = window.__clip.frames, fps = window.__clip.fps;
  const rec = { names: Object.keys(T), joints: J, P: [], B: [], Q: [], R: [], fps, frames };
  const v = new THREE_V();
  const mats = {};
  for (const t of ['L', 'R']) { mats['d' + t] = by('sleeveEdgeInk' + t)?.material; mats['u' + t] = by('armpitFold' + t)?.material; }
  for (let f = 0; f < frames; f++) {
    window.__seek(f / fps);
    rec.P.push(rec.names.map((n) => { const { mesh, i } = T[n]; mesh.getVertexPosition(i, v); mesh.localToWorld(v); return [v.x, v.y, v.z]; }));
    rec.B.push(J.map((n) => { const o = by(n); o.getWorldPosition(v); return [v.x, v.y, v.z]; }));
    rec.Q.push(['upperArmL', 'upperArmR', 'chest'].map((n) => { const q = by(n).getWorldQuaternion(by(n).quaternion.clone()); return [q.x, q.y, q.z, q.w]; }));
    rec.R.push([mats.dL?.opacity, mats.dR?.opacity, mats.uL?.opacity, mats.uR?.opacity, ...(window.__lift ? window.__lift() : [])]);
  }
  return rec;
});
if (dir) {
  for (let f = 0; f < res.frames; f++) {
    const b64 = await page.evaluate((t) => { window.__seek(t); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, f / res.fps);
    fs.writeFileSync(`${dir}/f${String(f).padStart(4, '0')}.png`, Buffer.from(b64, 'base64'));
  }
}
fs.writeFileSync(out, JSON.stringify(res));
console.log('frames', res.frames, 'points', res.names.length);
await browser.close();
