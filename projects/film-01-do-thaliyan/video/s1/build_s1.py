#!/usr/bin/env python3
"""Scene 1 picture cut (work in progress): timeline-s1.json + the SHOTS table below -> a HyperFrames project.

Writes index.html, compositions/s1.html and s1-data.json (read by tools/validate.mjs and tools/preview.py).
Run from anywhere:  python3 video/s1/build_s1.py
Then:               node video/s1/tools/validate.mjs      (edges, black, coverage for every frame)
                    video/s1/tools/render.sh               (render/s1-picture-v1.mp4)

Camera: every shot is one still laid out larger than the frame; a window (centre cx, cy in image fractions,
zoom z over cover-fit, turn r in degrees) moves over it, linear in time across the WHOLE visible span of the
shot (its slot plus the dissolve overlaps), so nothing stops under a dissolve.
Transitions are set on the incoming shot: ("x", n) = n frame cross dissolve centred on the cut,
("fadeup", n) = n frame fade up from black starting at the cut. The cut to BLACK is hard.
"""
import json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))
FPS, W, H = 24, 1920, 1080
TITLE_AT, TITLE_FADE = 126.0, 2.5  # 5 s before the end; full by 128.5 s, holds to 131 s

SAFE = 1.012  # every zoom is taken 1.2% over cover-fit so a window at "1.00" never sits exactly on the image edge
C = lambda cx, cy, z, r=0: {"cx": cx, "cy": cy, "z": z * SAFE, "r": r}
# id: (transition in, camera from, camera to, extras)
SHOTS = {
    # tilt down from the bulb to the door (eased, settles for the last second) with a slow push so it never stops
    "S1-01": (("fadeup", 18), C(0.620, 0.385, 1.30), C(0.665, 0.640, 1.46), {"posEase": "sineIO", "posFrac": 0.86}),
    "S1-02": (("x", 6), C(0.500, 0.500, 1.00), C(0.470, 0.565, 1.15), {}),
    # square frame: the spare height is used as a tilt from her bent head down to the two plates
    "S1-03": (("x", 8), C(0.500, 0.490, 1.00), C(0.470, 0.660, 1.12), {}),
    "S1-03b": (("x", 16), C(0.550, 0.540, 1.08), C(0.500, 0.550, 1.19, 2.0), {}),
    # THE frame, square source: slow tilt down that settles on her and both plates, tiny push
    "S1-04": (("x", 12), C(0.500, 0.450, 1.00), C(0.510, 0.560, 1.04), {}),
    "S1-05": (("x", 12), C(0.500, 0.500, 1.00), C(0.585, 0.500, 1.16), {}),
    "S1-06": (("x", 6), C(0.500, 0.500, 1.00), C(0.580, 0.553, 1.12), {"mist": "night"}),
    "S1-07": (("x", 16), C(0.560, 0.500, 1.00), C(0.620, 0.560, 1.15), {}),
    "S1-08": (("x", 16), C(0.530, 0.500, 1.00), C(0.585, 0.565, 1.15), {}),
    "S1-09": (("x", 8), C(0.600, 0.550, 1.20), C(0.500, 0.500, 1.00), {"mist": "night"}),
    "S1-10": (("x", 6), C(0.500, 0.500, 1.00), C(0.600, 0.565, 1.15), {}),
    "S1-11": (("fadeup", 12), C(0.500, 0.500, 1.00), C(0.575, 0.575, 1.18), {}),
    "S1-12": (("x", 6), C(0.500, 0.500, 1.00), C(0.550, 0.500, 1.18), {}),
    "S1-13": (("x", 6), C(0.500, 0.500, 1.00), C(0.560, 0.500, 1.12), {}),
    # S1-14 and S1-14b share ONE camera (camGroup): a single push with an 8 frame face crossfade inside it
    # (two drawings, heads about 10 px apart: at 12 frames the double face showed, so it is kept short)
    "S1-14": (("x", 6), C(0.500, 0.405, 1.00), C(0.560, 0.462, 1.15), {"camGroup": "c14"}),
    "S1-14b": (("x", 8), None, None, {"camGroup": "c14"}),
    "S1-15": (("x", 20), C(0.580, 0.480, 1.12), C(0.530, 0.500, 1.00), {}),
    "S1-15b": (("x", 20), C(0.610, 0.515, 1.18), C(0.500, 0.500, 1.00), {"mist": "day", "title": True}),
}


