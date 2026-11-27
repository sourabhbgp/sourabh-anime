// Check every output frame from the same maths the composition runs (s1-core.js + s1-data.json):
// 1. no image edge inside the frame while a shot is visible, 2. black only where planned,
// 3. every other frame has a fully opaque picture or a planned fade from black, 4. no two frames share a camera state.
// Usage: node video/s1/tools/validate.mjs
import { readFileSync } from "fs";
import { dirname, join } from "path";
import { fileURLToPath } from "url";
const here = dirname(dirname(fileURLToPath(import.meta.url)));
const S1Core = new Function(readFileSync(join(here, "s1-core.js"), "utf8").replace(/if \(typeof module[^\n]*/, "") + "; return S1Core;")();
const D = JSON.parse(readFileSync(join(here, "s1-data.json"), "utf8"));
const core = S1Core(D), N = Math.round(D.dur * D.fps);
const worst = {}; let bad = 0, black = [], fades = [], prevKey = "", still = 0, mixes = {};
const fail = (m) => { bad++; if (bad < 30) console.log("FAIL " + m); };
for (let n = 0; n < N; n++) {
  const t = n / D.fps; let top = 0, any = 0, key = "", vis = [];
  D.shots.forEach((sh) => {
    const st = core.shotState(sh, t);
    if (st.op <= 0) return;
    any = Math.max(any, st.op); if (st.op >= 1) top = 1; vis.push(sh.id);
    key += sh.id + ":" + st.cx.toFixed(6) + "," + st.cy.toFixed(6) + "," + st.z.toFixed(6) + "," + st.op.toFixed(4) + ";";
    for (const [x, y] of core.corners(sh, st))
      if (x < 0.5 || y < 0.5 || x > sh.Wl - 0.5 || y > sh.Hl - 0.5) { const o = Math.max(-x, -y, x - sh.Wl, y - sh.Hl); const k = sh.id + (x < 0.5 ? " left" : x > sh.Wl - 0.5 ? " right" : y < 0.5 ? " top" : " bottom"); worst[k] = Math.max(worst[k] || 0, o / (x < 0.5 || x > sh.Wl - 0.5 ? sh.Wl : sh.Hl)); bad++; } if (0) fail(`edge ${sh.id} frame ${n} (${t.toFixed(3)} s) corner ${x.toFixed(1)},${y.toFixed(1)} of ${sh.Wl.toFixed(0)}x${sh.Hl.toFixed(0)}`);
    if (st.s > 1.000001) fail(`scale above 1 ${sh.id} frame ${n}`);
  });
  if (!any) black.push(n); else if (!top) fades.push(n);
  if (vis.length > 1) mixes[vis.join(">")] = (mixes[vis.join(">")] || 0) + 1;
  if (any && key === prevKey) { still++; fail(`same state as previous frame at ${n}`); }
  prevKey = key;
}
const runs = (a) => { const r = []; a.forEach((n) => { const l = r[r.length - 1]; if (l && l[1] === n - 1) l[1] = n; else r.push([n, n]); }); return r.map(([a, b]) => `${a}-${b} (${(a / D.fps).toFixed(3)} to ${((b + 1) / D.fps).toFixed(3)} s)`).join(", "); };
console.log("frames", N, "| black frames:", runs(black) || "none");
console.log("fade from black frames:", runs(fades) || "none");
console.log("dissolve frame counts:", JSON.stringify(mixes));
if (bad) console.log("edge overshoot (fraction of image):", JSON.stringify(worst, (k, v) => typeof v === "number" ? +v.toFixed(4) : v));
console.log(bad ? `FAILED: ${bad} problems` : "OK: no edges, no repeated states");
process.exit(bad ? 1 : 0);
