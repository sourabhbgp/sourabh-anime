// Job 5 check: on every drawing of the shot, every sole point that is on the ground lies on the plate's cobbled path
// (between the far and near edges measured in JOB4.md), and the frame never leaves the plate.
import { execFileSync } from 'node:child_process';
const expr = `(() => { const S = window.__shot, o = []; for (const k of ['L','R']) for (const n of ['ball','heel']) { const p = S.sole(k)[n]; if (p.world[1] < 0.03) o.push(p.plate.map(Math.round)); } return o; })()`;
const frames = Array.from({ length: 24 }, (_, i) => i * 3).join(',');
const out = execFileSync('node', [new URL('./shot-eval.mjs', import.meta.url).pathname, expr, frames], { encoding: 'utf8' });
let bad = 0, n = 0, minM = 1e9;
for (const line of out.trim().split('\n')) {
  const [f, json] = [line.slice(0, line.indexOf(' ')), line.slice(line.indexOf(' ') + 1)];
  for (const [x, y] of JSON.parse(json)) {
    const far = 1122 + 0.069 * (5960 - x), near = 1122 + 0.1823 * (5960 - x);
    n++; minM = Math.min(minM, y - far, near - y);
    if (y < far || y > near) { bad++; console.log('OFF PATH frame', f, x, y, 'path', Math.round(far), Math.round(near)); }
  }
}
console.log(`${n} planted sole points on 24 drawings, ${bad} off the path, nearest to an edge: ${Math.round(minM)} plate px`);
const need = execFileSync('node', [new URL('./shot-eval.mjs', import.meta.url).pathname, 'window.__shot.plateNeed()', '0'], { encoding: 'utf8' });
console.log('frame reaches (plate px, must be inside 0..4096 x 0..2048):', need.trim());