def build():
    tlj = json.load(open(os.path.join(PROJ, "timeline-s1.json")))
    assert tlj["fps"] == FPS and tlj["size"] == [W, H]
    DUR = float(tlj["total"])
    cuts = tlj["cuts"]
    assert abs(sum(c["secs"] for c in cuts) - DUR) < 1e-6
    shots = []
    for c in cuts:
        if c["frame"] is None:
            continue
        sid = c["id"]
        (kind, n), frm, to, ex = SHOTS[sid]
        im = Image.open(os.path.join(HERE, "frames-hd", sid + ".png"))
        iw, ih = im.size
        cover = max(W / iw, H / ih)
        start, end = float(c["start"]), float(c["start"] + c["secs"])
        if kind == "x":
            in0, in1 = start - n / 2 / FPS, start + n / 2 / FPS
        else:
            in0, in1 = start, start + n / FPS
        shots.append({"id": sid, "img": "frames-hd/%s.png" % sid, "iw": iw, "ih": ih, "cover": cover,
                      "start": start, "end": end, "in0": in0, "in1": in1, "kind": kind, "n": n,
                      "from": frm, "to": to, **ex})
    # hide time: when the next shot fully covers this one; a hard cut to BLACK hides it on its own end
    for i, s in enumerate(shots):
        nxt = shots[i + 1] if i + 1 < len(shots) else None
        if nxt is None:
            s["hide"] = DUR + 1
        elif nxt["kind"] == "fadeup":
            s["hide"] = s["end"]  # cut to black
        else:
            s["hide"] = nxt["in1"]
    # camera spans: own visible span, or the whole group's span with the group's from/to
    groups = {}
    for s in shots:
        g = s.get("camGroup")
        if g:
            groups.setdefault(g, []).append(s)
    for s in shots:
        g = groups.get(s.get("camGroup"))
        if g:
            s["cam0"], s["cam1"] = g[0]["in0"], min(g[-1]["hide"], DUR)
            s["from"], s["to"] = g[0]["from"], g[0]["to"]
        else:
            s["cam0"], s["cam1"] = s["in0"], min(s["hide"], DUR)
        s["M"] = max(s["from"]["z"], s["to"]["z"])  # layout at the largest zoom: CSS scale never goes above 1
        s["Wl"], s["Hl"] = s["iw"] * s["cover"] * s["M"], s["ih"] * s["cover"] * s["M"]
        s.setdefault("posEase", "none"); s.setdefault("posFrac", 1)
    data = {"fps": FPS, "w": W, "h": H, "dur": DUR, "titleAt": TITLE_AT, "titleFade": TITLE_FADE, "shots": shots}
    json.dump(data, open(os.path.join(HERE, "s1-data.json"), "w"), indent=1)

    core = open(os.path.join(HERE, "s1-core.js")).read().replace('if (typeof module !== "undefined") module.exports = S1Core;', "")
    shots_html = []
    for i, s in enumerate(shots):
        cw, ch = s["iw"] * s["cover"], s["ih"] * s["cover"]  # cover-fit size: overlay units = screen px at zoom 1
        ov = ""
        if s.get("steam"):
            ov += '<div class="ov" style="width:%.2fpx;height:%.2fpx;transform:scale(%.5f)">%s</div>' % (
                cw, ch, s["M"], "".join('<div class="wisp" data-steam="%s" data-i="%d"></div>' % (s["steam"], k) for k in range(STEAM[s["steam"]]["n"])))
        if s.get("title"):
            ov += '<div class="ov" style="width:%.2fpx;height:%.2fpx;transform:scale(%.5f)"><div class="title" data-title style="left:%.1fpx;top:%.1fpx">DO THALIYAN</div></div>' % (
                cw, ch, s["M"], TITLE_POS[0] * cw, TITLE_POS[1] * ch)
        mist = '<div class="mist mist-%s" data-mist="%s"></div>' % (s["mist"], s["mist"]) if s.get("mist") else ""
        shots_html.append(
            '<div class="shot" data-shot="%d" style="z-index:%d"><div class="cam" style="width:%.2fpx;height:%.2fpx">'
            '<img src="%s" decoding="sync" alt="" />%s</div>%s</div>' % (i, i + 1, s["Wl"], s["Hl"], s["img"], ov, mist))
    comp = COMP.replace("__SHOTS__", "\n".join(shots_html)).replace("__CORE__", core) \
        .replace("__DATA__", json.dumps(data)).replace("__STEAM__", json.dumps(STEAM)).replace("__DUR__", "%.4f" % DUR)
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    open(os.path.join(HERE, "compositions", "s1.html"), "w").write(comp)
    open(os.path.join(HERE, "index.html"), "w").write(INDEX.replace("__DUR__", "%.4f" % DUR))
    print("built: %d shots, %.1f s, %d frames" % (len(shots), DUR, round(DUR * FPS)))


