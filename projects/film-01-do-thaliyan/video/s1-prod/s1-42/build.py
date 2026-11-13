#!/usr/bin/env python3
"""PILOT S1-42 (morning title wide, the end): assets/layers.json + the tables below -> a HyperFrames project.

Approach copied from video/s1-ek/build_ek.py (everything a pure function of time, one proxy tween calls apply(t)),
with real layers instead of board panels:
  wide plate (END-M) < mid plate < medium wide plate with Amma (truly nested, feathered into each other, ONE camera)
  < saree hem patches (drawn states, on fours) < pump woman patches (2 states) < kit (mist, smoke, bird, sun edge)
  < morning grade < title card (the TITLE_* constants, CSS and JS of build_ek.py, unchanged).
Layers come from prod/pilots/s1-42/layers.py. Run: python3 build.py, then
  npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/pilot-s1-42.mp4 .
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 24, 1920, 1080
DUR = 9.0
BW, BH = 1672, 941                 # the wide plate in base px: every layer rect is in these
SAFE = 1.012                       # as build_ek.py: every zoom 1.2% over cover-fit
Z0, Z1, PULL = 3.0, 1.0, 7.5       # ONE eased pull 3.0 to 1.0 over 7.5 s (log zoom, smoothstep)
CREEP = 0.008                      # a 0.8% creep under the whole cut so nothing is frozen after the pull lands
FIX = (0.994, 0.7625)              # the zoom's fixed point in the plate: right edge of the house, the verandah floor
GRADE = (0.18, 0.19)               # morning cut 16: GRADE_START + GRADE_STEP * 15, growing inside the cut

# ---- title card: exactly as video/s1-ek/build_ek.py (TITLE_* and its CSS / JS); only the start time is this cut's
TITLE_FROM = 4.8                   # veil from 4.8 s, title resolved by 7.3 s (0.3 + 2.2 s after the veil starts)
TITLE_POS = (50.0, 77.0)
TITLE_COLOR = "#F2ECE0"
TITLE_SUB = "TWO PLATES"

# ---- saree hem: NO motion (Sourabh 2026-11-13: no wind in this morning, the flutter was not smooth). Amma stays on the
# base drawing for the whole cut. The two hem patches stay in the build, never shown; a schedule here would bring them back.
HEM = [(0, 0)]
# ---- pump woman: 2 states, one full stroke per second
PUMP_PERIOD = 1.0

# ---- kit (positions in % of the wide plate)
MIST = [dict(x0=0, x1=64, y=73.5, h=10, op=0.24, d=-1), dict(x0=30, x1=70, y=75.5, h=7, op=0.16, d=1)]
SMOKE = dict(x=2.6, y=61.5, s=0.5, h=15, lean=0.25)          # cooking smoke thread over the lived-in house, far left
BIRD = dict(x0=63, y0=30, x1=40, y1=22.5, s=1.3, t0=5.5, dur=3.6)   # one bird crosses the sky above the gap at 5.5 s


def build():
    L = json.load(open(os.path.join(HERE, "assets", "layers.json")))
    M = Z0 * SAFE * (1 + CREEP)                      # largest zoom: the layout box is drawn at this size
    cw, ch = W, W * BH / BW                          # cover-fit of the 1672 x 941 plate on 1920 x 1080
    Wl, Hl = cw * M, ch * M
    pc = lambda r: "left:%.5f%%;top:%.5f%%;width:%.5f%%;height:%.5f%%" % (r["x"] / BW * 100, r["y"] / BH * 100, r["w"] / BW * 100, r["h"] / BH * 100)
    X, Y = lambda v: v / 100 * cw, lambda v: v / 100 * ch
    layers = ['<img class="ly" src="assets/wide.png" decoding="sync" alt="" style="left:0;top:0;width:100%;height:100%" />']
    for i in (0, 1):
        layers.append('<img class="ly" data-pump="%d" src="assets/pump%d.png" decoding="sync" alt="" style="%s" />' % (i, i, pc(L["pump%d" % i])))
    layers.append('<img class="ly" src="assets/mid.png" decoding="sync" alt="" style="%s" />' % pc(L["mid"]))
    layers.append('<img class="ly" src="assets/mw.png" decoding="sync" alt="" style="%s" />' % pc(L["mw"]))
    for i, n in ((1, "hemH"), (2, "hemA")):
        layers.append('<img class="ly" data-hem="%d" src="assets/%s.png" decoding="sync" alt="" style="%s;visibility:hidden" />' % (i, n, pc(L[n])))
    layers.append('<div class="ly roof" data-roof style="%s"></div>' % pc(L["roof"]))
    # kit, in cover-fit px inside .ov (scaled with the camera, like build_ek.py)
    kit = []
    for j, f in enumerate(MIST):
        x0, x1, hh = X(f["x0"]), X(f["x1"]), Y(f["h"])
        kit.append('<div class="fx mistw" style="left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx"><div class="mist mist-day" data-mist="%d" '
                   'style="filter:blur(%.0fpx)"></div></div>' % (x0, Y(f["y"]) - hh / 2, x1 - x0, hh, j, min(22, hh * 0.1)))
    f = SMOKE
    wpx, hpx = 150 * f["s"], f["h"] / 100 * ch
    kit.append('<svg class="fx steam" data-smoke style="left:%.1fpx;top:%.1fpx;filter:blur(%.1fpx)" width="%.1f" height="%.1f" viewBox="0 0 %.1f %.1f">'
               '<defs><linearGradient id="sg" gradientUnits="userSpaceOnUse" x1="0" y1="%.1f" x2="0" y2="0">'
               '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.18" stop-color="#fff" stop-opacity="0.9"/>'
               '<stop offset="0.6" stop-color="#fff" stop-opacity="0.5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
               '</linearGradient></defs><path fill="none" stroke="url(#sg)" stroke-linecap="round" stroke-width="%.1f"/></svg>'
               % (X(f["x"]) - wpx / 2, Y(f["y"]) - hpx, max(2.5, 5 * f["s"]), wpx, hpx, wpx, hpx, hpx, 16 * f["s"]))
    kit.append('<svg class="fx bird" data-bird width="24" height="16" viewBox="-12 -8 24 16"><path fill="none" stroke="#2b2b2b" stroke-width="2.2" stroke-linecap="round"/></svg>')
    data = {"fps": FPS, "dur": DUR, "M": M, "Wl": Wl, "Hl": Hl, "cw": cw, "ch": ch, "safe": SAFE, "z0": Z0, "z1": Z1, "pull": PULL,
            "creep": CREEP, "fix": FIX, "grade": GRADE, "titleAt": TITLE_FROM, "hem": HEM, "pumpPeriod": PUMP_PERIOD,
            "mist": [dict(f, seed=j * 1.7 + 0.4, tile=900) for j, f in enumerate(MIST)],
            "smoke": dict(SMOKE, wpx=wpx, hpx=hpx, seed=2.1), "bird": dict(BIRD, seed=0.9)}
    shot = ('<div class="shot"><div class="cam" data-cam style="width:%.2fpx;height:%.2fpx">%s'
            '<div class="ov" style="width:%.2fpx;height:%.2fpx;transform:scale(%.5f)">%s</div></div><div class="grade" data-grade></div></div>'
            % (Wl, Hl, "".join(layers), cw, ch, M, "".join(kit)))
    title = ('<div class="tveil" data-tveil></div><div class="tblack" data-tblack></div>'
             '<div class="title" data-title style="left:%.2f%%;top:%.2f%%"><div class="tmain" data-tmain>DO<span class="tgap"></span>THALIYAN</div>'
             '<div class="trule" data-trule></div><div class="tsub" data-tsub>%s</div></div>' % (TITLE_POS + (TITLE_SUB,)))
    comp = COMP.replace("__SHOT__", shot + title).replace("__DATA__", json.dumps(data)).replace("__DUR__", "%.4f" % DUR).replace("__TITLE_COLOR__", TITLE_COLOR)
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    open(os.path.join(HERE, "compositions", "s142.html"), "w").write(comp)
    open(os.path.join(HERE, "index.html"), "w").write(INDEX.replace("__DUR__", "%.4f" % DUR))
    json.dump(data, open(os.path.join(HERE, "s142-data.json"), "w"), indent=1)
    # the camera, printed for the notes (same maths as the composition)
    for t in (0, 1, 2, 3, 4, 4.8, 5.5, 6.5, 7.5, 9):
        print("t %.1f  zoom %.3f" % (t, zoom(t) / SAFE))
    print("built: %.1f s, %d frames" % (DUR, round(DUR * FPS)))


def zoom(t):
    u = min(1.0, max(0.0, t / PULL)); e = u * u * (3 - 2 * u)
    return SAFE * math.exp(math.log(Z0) + (math.log(Z1) - math.log(Z0)) * e) * (1 + CREEP * (1 - t / DUR))


INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>film-01-do-thaliyan pilot S1-42</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1920px; height: 1080px; overflow: hidden; background: #000; }
#root { position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #000; }
</style>
</head>
<body>
<!-- GENERATED by build.py. Picture only, silent. -->
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1920" data-height="1080">
<div id="sc-s142" data-composition-id="s142" data-composition-src="compositions/s142.html" data-start="0" data-duration="__DUR__" data-track-index="2" data-width="1920" data-height="1080"></div>
</div>
<script>
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""

COMP = """<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<!-- GENERATED by build.py (edit the tables there, not this file). Pilot S1-42: three nested plates under one eased pull,
     drawn hem loop, pump woman, mist, smoke, bird, sun edge on the tin, the title card of build_ek.py. Pure function of time. -->
