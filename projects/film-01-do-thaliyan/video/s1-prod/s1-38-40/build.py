#!/usr/bin/env python3
"""PILOT S1-38 + S1-40 (FACE method): prod/pilots/s1-38-40 layers -> a HyperFrames project in this folder.

Layers (each its own camera factor = parallax):
  BG    BG-FF.png, the FACE-FRONT crop of the shared CU-M plate, soft focus, + leaf shadows (code, multiply)
  CHAR  CHAR-base-cut.png, the ONE locked head and body (smile), + feature patches (UPPER, LOWER, EYES), throat
        patches (swallow), loose-strand states (hair loop). Patches only ever fade or swap in place.
Everything is a pure function of the frame: build.py writes one row per frame (camera, breath, which patch at which
opacity), the composition only looks the row up. Nothing is warped, rotated or skewed; no whole-head swap.

Run:  uv run -q --with pillow --with numpy python build.py
      npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/pilot-s1-38-40.mp4 .
"""
import json, math, os, random
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
SRC = os.path.join(PROJ, "prod", "pilots", "s1-38-40")
FPS, W, H = 24, 1920, 1080
SAFE = 1.012
SRC_W, SRC_H = 3344, 1882
BG_K = 0.55                      # the background takes 55% of the character's push and drift (it is further away)

# ---------------------------------------------------------------- timeline (frames inside each cut)
CUTS = [
    {"id": "S1-38", "frames": 108, "film": 107.1},   # 4.5 s
    {"id": "S1-40", "frames": 158, "film": 114.6},   # 6.6 s (158.4 frames: 158)
]
TOTAL = sum(c["frames"] for c in CUTS)