# NOT USED in v1 (tried, read as light bars, not steam: see BUILD-NOTES suggestions). Kept so a shot can opt in with {"steam": "s07"}.
# steam wisps, in cover-fit px of the shot's image (x, y = where the wisp is born; rise in px)
# s07: steam thins and stops over the first 4.5 s (time passes). s04: both plates steam through the whole shot.
STEAM = {
    "s07": {"n": 5, "src": [[1150, 640], [1235, 600], [1320, 655], [1420, 610], [1745, 470]], "rise": 270, "period": 3.4,
            "w": 78, "h": 260, "peak": 0.62, "env": [0.0, 1.0, 4.6, 0.0]},
    "s04": {"n": 6, "src": [[150, 1335], [215, 1350], [95, 1345], [1000, 1370], [1070, 1375], [940, 1372]], "rise": 300, "period": 4.2,
            "w": 74, "h": 250, "peak": 0.34, "env": None},
}
TITLE_POS = (0.440, 0.135)  # centre of the title in S1-15b image fractions (the pale sky between the trees)

INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>film-01-do-thaliyan Scene 1 picture</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1920px; height: 1080px; overflow: hidden; background: #000; }
#root { position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #000; }
</style>
</head>
<body>
<!-- GENERATED by build_s1.py. Picture only: the sound is muxed by the orchestrator. -->
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1920" data-height="1080">
<div id="sc-s1" data-composition-id="s1" data-composition-src="compositions/s1.html" data-start="0" data-duration="__DUR__" data-track-index="2" data-width="1920" data-height="1080"></div>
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
<!--
  GENERATED by build_s1.py (edit the SHOTS table there, not this file).
  Do Thaliyan, Scene 1, picture cut from the storyboard frames: camera moves, dissolves, black, the title.
  Everything is a pure function of time: one linear tween drives a proxy whose setter calls apply(t).