<style>
[id="s142-root"] { position: absolute; inset: 0; background: #000; overflow: hidden; }
.shot { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; overflow: hidden; }
.cam { position: absolute; left: 0; top: 0; transform-origin: 0 0; will-change: transform; }
.ly { position: absolute; display: block; }
.ov { position: absolute; left: 0; top: 0; transform-origin: 0 0; pointer-events: none; }
.fx { position: absolute; left: 0; top: 0; pointer-events: none; }
/* the sun edge growing on the tin roof: a warm light sweeping in from the sun side, masked to the roof slope */
.roof { -webkit-mask-image: url(assets/roofmask.png); mask-image: url(assets/roofmask.png); -webkit-mask-size: 100% 100%; mask-size: 100% 100%;
  mix-blend-mode: screen; pointer-events: none; }
.steam { overflow: visible; opacity: 0; }
.mistw { overflow: hidden;
  -webkit-mask-image: linear-gradient(to right, transparent 0%, #000 18%, #000 82%, transparent 100%), linear-gradient(to bottom, transparent 0%, #000 30%, #000 70%, transparent 100%);
  -webkit-mask-composite: source-in; mask-image: linear-gradient(to right, transparent 0%, #000 18%, #000 82%, transparent 100%), linear-gradient(to bottom, transparent 0%, #000 30%, #000 70%, transparent 100%);
  mask-composite: intersect; }
.mist { position: absolute; top: 0; height: 100%; background-repeat: repeat-x; background-size: 900px 100%; will-change: transform; }
.mist-day { background-image:
  radial-gradient(ellipse 210px 30% at 14% 50%, rgba(255,252,246,0.95), rgba(255,252,246,0) 100%),
  radial-gradient(ellipse 260px 26% at 44% 42%, rgba(255,252,246,0.85), rgba(255,252,246,0) 100%),
  radial-gradient(ellipse 190px 28% at 70% 58%, rgba(255,252,246,0.9), rgba(255,252,246,0) 100%),
  radial-gradient(ellipse 150px 22% at 92% 46%, rgba(255,252,246,0.8), rgba(255,252,246,0) 100%); }
.bird { overflow: visible; opacity: 0; will-change: transform; }
.grade { position: absolute; inset: 0; background: rgb(255,236,206); mix-blend-mode: soft-light; opacity: 0; pointer-events: none; }
/* title card: a soft dark veil rises from the bottom, the title resolves from a blur while its tracking slowly closes,
   a hairline draws out, the small line follows, then the picture sinks to black under the title */
.tveil { position: absolute; inset: 0; z-index: 997; opacity: 0; pointer-events: none;
  background: linear-gradient(to top, rgba(6,6,6,0.86) 0%, rgba(6,6,6,0.64) 32%, rgba(6,6,6,0.2) 60%, rgba(6,6,6,0) 78%); }
.tblack { position: absolute; inset: 0; z-index: 998; background: #000; opacity: 0; pointer-events: none; }
.title { position: absolute; z-index: 999; transform: translate(-50%, -50%); white-space: nowrap; text-align: center;
  color: __TITLE_COLOR__; display: flex; flex-direction: column; align-items: center; }
.tmain { font-family: "Didot", "Bodoni 72", "Baskerville", serif; font-weight: 400; font-size: 96px; line-height: 1;
  opacity: 0; letter-spacing: 0.44em; padding-left: 0.44em; text-shadow: 0 0 28px rgba(0,0,0,0.45), 0 2px 6px rgba(0,0,0,0.35); }
.tgap { display: inline-block; width: 0.5em; }
.trule { height: 1px; width: 0; margin-top: 30px; background: __TITLE_COLOR__; opacity: 0.7; }
.tsub { font-family: "Didot", "Bodoni 72", serif; font-style: italic; font-size: 24px; letter-spacing: 0.55em;
  padding-left: 0.55em; margin-top: 22px; opacity: 0; text-shadow: 0 0 18px rgba(0,0,0,0.5); }
</style>
<div id="s142-root" data-composition-id="s142" data-width="1920" data-height="1080">
__SHOT__
</div>
<script>
(function () {
  const SID = "s142", DUR = __DUR__, EPS = 1e-4;
  const root = document.getElementById("s142-root");
  const D = __DATA__;
  const TAU = 2 * Math.PI;
  const tq = (k) => root.querySelector("[data-" + k + "]");
  const cam = tq("cam"), grade = tq("grade"), roof = tq("roof");
  const hem = [null, root.querySelector('[data-hem="1"]'), root.querySelector('[data-hem="2"]')];
  const pump = [root.querySelector('[data-pump="0"]'), root.querySelector('[data-pump="1"]')];
  const mist = D.mist.map((f, j) => root.querySelector('[data-mist="' + j + '"]'));
  const smoke = tq("smoke"), smokeP = smoke.querySelector("path"), bird = tq("bird"), birdP = bird.querySelector("path");
  const tveil = tq("tveil"), tblack = tq("tblack"), tmain = tq("tmain"), trule = tq("trule"), tsub = tq("tsub");
  const smooth = (u) => { u = u < 0 ? 0 : u > 1 ? 1 : u; return u * u * (3 - 2 * u); };

  // ONE eased pull in log zoom, about a fixed point of the plate, with a small creep under the whole cut
  function camState(t) {
    const e = smooth(t / D.pull);
    const z = D.safe * Math.exp(Math.log(D.z0) + (Math.log(D.z1) - Math.log(D.z0)) * e) * (1 + D.creep * (1 - t / DUR));
    const sx = (D.fix[0] - 0.5) * D.safe, sy = (D.fix[1] - 0.5) * D.safe;   // screen offsets that centre the plate at the last frame
    return { z: z, cx: D.fix[0] - sx / z, cy: D.fix[1] - sy / z };
  }

  function apply(t0) {
    const t = Math.min(DUR, Math.max(0, t0)) + EPS, fr = Math.floor(t * D.fps + 1e-6);
    const st = camState(t);
    cam.style.transform = "translate(960px,540px) scale(" + (st.z / D.M).toFixed(6) + ") translate(" + (-st.cx * D.Wl).toFixed(3) + "px," + (-st.cy * D.Hl).toFixed(3) + "px)";
    // saree hem: the drawn state for this frame (held on fours or longer)
    let hs = 0;
    for (let i = 0; i < D.hem.length; i++) if (fr >= D.hem[i][0]) hs = D.hem[i][1];
    hem[1].style.visibility = hs === 1 ? "visible" : "hidden";
    hem[2].style.visibility = hs === 2 ? "visible" : "hidden";
    // pump woman: handle up for half a stroke, down for half
    const ps = (Math.floor(fr / (D.pumpPeriod * D.fps / 2)) % 2);
    pump[0].style.visibility = ps === 0 ? "visible" : "hidden";
    pump[1].style.visibility = ps === 1 ? "visible" : "hidden";
    // the sun edge growing on the tin roof
    const g = t / DUR;
    roof.style.background = "linear-gradient(97deg, rgba(255,214,156," + (0.10 + 0.22 * g).toFixed(4) + ") 0%, rgba(255,214,156," + (0.04 + 0.12 * g).toFixed(4) + ") " +
      (18 + 40 * g).toFixed(2) + "%, rgba(255,214,156,0) " + (40 + 55 * g).toFixed(2) + "%)";
    // mist over the gap: wide soft bands, 8 px per second (the kit of build_ek.py)
    for (let j = 0; j < D.mist.length; j++) {
      const f = D.mist[j], sx = (((f.d * 8 * t + f.seed * 140) % f.tile) + f.tile) % f.tile, e = mist[j];
      e.style.left = (-f.tile) + "px"; e.style.width = "calc(100% + " + (2 * f.tile) + "px)";
      e.style.opacity = Math.min(0.6, f.op * 1.3).toFixed(3);
      e.style.transform = "translateX(" + sx.toFixed(2) + "px)";
    }
    // cooking smoke thread (the kit's steam at the "smoke" level)
    {
      const f = D.smoke, Wd = f.wpx, Hd = f.hpx, N = 16, ph = f.seed, T = 3.6, amp = Wd * 0.15, x0 = Wd / 2;
      smoke.style.opacity = "0.32";
      let d = "", qx = 0, qy = 0;
      for (let i = 0; i <= N; i++) {
        const v = i / N;
        const px = x0 + amp * Math.pow(v, 0.8) * Math.sin(TAU * (v * 1.15 - t / T) + ph) + f.lean * Hd * v * v, py = Hd * (1 - v);
        if (i === 0) d = "M" + px.toFixed(1) + " " + py.toFixed(1);
        else d += " Q" + qx.toFixed(1) + " " + qy.toFixed(1) + " " + ((qx + px) / 2).toFixed(1) + " " + ((qy + py) / 2).toFixed(1);
        qx = px; qy = py;
      }
      smokeP.setAttribute("d", d);
      smokeP.setAttribute("opacity", (0.8 + 0.2 * Math.sin(TAU * t / 5.3 + ph)).toFixed(3));
    }
    // one bird crossing the free sky above the gap
    {
      const f = D.bird, u = (t - f.t0) / f.dur;
      if (u <= 0 || u >= 1) bird.style.opacity = "0";
      else {
        const px = (f.x0 + (f.x1 - f.x0) * u) / 100 * D.cw, py = (f.y0 + (f.y1 - f.y0) * u) / 100 * D.ch + 3 * Math.sin(TAU * t / 1.7 + f.seed);
        const dy = 4.5 * Math.sin(TAU * 2.6 * t + f.seed);
        birdP.setAttribute("d", "M-9 " + dy.toFixed(2) + " Q-4 " + (-0.6 * dy - 1).toFixed(2) + " 0 0 Q4 " + (-0.6 * dy - 1).toFixed(2) + " 9 " + dy.toFixed(2));
        bird.style.opacity = (0.7 * smooth(u / 0.08)).toFixed(3);
        bird.style.transform = "translate(" + px.toFixed(2) + "px," + py.toFixed(2) + "px) scale(" + f.s + ")";
      }
    }
    grade.style.opacity = (D.grade[0] + (D.grade[1] - D.grade[0]) * g).toFixed(4);
    // ---- title card: the maths of build_ek.py, unchanged
    const u = t - D.titleAt, tail = DUR - D.titleAt;
    tveil.style.opacity = smooth(u / 2.5).toFixed(4);
    const m = smooth((u - 0.3) / 2.2);
    tmain.style.opacity = m.toFixed(4);
    tmain.style.filter = "blur(" + ((1 - m) * 10).toFixed(2) + "px)";
    const ls = 0.44 - 0.1 * Math.min(1, Math.max(0, (u - 0.3) / (tail - 0.3)));
    tmain.style.letterSpacing = ls.toFixed(4) + "em"; tmain.style.paddingLeft = ls.toFixed(4) + "em";
    trule.style.width = (180 * smooth((u - 1.3) / 1.4)).toFixed(2) + "px";
    tsub.style.opacity = (0.8 * smooth((u - 1.6) / 1.6)).toFixed(4);
    tblack.style.opacity = smooth((t - (DUR - 1.2)) / 1.2).toFixed(4);
  }

  const proxy = { _t: 0 };
  Object.defineProperty(proxy, "t", { get() { return this._t; }, set(v) { this._t = v; apply(v); } });
  const master = gsap.timeline({ paused: true });
  master.fromTo(proxy, { t: 0 }, { t: DUR, duration: DUR, ease: "none", immediateRender: false }, 0);
  apply(0);
  window.__timelines[SID] = master;
})();
</script>
</template></body></html>
"""

if __name__ == "__main__":
    build()