def lerp(a, b, u): return a + (b - a) * u
def smooth(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

def camera(ci, f):
    """character-layer camera: zoom over cover-fit and window centre (image fractions)."""
    if ci == 0:                                   # S1-38: push 1.00 to 1.08, drifting toward her face
        u = f / CUTS[0]["frames"]
        return lerp(1.00, 1.08, u), lerp(0.50, 0.56, u), lerp(0.50, 0.46, u)
    # S1-40: continues 1.08 to 1.20; the push stops at 5.1 s into a 0.5% creep (speed eased over 0.9 s, no kink)
    n, stop = CUTS[1]["frames"], 5.1 * FPS
    z_stop, z_end = 1.194, 1.20
    v1, v2 = (z_stop - 1.08) / stop, (z_end - z_stop) / (n - stop)
    def speed(x):
        return lerp(v1, v2, smooth((x - (stop - 16)) / 22))
    z, x = 1.08, 0.0
    while x < f:                                  # integrate the speed in quarter frames
        z += speed(x) * 0.25; x += 0.25
    zN, x = 1.08, 0.0
    while x < n:
        zN += speed(x) * 0.25; x += 0.25
    z = 1.08 + (z - 1.08) * (z_end - 1.08) / (zN - 1.08)
    u = (z - 1.08) / (z_end - 1.08)
    return z, lerp(0.56, 0.585, u), lerp(0.46, 0.44, u)

def clampc(c, z):
    hw = 0.5 / z + 0.0006
    return min(max(c, hw), 1 - hw)

def breath(ci, f):
    """whole character layer, screen px up. S1-38: a small breath in while she listens, then held.
    S1-40: held, then one slow breath out as the eyes lower (4.0 s)."""
    if ci == 0:
        return 1.6 * smooth(f / 62.0)
    return 1.6 - 2.6 * smooth((f - 96) / 40.0)

# face patches: (cut, patch name, [(frame, opacity), ...]) piecewise linear, 0 outside
def xf(start, n):                                 # fade in over n frames starting at `start`: first shown frame > 0
    return [(start - 1, 0.0), (start + n - 1, 1.0)]

END38, END40 = CUTS[0]["frames"], CUTS[1]["frames"]
FACE = [
    # ---- S1-38: smile (the base drawing) to 2.7 s, a real 4 f blink, then the smile stiffens through one in-between
    (0, "blinkhalf-EYES", [(65, 1), (65.99, 1), (66, 0), (67.99, 0), (68, 1), (68.99, 1), (69, 0)]),
    (0, "blinkshut-EYES", [(66, 1), (67.99, 1), (68, 0)]),
    # every muscle change is DRAWN swaps through its one in-between (state, in-between held, target): a crossfade over
    # line art showed two lid lines, two mouth lines and doubled folds at full size (CHECK-r1, Q9)
    (0, "stiff_ib-UPPER", [(69, 1), (73.99, 1), (74, 0)]),
    (0, "stiff_ib-LOWER", [(69, 1), (73.99, 1), (74, 0)]),
    (0, "stiff-UPPER", [(74, 1), (END38, 1)]),
    (0, "stiff-LOWER", [(74, 1), (END38, 1)]),
    # ---- S1-40: stiff 1.2 s; mouth sinks through an in-between; cheeks drop, brows pull; eyes lower, lips press
    (1, "stiff-UPPER", [(0, 1), (74.99, 1), (75, 0)]),
    (1, "stiff-LOWER", [(0, 1), (28.99, 1), (29, 0)]),
    (1, "sink_ib-LOWER", [(29, 1), (34.99, 1), (35, 0)]),
    (1, "level-LOWER", [(35, 1), (74.99, 1), (75, 0)]),
    (1, "drop_ib-UPPER", [(75, 1), (80.99, 1), (81, 0)]),
    (1, "drop_ib-LOWER", [(75, 1), (80.99, 1), (81, 0)]),
    (1, "dropped-UPPER", [(81, 1), (95.99, 1), (96, 0)]),
    (1, "dropped-LOWER", [(81, 1), (98.99, 1), (99, 0)]),
    # the eyes lower as DRAWN swaps (a crossfade of two eye positions shows a double iris): in-between held 3 f, then lowered
    (1, "low_ib-UPPER", [(96, 1), (98.99, 1), (99, 0)]),
    (1, "low-UPPER", [(99, 1), (END40, 1)]),
    # lips press: drawn swap through one in-between held 5 f, LOWER mask only (the 10 f fade doubled the chin lines)
    (1, "press_ib-LOWER", [(99, 1), (103.99, 1), (104, 0)]),
    (1, "press_end-LOWER", [(104, 1), (END40, 1)]),
]
# paint order of the face patches (later = on top): in-betweens under their targets, blink on top
ORDER = ["stiff_ib-UPPER", "stiff_ib-LOWER", "stiff-UPPER", "stiff-LOWER", "sink_ib-LOWER", "level-LOWER",
         "drop_ib-UPPER", "drop_ib-LOWER", "dropped-UPPER", "dropped-LOWER", "low_ib-UPPER", "low-UPPER",
         "press_ib-LOWER", "press_end-LOWER", "blinkhalf-EYES", "blinkshut-EYES"]

# loose strand: drawn states 1 (rest) < 4 < 2 < 3 (furthest), a gust = 4, 2, 3, 2, 4 on held drawings, then rest
GUST = [(4, 3), (2, 3), (3, 5), (2, 4), (4, 4)]
GUSTS = {}   # no wind this morning (Sourabh, 2026-11-14); was {0: [16, 84], 1: [8, 60, 138]}
# swallow at the throat (S1-40, 5.1 s, as the push stops): rest 1, up 2, top 3, back 4, rest
SWALLOW = {1: (122, [(2, 3), (3, 4), (4, 3)])}

def keyed(keys, f):
    if f < keys[0][0] or f > keys[-1][0]: return 0.0
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if a <= f <= b:
            return va if b == a else lerp(va, vb, (f - a) / (b - a))
    return keys[-1][1]

def held(seq_start, seq, f, rest=1):
    x = seq_start
    for st, n in seq:
        if x <= f < x + n: return st
        x += n
    return rest


def build():
    man = json.load(open(os.path.join(SRC, "patches", "manifest.json")))["patches"]
    A = os.path.join(HERE, "assets"); os.makedirs(A, exist_ok=True)
    # ---- frame rows
    rows, Mc, Mb = [], 0, 0
    for ci, c in enumerate(CUTS):
        for f in range(c["frames"]):
            z, cx, cy = camera(ci, f)
            zc = z * SAFE
            zb = (1 + (z - 1) * BG_K) * SAFE
            ccx, ccy = clampc(cx, zc), clampc(cy, zc)
            bcx, bcy = clampc(0.5 + (ccx - 0.5) * BG_K, zb), clampc(0.5 + (ccy - 0.5) * BG_K, zb)
            Mc, Mb = max(Mc, zc), max(Mb, zb)
            ops = {}
            for cut, name, keys in FACE:
                if cut == ci:
                    o = keyed(keys, f)
                    if o > 0.001: ops[name] = round(o, 4)
            hair = 1
            for g in GUSTS.get(ci, []):
                hair = held(g, GUST, f, hair) if g <= f < g + sum(n for _, n in GUST) else hair
            throat = 1
            if ci in SWALLOW:
                s0, seq = SWALLOW[ci]
                if s0 <= f < s0 + sum(n for _, n in seq): throat = held(s0, seq, f)
            rows.append({"cut": c["id"], "f": f, "t": round(c["film"] + f / FPS, 4), "c": [round(zc, 6), round(ccx, 6), round(ccy, 6)],
                         "b": [round(zb, 6), round(bcx, 6), round(bcy, 6)], "dy": round(breath(ci, f), 3),
                         "ops": ops, "hair": hair, "throat": throat})
    # ---- assets, fitted to the largest zoom each layer is used at
    cw, bw = math.ceil(W * Mc / 8) * 8 + 16, math.ceil(W * Mb / 8) * 8 + 16
    kc = cw / SRC_W
    def fit(src, dst, k, mode):
        im = Image.open(os.path.join(SRC, src)).convert(mode)
        im.resize((max(1, round(im.size[0] * k)), max(1, round(im.size[1] * k))), Image.LANCZOS).save(os.path.join(A, dst))
    fit("CHAR-base-cut.png", "char.png", kc, "RGBA")
    fit("BG-FF.png", "bg.png", bw / SRC_W, "RGB")
    names = ORDER + ["throat%d" % i for i in (1, 2, 3, 4)] + ["hair%d" % i for i in (1, 2, 3, 4)]
    for n in names:
        fit("patches/%s.png" % n, n + ".png", kc, "RGBA")
    # ---- leaf shadows: soft dark leaf shapes on the sunlit wall and jamb (background layer only), two sway groups
    rnd = random.Random(38)
    leaves = []
    for g in range(2):
        for _ in range(13):
            leaves.append({"g": g, "x": rnd.uniform(-2, 36), "y": rnd.uniform(-4, 104), "w": rnd.uniform(3.2, 5.6),
                           "h": rnd.uniform(1.3, 2.3), "a": rnd.uniform(-70, 70)})
    data = {"fps": FPS, "frames": TOTAL, "rows": rows, "Mc": Mc, "Mb": Mb, "order": ORDER}
    json.dump(data, open(os.path.join(HERE, "data.json"), "w"))
    Wc, Hc = W * Mc, W * Mc * SRC_H / SRC_W
    Wb, Hb = W * Mb, W * Mb * SRC_H / SRC_W
    def patch(n, extra=""):
        m = man[n]
        return ('<img class="p" data-p="%s" src="assets/%s.png" decoding="sync" alt="" style="left:%.4f%%;top:%.4f%%;width:%.4f%%;height:%.4f%%;%s" />'
                % (n, n, m["x"] / SRC_W * 100, m["y"] / SRC_H * 100, m["w"] / SRC_W * 100, m["h"] / SRC_H * 100, extra))
    def leafs(g):
        return "".join('<i style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%;transform:rotate(%.0fdeg)"></i>'
                       % (l["x"], l["y"], l["w"], l["h"] * Wb / Hb, l["a"]) for l in leaves if l["g"] == g)
    body = ('<div class="layer" data-bg style="width:%.2fpx;height:%.2fpx"><img class="full" src="assets/bg.png" decoding="sync" alt="" />'
            '<div class="leaves"><div class="lg" data-lg="0">%s</div><div class="lg" data-lg="1">%s</div></div></div>\n' % (Wb, Hb, leafs(0), leafs(1)))
    body += ('<div class="layer" data-char style="width:%.2fpx;height:%.2fpx"><img class="full" src="assets/char.png" decoding="sync" alt="" />%s%s%s</div>\n'
             % (Wc, Hc, "".join(patch("hair%d" % i) for i in (1, 2, 3, 4)), "".join(patch("throat%d" % i) for i in (1, 2, 3, 4)),
                "".join(patch(n) for n in ORDER)))
    body += '<div class="grade"></div>'
    dur = TOTAL / FPS
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    open(os.path.join(HERE, "compositions", "shot.html"), "w").write(
        COMP.replace("__BODY__", body).replace("__DATA__", json.dumps(data)).replace("__DUR__", "%.5f" % dur))
    open(os.path.join(HERE, "index.html"), "w").write(INDEX.replace("__DUR__", "%.5f" % dur))
    json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
               "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
               "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
               "media": {"autoProxy": True}}, open(os.path.join(HERE, "hyperframes.json"), "w"), indent=2)
    json.dump({"name": "video", "private": True, "type": "module"}, open(os.path.join(HERE, "package.json"), "w"), indent=2)
    print("built: %d frames (%.3f s), char layer %d px wide (max zoom %.4f), bg %d px (max %.4f)" % (TOTAL, dur, cw, Mc, bw, Mb))


INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>film-01-do-thaliyan pilot S1-38 + S1-40</title>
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
<div id="sc-shot" data-composition-id="shot" data-composition-src="compositions/shot.html" data-start="0" data-duration="__DUR__" data-track-index="2" data-width="1920" data-height="1080"></div>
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
<!-- GENERATED by build.py (edit the timeline there). Pilot S1-38 + S1-40: locked head, features only. -->
<style>
[id="shot-root"] { position: absolute; inset: 0; background: #000; overflow: hidden; }
.layer { position: absolute; left: 0; top: 0; transform-origin: 0 0; will-change: transform; }
.layer img.full { position: absolute; left: 0; top: 0; width: 100%; height: 100%; display: block; }
.layer img.p { position: absolute; display: block; opacity: 0; }
/* leaf shadows: soft, on the background only (the wall behind her), multiplied into the plate */
.leaves { position: absolute; inset: 0; mix-blend-mode: multiply; opacity: 0.30; filter: blur(15px); pointer-events: none; }
.lg { position: absolute; inset: 0; will-change: transform; }
.lg i { position: absolute; display: block; border-radius: 50%; background: #6b4426; }
.grade { position: absolute; inset: 0; background: rgb(255,236,206); mix-blend-mode: soft-light; opacity: 0.05; pointer-events: none; }
</style>
<div id="shot-root" data-composition-id="shot" data-width="1920" data-height="1080">
__BODY__
</div>
<script>
(function () {
  const SID = "shot", DUR = __DUR__;
  const root = document.getElementById("shot-root");
  const DATA = __DATA__;
  const bg = root.querySelector("[data-bg]"), ch = root.querySelector("[data-char]");
  const lg = [root.querySelector('[data-lg="0"]'), root.querySelector('[data-lg="1"]')];
  const P = {};
  root.querySelectorAll("img.p").forEach((e) => { P[e.getAttribute("data-p")] = e; });
  const TAU = 2 * Math.PI, EPS = 1e-4;
  const place = (el, z, M, cx, cy, Wl, Hl, dy) => {
    el.style.transform = "translate(960px," + (540 - dy).toFixed(3) + "px) scale(" + (z / M).toFixed(6) + ") translate(" +
      (-cx * Wl).toFixed(3) + "px," + (-cy * Hl).toFixed(3) + "px)";
  };
  const Wc = parseFloat(ch.style.width), Hc = parseFloat(ch.style.height), Wb = parseFloat(bg.style.width), Hb = parseFloat(bg.style.height);
  function apply(t) {
    const i = Math.max(0, Math.min(DATA.frames - 1, Math.floor((t + EPS) * DATA.fps)));
    const r = DATA.rows[i];
    place(bg, r.b[0], DATA.Mb, r.b[1], r.b[2], Wb, Hb, 0);
    place(ch, r.c[0], DATA.Mc, r.c[1], r.c[2], Wc, Hc, r.dy);
    for (const n of DATA.order) P[n].style.opacity = r.ops[n] || 0;
    for (let k = 1; k <= 4; k++) {
      P["hair" + k].style.opacity = r.hair === k ? 1 : 0;
      P["throat" + k].style.opacity = r.throat === k ? 1 : 0;
    }
    // leaf shadows sway slowly, by film time (so each cut sits where it will in the film); whole groups slide only
    const ft = r.t;
    lg[0].style.transform = "translate(" + (11 * Math.sin(TAU * ft / 4.7)).toFixed(2) + "px," + (5 * Math.sin(TAU * ft / 3.1 + 1)).toFixed(2) + "px)";
    lg[1].style.transform = "translate(" + (7 * Math.sin(TAU * ft / 3.9 + 2)).toFixed(2) + "px," + (6 * Math.sin(TAU * ft / 5.3)).toFixed(2) + "px)";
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