-->
<style>
[id="s1-root"] { position: absolute; inset: 0; background: #000; overflow: hidden; }
.shot { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; overflow: hidden; visibility: hidden; opacity: 0; }
.cam { position: absolute; left: 0; top: 0; transform-origin: 0 0; will-change: transform; }
.cam img { position: absolute; left: 0; top: 0; width: 100%; height: 100%; display: block; }
.ov { position: absolute; left: 0; top: 0; transform-origin: 0 0; pointer-events: none; }
.wisp { position: absolute; left: 0; top: 0; border-radius: 50%; opacity: 0;
  background: radial-gradient(ellipse at 50% 55%, rgba(255,255,255,0.95) 0%, rgba(255,255,255,0.45) 38%, rgba(255,255,255,0) 70%);
  filter: blur(10px); will-change: transform, opacity; }
.title { position: absolute; transform: translate(-50%, -50%); white-space: nowrap; opacity: 0;
  font-family: "Didot", "Bodoni 72", "Baskerville", "Times New Roman", serif; font-weight: 400;
  font-size: 64px; letter-spacing: 0.32em; padding-left: 0.32em; color: #141414; }
.mist { position: absolute; left: -1400px; width: 4720px; pointer-events: none; opacity: 0; will-change: transform; }
.mist-night { top: 560px; height: 420px; filter: blur(36px);
  background: radial-gradient(ellipse 520px 110px at 12% 55%, rgba(210,215,225,0.55), rgba(210,215,225,0) 70%),
              radial-gradient(ellipse 700px 130px at 38% 40%, rgba(210,215,225,0.45), rgba(210,215,225,0) 70%),
              radial-gradient(ellipse 460px 100px at 61% 62%, rgba(210,215,225,0.5), rgba(210,215,225,0) 70%),
              radial-gradient(ellipse 640px 120px at 86% 46%, rgba(210,215,225,0.45), rgba(210,215,225,0) 70%); }
.mist-day { top: 470px; height: 460px; filter: blur(40px);
  background: radial-gradient(ellipse 600px 120px at 10% 50%, rgba(255,255,255,0.7), rgba(255,255,255,0) 70%),
              radial-gradient(ellipse 760px 140px at 35% 62%, rgba(255,255,255,0.6), rgba(255,255,255,0) 70%),
              radial-gradient(ellipse 520px 110px at 60% 44%, rgba(255,255,255,0.65), rgba(255,255,255,0) 70%),
              radial-gradient(ellipse 680px 130px at 85% 58%, rgba(255,255,255,0.6), rgba(255,255,255,0) 70%); }
</style>
<div id="s1-root" data-composition-id="s1" data-width="1920" data-height="1080">
__SHOTS__
</div>
<script>
(function () {
  const SID = "s1", DUR = __DUR__;
  const root = document.getElementById("s1-root");
  __CORE__
  const DATA = __DATA__, STEAM = __STEAM__;
  const core = S1Core(DATA);
  const els = DATA.shots.map((sh, i) => {
    const el = root.querySelector('[data-shot="' + i + '"]');
    return { el: el, cam: el.querySelector(".cam"), wisps: Array.from(el.querySelectorAll(".wisp")),
             mist: el.querySelector(".mist"), title: el.querySelector("[data-title]") };
  });
  // wisp box sizes once
  els.forEach((e) => e.wisps.forEach((w) => { const S = STEAM[w.dataset.steam]; w.style.width = S.w + "px"; w.style.height = S.h + "px"; }));
  const frac = (v) => v - Math.floor(v);
  const smooth = (u) => { u = u < 0 ? 0 : u > 1 ? 1 : u; return u * u * (3 - 2 * u); };
  const MIST = { night: { op: 0.22, v: 26 }, day: { op: 0.36, v: -34 } };

  function apply(t) {
    for (let i = 0; i < DATA.shots.length; i++) {
      const sh = DATA.shots[i], e = els[i], st = core.shotState(sh, t);
      if (st.op <= 0) { if (e.vis !== 0) { e.el.style.visibility = "hidden"; e.el.style.opacity = "0"; e.vis = 0; } continue; }
      e.vis = 1;
      e.el.style.visibility = "visible";
      e.el.style.opacity = st.op.toFixed(4);
      e.cam.style.transform = "translate(960px,540px) rotate(" + st.r.toFixed(4) + "deg) scale(" + st.s.toFixed(6) + ") translate(" +
        (-st.cx * sh.Wl).toFixed(3) + "px," + (-st.cy * sh.Hl).toFixed(3) + "px)";
      const lt = t - sh.in0; // local time since the shot first shows
      // steam: each wisp is born at its source, rises, widens, sways a little and fades; all from time alone
      for (const w of e.wisps) {
        const S = STEAM[w.dataset.steam], k = +w.dataset.i, src = S.src[k];
        const ph = frac(lt / (S.period * (1 + 0.11 * (k % 3))) + k * 0.37);
        const env = S.env ? 1 - smooth((lt - S.env[0] - 0.4 * k) / (S.env[2] - S.env[0] - 0.4 * k)) : 1;
        const a = S.peak * env * Math.pow(Math.sin(Math.PI * ph), 1.6);
        const x = src[0] - S.w / 2 + 26 * Math.sin(2 * Math.PI * (ph * 0.9 + k * 0.23)) + 18 * ph * (k % 2 ? 1 : -1);
        const y = src[1] - S.h - S.rise * ph;
        w.style.opacity = a.toFixed(4);
        w.style.transform = "translate(" + x.toFixed(2) + "px," + y.toFixed(2) + "px) scale(" + (0.55 + 0.75 * ph).toFixed(4) + "," + (0.8 + 0.5 * ph).toFixed(4) + ")";
      }
      if (e.mist) {
        const M = MIST[e.mist.dataset.mist];
        e.mist.style.opacity = M.op;
        e.mist.style.transform = "translateX(" + (M.v * lt).toFixed(2) + "px)";
      }
      if (e.title) e.title.style.opacity = (0.92 * smooth((t + core.EPS - DATA.titleAt) / DATA.titleFade)).toFixed(4);
    }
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
