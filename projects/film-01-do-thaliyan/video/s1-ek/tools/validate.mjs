// Check every output frame from the same maths the composition runs (ek-core.js + ek-data.json):
// 1. no image edge inside the frame while a panel is visible, 2. black only inside the planned BLACK cut, 3. every other frame has a fully opaque picture, 4. no two frames share a camera state
// (no frozen stretch), 5. every panel is the top picture at full opacity for at least one frame, in board order.
// Usage: node video/s1-ek/tools/validate.mjs
import { readFileSync } from "fs";
import { dirname, join } from "path";
import { fileURLToPath } from "url";
const here = dirname(dirname(fileURLToPath(import.meta.url)));
const EkCore = new Function(readFileSync(join(here, "ek-core.js"), "utf8").replace(/if \(typeof module[^\n]*/, "") + "; return EkCore;")();
const D = JSON.parse(readFileSync(join(here, "ek-data.json"), "utf8"));
const core = EkCore(D), N = Math.round(D.dur * D.fps);
const worst = {}; let bad = 0, black = [], fades = [], prevKey = "", mixes = {}, solo = D.shots.map(() => 0), order = [];
const fail = (m) => { bad++; if (bad < 40) console.log("FAIL " + m); };
for (let n = 0; n < N; n++) {
  const t = n / D.fps; let top = 0, any = 0, key = "", vis = [], topIdx = -1;
  D.shots.forEach((sh, i) => {
    const st = core.shotState(sh, t);
    if (st.op <= 0) return;
    any = Math.max(any, st.op); if (st.op >= 1) { top = 1; topIdx = i; } vis.push(sh.id);
    key += sh.id + ":" + st.cx.toFixed(6) + "," + st.cy.toFixed(6) + "," + st.z.toFixed(6) + "," + st.r.toFixed(5) + "," + st.op.toFixed(4) + ";";
    for (const [x, y] of core.corners(sh, st))
      if (x < 0.5 || y < 0.5 || x > sh.Wl - 0.5 || y > sh.Hl - 0.5) {
        const o = Math.max(-x, -y, x - sh.Wl, y - sh.Hl);
        worst[sh.id] = Math.max(worst[sh.id] || 0, o); fail(`edge ${sh.id} frame ${n} (${t.toFixed(3)} s) by ${o.toFixed(1)} px`);
      }
    if (st.s > 1.000001) fail(`scale above 1 ${sh.id} frame ${n}`);
  });
  if (vis.length === 1 && topIdx >= 0) { if (!solo[topIdx]) order.push(topIdx); solo[topIdx]++; }
  if (!any) black.push(n); else if (!top) fades.push(n);
  if (vis.length > 2) fail(`three panels mixed at frame ${n}: ${vis.join(" ")}`);
  if (vis.length > 1) mixes[vis.length] = (mixes[vis.length] || 0) + 1;
  if (any && key === prevKey) fail(`same state as previous frame at ${n}`);
  prevKey = key;
}
const runs = (a) => { const r = []; a.forEach((n) => { const l = r[r.length - 1]; if (l && l[1] === n - 1) l[1] = n; else r.push([n, n]); }); return r; };
const show = (r) => r.map(([a, b]) => `${a}-${b} (${(a / D.fps).toFixed(3)} to ${((b + 1) / D.fps).toFixed(3)} s)`).join(", ");
const br = runs(black), b0 = Math.round(D.black[0][0] * D.fps), b1 = Math.round(D.black[0][1] * D.fps) - 1;
if (br.length !== 1 || br[0][0] !== b0 || br[0][1] !== b1) fail(`black frames ${show(br)}; planned ${b0}-${b1} (the BLACK cut)`);
D.shots.forEach((sh, i) => { if (!solo[i]) fail(`panel ${sh.id} is never alone on screen at full opacity`); });
for (let i = 1; i < order.length; i++) if (order[i] < order[i - 1]) fail(`panel order broken at ${D.shots[order[i]].id}`);
if (N !== 3228) fail(`frames ${N}, expected 3228 (134.5 s)`);
const shortest = D.shots.map((sh, i) => [solo[i], sh.id]).sort((a, b) => a[0] - b[0]).slice(0, 4).map(([n, id]) => `${id} ${n}`).join(", ");
console.log("frames", N, "| black frames:", show(br) || "none");
console.log("fade from black frames:", show(runs(fades)) || "none");
console.log("panel layers:", D.shots.length, "| frames inside a dissolve:", mixes[2] || 0, "| fewest solo frames:", shortest);
console.log(bad ? `FAILED: ${bad} problems` : "OK: no edges, black only where planned, no repeated states, every panel shown in order");
process.exit(bad ? 1 : 0);
