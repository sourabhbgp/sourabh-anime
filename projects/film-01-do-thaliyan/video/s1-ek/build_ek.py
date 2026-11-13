#!/usr/bin/env python3
"""Scene 1 e-konte animatic (picture only): board/konte.json + the CAM and FX tables below -> a HyperFrames project.

Writes frames-hd/ (each upscaled panel fitted to the size its cut needs), index.html, compositions/ek.html and
ek-data.json (read by tools/validate.mjs and tools/check.sh).
Run from anywhere:  video/s1-ek/tools/upscale.sh     (once: Real-ESRGAN cache)
                    python3 video/s1-ek/build_ek.py
                    node video/s1-ek/tools/validate.mjs
                    video/s1-ek/tools/render.sh        (does all of the above, then renders)

Picture: every PANEL is one still in a moving window. All panels of a cut share ONE camera (centre cx, cy in image
fractions, zoom z over cover-fit, turn r in degrees), linear in time across the cut's whole visible span (its slot
plus the dissolve overlaps), so nothing stops under a dissolve and the move continues across the panel dissolves.
Transitions: cut to cut = n frame dissolve centred on the cut time; panel to panel = a shorter dissolve centred on the
panel time; ("fadeup", n) = fade up from black starting at the cut; the cut before a fade up ends HARD on black.

Motion pass: transparent overlay layers (the kit in the composition below) sit on top of each flat panel, placed per
panel in % of the panel. Nothing in a panel is cut out, warped, rotated or skewed.
"""
import json, math, os, re
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))
BOARD = os.path.join(PROJ, "board")
CACHE = os.environ.get("UP_CACHE", os.path.join(HERE, ".up-cache"))
FPS, W, H = 24, 1920, 1080
SAFE = 1.012        # every zoom is taken 1.2% over cover-fit so a window at "1.00" never sits on the image edge
CUT_X, PANEL_X = 6, 5  # default dissolve lengths in frames: cut to cut, panel to panel
TITLE_FADE = 1.5

# ---------------------------------------------------------------- camera per cut
# z: zoom from, to (over cover-fit). a, b: wanted window centre at the start and the end, in image fractions
# (the build pulls each back inside the image, so a push from 1.00 starts centred and drifts toward b).
# r: turn in degrees from, to (the whole picture, never a part). mid: (seconds into the cut, zoom, centre).
def cam(z0, z1, a=(0.5, 0.5), b=(0.5, 0.5), r=(0, 0), mid=None):
    return {"z": (z0, z1), "a": a, "b": b, "r": r, "mid": mid}

CAM = {
    "S1-01": cam(1.00, 1.06, b=(0.72, 0.45)),                 # push toward the door
    "S1-02": cam(1.00, 1.08, b=(0.65, 0.45)),                 # push toward her face
    "S1-03": cam(1.05, 1.05, r=(-1, 1)),                      # locked, only the 2 degree slow turn
    "S1-04": cam(1.00, 1.08, b=(0.60, 0.70)),                 # push toward her hands and his plate
    "S1-05": cam(1.00, 1.10, b=(0.50, 0.55), r=(0, 2)),       # the hook image: push with the 2 degree turn
    "S1-06": cam(1.04, 1.10, a=(0.48, 0.50), b=(0.52, 0.52)), # track right 4% plus push (starts 1.04 so it can track)
    "S1-07": cam(1.00, 1.06, b=(0.55, 0.65)),
    "S1-08": cam(1.00, 1.06, b=(0.65, 0.50)),
    "S1-09": cam(1.00, 1.08, b=(0.50, 0.65)),
    "S1-10": cam(1.00, 1.12, b=(0.70, 0.45)),
    "S1-11": cam(1.00, 1.08, b=(0.35, 0.45)),                 # toward the dark lane
    "S1-12": cam(1.00, 1.05, b=(0.55, 0.60)),
    "S1-13": cam(1.12, 1.18, a=(0.70, 0.45), b=(0.72, 0.45)), # continues the S1-10 push from where it ended
    "S1-14": cam(1.10, 1.00, a=(0.65, 0.50)),                 # pull back
    "S1-15": cam(1.00, 1.02, b=(0.60, 0.75)),                 # "locked": a 2% creep so the frame is never frozen
    "S1-16": cam(1.10, 1.00, a=(0.55, 0.55)),
    "S1-17": cam(1.00, 1.06, b=(0.62, 0.55)),
    "S1-18": cam(1.00, 1.10, b=(0.62, 0.35)),
    "S1-19": cam(1.00, 1.02, b=(0.75, 0.50)),                 # "locked" creep toward the door
    "S1-20": cam(1.00, 1.02, b=(0.72, 0.50)),                 # "locked" creep toward the latch
    "S1-21": cam(1.15, 1.00, a=(0.80, 0.40)),                 # pull back from her pool of light
    "S1-22": cam(1.00, 1.08, b=(0.60, 0.70)),
    "S1-23": cam(1.06, 1.07, a=(0.485, 0.50), b=(0.515, 0.50)),  # tracks right 3% with the wrist
    "S1-24": cam(1.00, 1.10, b=(0.58, 0.72)),                 # toward fingers and rim, hard cut to black
    "S1-26": cam(1.00, 1.08, b=(0.52, 0.78)),
    "S1-27": cam(1.00, 1.03, b=(0.55, 0.40)),                 # locked, tiny push
    "S1-28": cam(1.00, 1.02, b=(0.75, 0.55)),                 # "locked" creep
    "S1-29": cam(1.00, 1.06, b=(0.62, 0.45)),
    "S1-30": cam(1.00, 1.06, b=(0.62, 0.45)),
    "S1-31": cam(1.00, 1.10, b=(0.42, 0.50)),
    "S1-32": cam(1.00, 1.06, b=(0.60, 0.70)),
    "S1-33": cam(1.06, 1.18, a=(0.62, 0.45), b=(0.65, 0.45)), # continues the S1-30 push
    "S1-34": cam(1.00, 1.02, b=(0.55, 0.50)),                 # "locked" creep, he walks in drawn states
    "S1-35": cam(1.09, 1.10, a=(0.5225, 0.50), b=(0.4775, 0.50)),  # pans left 4.5% with the wheel
    "S1-36": cam(1.00, 1.06, b=(0.80, 0.50)),                 # past his shoulder toward her
    "S1-37": cam(1.00, 1.06, b=(0.30, 0.35)),
    "S1-38": cam(1.00, 1.08, b=(0.55, 0.45)),
    "S1-39": cam(1.00, 1.05, b=(0.45, 0.50)),
    # continues the S1-38 push; the director stops it 1.5 s before the cut: here it slows to a creep instead (THE HOLD)
    "S1-40": cam(1.08, 1.20, a=(0.55, 0.45), b=(0.52, 0.45), mid=(5.0, 1.19, (0.52, 0.45))),
    "S1-41": cam(1.00, 1.05, b=(0.52, 0.78)),
    "S1-42": cam(1.45, 1.00, a=(0.70, 0.30)),                 # one straight pull back, starting on Amma in her door (head in)
}
# transition INTO a cut (default ("x", CUT_X)); 12 frame dissolves where time passes, fade up after the black
TIN = {"S1-01": ("first", 0), "S1-14": ("x", 12), "S1-15": ("x", 12), "S1-21": ("x", 12), "S1-26": ("fadeup", 12)}
# dissolve INTO panel k of a cut (default PANEL_X): S1-15 is the director's 1 s dissolve (the food goes cold);
# S1-18 P3c is a cut in; S1-42 changes drawing three times under the pull back
PIN = {("S1-15", 1): 24, ("S1-18", 2): 6, ("S1-42", 1): 12, ("S1-42", 2): 12, ("S1-42", 3): 12}

# ---------------------------------------------------------------- the ambient kit, placed per panel
# All positions are % of the panel (x right, y down). Each item is a transparent layer over the flat panel.
def glow(x, y, r=20, op=0.10):                 # bulb glow breathing: soft warm radial over the bulb, r in % of width
    return {"k": "glow", "x": x, "y": y, "r": r, "op": op}
def pool(x, y, r=42, op=0.06):                 # the same breathing for the pool of light when the bulb is out of frame
    return {"k": "glow", "x": x, "y": y, "r": r, "op": op}
def moth(x, y, ax=4.5, ay=7, s=1.0):           # one small moth sprite on a slow loop round (x, y)
    return {"k": "moth", "x": x, "y": y, "ax": ax, "ay": ay, "s": s}
def mshadow(x0, y0, x1, y1, s=1.0, at=0.2):    # a small soft moth shadow crossing wall or floor once in the cut
    return {"k": "mshadow", "x0": x0, "y0": y0, "x1": x1, "y1": y1, "s": s, "at": at}
def steam(x, y, s=1.0, h=30, level="full", lean=-0.10):  # curling wisps rising from (x, y); h in % of height
    return {"k": "steam", "x": x, "y": y, "s": s, "h": h, "level": level, "lean": lean}
def mist(x0, x1, y, h, op=0.22, d=-1, day=False):       # one soft band between x0 and x1, centred on y, drifting
    return {"k": "mist", "x0": x0, "x1": x1, "y": y, "h": h, "op": op, "d": d, "day": day}
def dust(x0, y0, x1, y1, n=7, day=False):      # a few slow specks inside the light only
    return {"k": "dust", "x0": x0, "y0": y0, "x1": x1, "y1": y1, "n": n, "day": day}
def bird(x0, y0, x1, y1, s=1.0, at=0.0):       # one small bird crossing free sky over the cut
    return {"k": "bird", "x0": x0, "y0": y0, "x1": x1, "y1": y1, "s": s, "at": at}

# "all" = every panel of the cut; a number = that panel only (0 = first panel)
FX = {
    "S1-01": {"all": [glow(68.0, 20.4, 16), moth(66, 24, 3.5, 6, 0.7), dust(55, 15, 82, 60, 6)],
              1: [steam(76.5, 39, 0.3, 9)], 2: [steam(76, 40, 0.3, 9), steam(86, 40, 0.3, 9)]},
    "S1-02": {"all": [glow(52.5, 14, 22)],
              0: [steam(47, 85, 1.2, 42), steam(78, 85, 1.2, 42)], 1: [steam(47, 85, 1.2, 42), steam(78, 85, 1.2, 42)],
              2: [steam(45, 85, 1.2, 42), steam(77, 87, 1.2, 42)]},
    "S1-03": {"all": [pool(68, 22), mshadow(18, 86, 44, 80, 1.0, 0.3)],
              0: [steam(70, 31, 0.8, 22), steam(77, 71, 0.8, 22)], 1: [steam(60, 43, 0.8, 22), steam(77, 71, 0.8, 22)],
              2: [steam(60, 42, 0.8, 22), steam(49, 71, 0.8, 22)], 3: [steam(37, 48, 0.8, 22), steam(60, 44, 0.8, 22)]},
    "S1-04": {"all": [dust(42, 30, 82, 68, 7)],
              0: [steam(56, 74, 1.2, 36)], 1: [steam(55, 74, 1.2, 36)], 2: [steam(56, 76, 1.2, 36)]},
    "S1-05": {"all": [pool(62, 24), steam(41, 58, 0.8, 24), steam(60, 58, 0.8, 24), mshadow(14, 44, 40, 62, 1.0, 0.25)]},
    "S1-06": {"all": [glow(67.2, 10.2, 18), steam(35, 79, 0.5, 16), steam(48, 79, 0.5, 16), dust(50, 15, 82, 58, 7),
                      mist(0, 24, 62, 11, 0.16), mshadow(47, 28, 58, 44, 0.8, 0.35)]},
    "S1-07": {"all": [steam(57, 74, 1.3, 40), dust(42, 28, 85, 66, 7)]},
    "S1-08": {"all": [glow(70.6, 49, 26, 0.09), dust(45, 28, 92, 82, 8)],
              0: [moth(70, 52, 9, 13, 1.0)], 1: [moth(66, 50, 8, 12, 1.0)]},
    "S1-09": {0: [steam(48, 20, 0.6, 20, "thin")], 1: [steam(48, 20, 0.6, 20, "thin")], 2: [steam(47, 22, 0.6, 20, "thin")]},
    "S1-11": {"all": [mist(0, 68, 68, 17, 0.24)], 0: [steam(86, 84, 0.7, 22)], 1: [steam(87, 83, 0.7, 22)]},
    "S1-12": {"all": [mist(0, 100, 84, 13, 0.16)]},
    "S1-14": {"all": [glow(65.5, 10.7, 18), steam(36, 81, 0.35, 11, "thin"), steam(49, 81, 0.35, 11, "thin"),
                      mist(0, 22, 62, 13, 0.24), dust(55, 14, 82, 55, 6), mshadow(52, 40, 62, 56, 0.7, 0.2)]},
    "S1-15": {0: [steam(64, 76, 1.0, 30, "thin")]},   # P2 is cold: no steam, so it thins away across the 1 s dissolve
    "S1-16": {"all": [mshadow(16, 30, 40, 44, 1.0, 0.25)], 0: [pool(72, 18)], 1: [pool(50, 12)]},
    "S1-17": {"all": [glow(73.2, 34.4, 15), moth(72, 37, 3, 5, 0.6), dust(62, 30, 86, 62, 6)]},
    "S1-18": {0: [glow(57.8, 15.1, 20), moth(56, 20, 4, 6, 0.8)], 1: [glow(57.8, 16, 20), moth(56, 21, 4, 6, 0.8)],
              2: [glow(21.5, 23.6, 26), moth(24, 12, 4, 6, 1.0)]},
    "S1-19": {"all": [glow(72, 32.4, 15), moth(71, 35, 3, 5, 0.6), mist(0, 15, 64, 12, 0.16, d=1)]},
    "S1-20": {"all": [mshadow(40, 38, 56, 56, 0.9, 0.25)], 0: [glow(59.8, 10.2, 22)], 1: [glow(59, 9.8, 22)]},
    "S1-21": {"all": [glow(84.2, 27.6, 14, 0.09), mist(0, 62, 64, 22, 0.24)]},
    "S1-22": {"all": [dust(34, 46, 72, 74, 6)], 0: [mist(0, 28, 52, 9, 0.16, d=1)]},
    "S1-23": {"all": [dust(55, 10, 96, 58, 7)]},
    "S1-24": {"all": [pool(88, 14, 48, 0.05), dust(56, 10, 96, 46, 6)]},
    "S1-26": {"all": [dust(6, 30, 60, 70, 6, True)], 0: [mist(0, 30, 52, 16, 0.26, d=1, day=True)],
              1: [mist(0, 30, 52, 16, 0.26, d=1, day=True)], 2: [mist(0, 28, 52, 16, 0.26, d=1, day=True)]},
    "S1-27": {"all": [mist(0, 100, 71, 12, 0.24, day=True), bird(64, 31, 42, 24, 0.9), bird(70, 27, 49, 19, 0.7, 0.08)]},
    "S1-28": {0: [mist(25, 78, 62, 12, 0.24, day=True), steam(87, 13, 0.5, 12, "smoke", 0.25)],
              1: [mist(25, 65, 60, 12, 0.24, day=True), steam(87, 12, 0.5, 11, "smoke", 0.25)]},
    "S1-29": {"all": [dust(6, 15, 50, 70, 6, True)]},
    "S1-31": {"all": [dust(10, 10, 90, 88, 6, True)]},
    "S1-32": {"all": [dust(30, 8, 92, 50, 6, True)]},
    "S1-34": {"all": [bird(8, 13, 34, 18, 0.9)], 0: [mist(0, 100, 58, 16, 0.28, day=True)], 1: [mist(0, 100, 58, 16, 0.14, day=True)]},
    "S1-35": {"all": [dust(40, 78, 92, 95, 5, True)]},
    "S1-36": {"all": [dust(30, 32, 75, 76, 5, True)]},
    "S1-37": {"all": [mist(46, 100, 62, 12, 0.24, day=True)]},
    "S1-39": {"all": [mist(0, 62, 60, 14, 0.28, day=True)], 0: [bird(24, 39, 46, 31, 0.7)], 1: [bird(30, 30, 52, 24, 0.7)]},
    "S1-41": {"all": [dust(6, 30, 60, 70, 6, True), mist(0, 30, 52, 16, 0.16, d=1, day=True)]},
    "S1-42": {0: [mist(0, 30, 62, 12, 0.24, day=True)], 1: [mist(0, 38, 62, 12, 0.24, day=True)],
              2: [mist(0, 48, 66, 12, 0.24, day=True)], 3: [mist(0, 55, 67, 12, 0.24, day=True)]},
}
# morning light rising: a warm soft-light grade, a touch stronger on each morning cut, growing inside the cut too
GRADE_START, GRADE_STEP = 0.03, 0.010
TITLE_CUT, TITLE_FROM = "S1-42", 3.8   # 130.3 s: the theme's second phrase lands on the wide, the title card begins
TITLE_POS = (50.0, 77.0)               # screen %, centred in the lower third
TITLE_COLOR = "#F2ECE0"                # warm ivory over a soft dark veil (premium film card, Sourabh 2026-11-13)
TITLE_SUB = "TWO PLATES"               # small line under a hairline; "" to drop it


def fit_frames(sizes):
    """Fit each cached upscale to cover-fit times the largest zoom it is used at (never under 1920 wide)."""
    out = os.path.join(HERE, "frames-hd")
    os.makedirs(out, exist_ok=True)
    for name, (wpx, hpx) in sizes.items():
        dst = os.path.join(out, name + ".png")
        if os.path.exists(dst) and Image.open(dst).size == (wpx, hpx):
            continue
        src = os.path.join(CACHE, name + ".png")
        if not os.path.exists(src):
            raise SystemExit("missing upscale %s: run video/s1-ek/tools/upscale.sh first" % src)
        Image.open(src).convert("RGB").resize((wpx, hpx), Image.LANCZOS).save(dst)


def build():
    konte = json.load(open(os.path.join(BOARD, "konte.json")))
    assert konte["fps"] == FPS and konte["aspect"] == "16:9"
    DUR = sum(c["secs"] for c in konte["cuts"])
    # ---- timeline: one layer per panel
    cuts, t = [], 0.0
    for c in konte["cuts"]:
        cuts.append({"id": c["id"], "start": t, "end": t + c["secs"], "panels": c["panels"], "ledger": c.get("ledger", {})})
        t += c["secs"]
    shots, notes = [], []
    for ci, c in enumerate(cuts):
        if not c["panels"]:
            continue  # BLACK
        kind, n = TIN.get(c["id"], ("x", CUT_X))
        last_b = None
        for k, p in enumerate(c["panels"]):
            m = re.match(r"([\d.]+) to ([\d.]+) s", p["note"])
            a, b = float(m.group(1)), float(m.group(2))
            assert (k == 0 and a == 0) or abs(a - last_b) < 1e-6, (c["id"], k)
            last_b = b
            ps = c["start"] + a
            if k == 0:
                if kind == "x": in0, in1 = ps - n / 2 / FPS, ps + n / 2 / FPS
                elif kind == "fadeup": in0, in1 = ps, ps + n / FPS
                else: in0 = in1 = ps
                tk, tn = kind, n
            else:
                tn = PIN.get((c["id"], k), PANEL_X)
                in0, in1, tk = ps - tn / 2 / FPS, ps + tn / 2 / FPS, "px"
            name = os.path.basename(p["img"])[:-4]
            iw, ih = Image.open(os.path.join(BOARD, p["img"])).size
            asp = iw / ih
            cw, ch = (H * asp, H) if asp >= W / H else (W, W / asp)  # cover-fit size on screen at zoom 1
            shots.append({"id": "%s/P%d" % (c["id"], k + 1), "cut": c["id"], "k": k, "name": name, "img": "frames-hd/%s.png" % name,
                          "cw": cw, "ch": ch, "start": ps, "in0": in0, "in1": in1, "kind": tk, "n": tn,
                          "cutEnd": c["end"]})
        assert abs(last_b - (c["end"] - c["start"])) < 1e-6, c["id"]
    for i, s in enumerate(shots):
        nxt = shots[i + 1] if i + 1 < len(shots) else None
        s["hide"] = DUR + 1 if nxt is None else (s["cutEnd"] if nxt["kind"] == "fadeup" else nxt["in1"])
    # ---- camera: one per cut, clamped so the window stays inside every panel of the cut
    by_cut = {}
    for s in shots:
        by_cut.setdefault(s["cut"], []).append(s)
    morning = [cid for cid, ss in by_cut.items() if next(c for c in cuts if c["id"] == cid)["ledger"].get("time") == "morning"]
    need = {}
    for cid, ss in by_cut.items():
        spec = CAM[cid]
        cam0, cam1 = max(ss[0]["in0"], 0.0), min(ss[-1]["hide"], DUR)
        cstart = next(c for c in cuts if c["id"] == cid)["start"]
        raw = [(0.0, spec["z"][0], spec["a"], spec["r"][0]), (1.0, spec["z"][1], spec["b"], spec["r"][1])]
        if spec["mid"]:
            ts, z, cxy = spec["mid"]
            u = (cstart + ts - cam0) / (cam1 - cam0)
            raw.insert(1, (u, z, cxy, spec["r"][0] + (spec["r"][1] - spec["r"][0]) * u))
        kf = []
        for u, z, (cx, cy), r in raw:
            z *= SAFE
            rad = math.radians(r)
            ex, ey = W / 2 * abs(math.cos(rad)) + H / 2 * abs(math.sin(rad)), W / 2 * abs(math.sin(rad)) + H / 2 * abs(math.cos(rad))
            hw = max(ex / (s["cw"] * z) for s in ss) + 0.0006  # half window in image fractions, strictest panel
            hh = max(ey / (s["ch"] * z) for s in ss) + 0.0006
            if hw > 0.5 or hh > 0.5:
                raise SystemExit("%s: zoom %.3f too small for a %.1f degree turn" % (cid, z, r))
            ncx, ncy = min(max(cx, hw), 1 - hw), min(max(cy, hh), 1 - hh)
            kf.append({"u": u, "cx": ncx, "cy": ncy, "z": z, "r": r})
        M = max(k["z"] for k in kf)
        gi = morning.index(cid) if cid in morning else None
        for s in ss:
            s.update({"cam0": cam0, "cam1": cam1, "kf": kf, "M": M, "Wl": s["cw"] * M, "Hl": s["ch"] * M})
            s["grade"] = [GRADE_START + GRADE_STEP * gi, GRADE_START + GRADE_STEP * (gi + 1)] if gi is not None else None
            fx = [dict(f) for f in FX.get(cid, {}).get("all", []) + FX.get(cid, {}).get(s["k"], [])]
            for j, f in enumerate(fx):
                f["seed"] = (j * 1.7 + list(by_cut).index(cid) * 0.61) % 6.283  # same for every panel of the cut
                if f["k"] == "steam":
                    f["wpx"], f["hpx"], f["n"] = 150 * f["s"], f["h"] / 100 * s["ch"], STEAM_LEVEL[f["level"]][0]
                if f["k"] == "mist":
                    f["tile"] = 900
                if f["k"] in ("mshadow", "bird"):
                    f["t0"], f["dur"] = cam0 + f["at"] * (cam1 - cam0), (cam1 - cam0) * (0.6 if f["k"] == "mshadow" else 1.0)
            s["fx"] = fx
            w, h = need.get(s["name"], (0, 0))
            need[s["name"]] = (max(w, math.ceil(s["Wl"])), max(h, math.ceil(s["Hl"])))
    fit_frames(need)
    tc = next(c for c in cuts if c["id"] == TITLE_CUT)
    black = [[c["start"], c["end"]] for c in cuts if not c["panels"]]
    data = {"fps": FPS, "w": W, "h": H, "dur": DUR, "titleAt": tc["start"] + TITLE_FROM, "titleFade": TITLE_FADE,
            "black": black, "cutStarts": [c["start"] for c in cuts], "shots": shots}
    json.dump(data, open(os.path.join(HERE, "ek-data.json"), "w"), indent=1)

    core = open(os.path.join(HERE, "ek-core.js")).read().replace('if (typeof module !== "undefined") module.exports = EkCore;', "")
    html = []
    for i, s in enumerate(shots):
        fxh = "".join(fx_html(i, j, f, s) for j, f in enumerate(s["fx"]))
        ov = '<div class="ov" style="width:%.2fpx;height:%.2fpx;transform:scale(%.5f)">%s</div>' % (s["cw"], s["ch"], s["M"], fxh) if fxh else ""
        grade = '<div class="grade"></div>' if s["grade"] else ""
        html.append('<div class="shot" data-shot="%d" style="z-index:%d"><div class="cam" style="width:%.2fpx;height:%.2fpx">'
                    '<img src="%s" decoding="sync" alt="" />%s</div>%s</div>' % (i, i + 1, s["Wl"], s["Hl"], s["img"], ov, grade))
    html.append('<div class="tveil" data-tveil></div><div class="tblack" data-tblack></div>')
    html.append('<div class="title" data-title style="left:%.2f%%;top:%.2f%%"><div class="tmain" data-tmain>DO<span class="tgap"></span>THALIYAN</div>'
                '<div class="trule" data-trule></div><div class="tsub" data-tsub>%s</div></div>' % (TITLE_POS + (TITLE_SUB,)))
    comp = COMP.replace("__SHOTS__", "\n".join(html)).replace("__CORE__", core).replace("__DATA__", json.dumps(data)) \
        .replace("__DUR__", "%.4f" % DUR).replace("__TITLE_COLOR__", TITLE_COLOR)
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    open(os.path.join(HERE, "compositions", "ek.html"), "w").write(comp)
    open(os.path.join(HERE, "index.html"), "w").write(INDEX.replace("__DUR__", "%.4f" % DUR))
    print("built: %d cuts, %d panel layers, %.1f s, %d frames, %d overlay items" % (
        len(by_cut), len(shots), DUR, round(DUR * FPS), sum(len(s["fx"]) for s in shots)))


STEAM_LEVEL = {"full": (3, 0.50), "thin": (1, 0.30), "smoke": (1, 0.32)}


def fx_html(i, j, f, s):
    """Static markup of one overlay item, in cover-fit px of its panel. The composition script moves it from time alone."""
    cw, ch = s["cw"], s["ch"]
    X, Y = lambda v: v / 100 * cw, lambda v: v / 100 * ch
    a = 'data-fx="%d"' % j
    k = f["k"]
    if k == "glow":
        r = f["r"] / 100 * cw
        return '<div class="fx glow" %s style="left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx"></div>' % (a, X(f["x"]) - r, Y(f["y"]) - r, 2 * r, 2 * r)
    if k == "moth":
        return ('<div class="fx moth" %s><svg width="26" height="18" viewBox="-13 -9 26 18"><g class="wings">'
                '<path d="M0 0 L-11 -7 Q-13 1 -6 5 Z"/><path d="M0 0 L11 -7 Q13 1 6 5 Z"/></g>'
                '<ellipse cx="0" cy="0" rx="1.6" ry="5" class="body"/></svg></div>' % a)
    if k == "mshadow":
        return '<div class="fx mshadow" %s style="width:%.0fpx;height:%.0fpx"></div>' % (a, 46 * f["s"], 26 * f["s"])
    if k == "steam":
        n, wpx, hpx = f["n"], f["wpx"], f["hpx"]
        gid = "sg%d_%d" % (i, j)
        paths = "".join('<path fill="none" stroke="url(#%s)" stroke-linecap="round" stroke-width="%.1f"/>' % (gid, 16 * f["s"] * (1 - 0.22 * q)) for q in range(n))
        return ('<svg class="fx steam" %s style="left:%.1fpx;top:%.1fpx;filter:blur(%.1fpx)" width="%.1f" height="%.1f" viewBox="0 0 %.1f %.1f">'
                '<defs><linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="0" y1="%.1f" x2="0" y2="0">'
                '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.18" stop-color="#fff" stop-opacity="0.9"/>'
                '<stop offset="0.6" stop-color="#fff" stop-opacity="0.5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
                '</linearGradient></defs>%s</svg>' % (a, X(f["x"]) - wpx / 2, Y(f["y"]) - hpx, max(2.5, 5 * f["s"]), wpx, hpx, wpx, hpx, gid, hpx, paths))
    if k == "mist":
        x0, x1, hh = X(f["x0"]), X(f["x1"]), Y(f["h"])
        return ('<div class="fx mistw" style="left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx"><div class="mist %s" %s '
                'style="filter:blur(%.0fpx)"></div></div>' % (x0, Y(f["y"]) - hh / 2, x1 - x0, hh, "mist-day" if f["day"] else "mist-night", a, min(22, hh * 0.1)))
    if k == "dust":
        return '<div class="fx dustw" %s>%s</div>' % (a, "".join('<i class="%s"></i>' % ("dd" if f["day"] else "dn") for _ in range(f["n"])))
    if k == "bird":
        return '<svg class="fx bird" %s width="24" height="16" viewBox="-12 -8 24 16"><path fill="none" stroke="#2b2b2b" stroke-width="2.2" stroke-linecap="round"/></svg>' % a
    raise ValueError(k)


INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>film-01-do-thaliyan Scene 1 e-konte animatic</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1920px; height: 1080px; overflow: hidden; background: #000; }
#root { position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #000; }
</style>
</head>
<body>
<!-- GENERATED by build_ek.py. Picture only, silent. -->
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1920" data-height="1080">
<div id="sc-ek" data-composition-id="ek" data-composition-src="compositions/ek.html" data-start="0" data-duration="__DUR__" data-track-index="2" data-width="1920" data-height="1080"></div>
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
  GENERATED by build_ek.py (edit the CAM and FX tables there, not this file).
  Do Thaliyan, Scene 1, e-konte animatic: every board panel as a still in a moving window, one camera per cut,
  soft dissolves, the black, the title, and the ambient kit as transparent overlays.
  Everything is a pure function of time: one linear tween drives a proxy whose setter calls apply(t).
-->
<style>
[id="ek-root"] { position: absolute; inset: 0; background: #000; overflow: hidden; }
.shot { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; overflow: hidden; visibility: hidden; opacity: 0; }
.cam { position: absolute; left: 0; top: 0; transform-origin: 0 0; will-change: transform; }
.cam img { position: absolute; left: 0; top: 0; width: 100%; height: 100%; display: block; }
.ov { position: absolute; left: 0; top: 0; transform-origin: 0 0; pointer-events: none; }
.fx { position: absolute; left: 0; top: 0; pointer-events: none; }
/* bulb glow: near neutral, a faint warmth */
.glow { border-radius: 50%; opacity: 0;
  background: radial-gradient(circle, rgba(255,243,222,1) 0%, rgba(255,243,222,0.55) 22%, rgba(255,243,222,0.18) 48%, rgba(255,243,222,0) 70%); }
.moth { opacity: 0.85; will-change: transform; }
.moth svg { display: block; overflow: visible; margin: -9px 0 0 -13px; }
.moth .wings { fill: #d9d3c6; } .moth .body { fill: #8f897c; }
.mshadow { border-radius: 50%; background: radial-gradient(ellipse, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0.45) 45%, rgba(0,0,0,0) 72%); opacity: 0; filter: blur(5px); }
.steam { overflow: visible; opacity: 0; }
.mistw { overflow: hidden;
  -webkit-mask-image: linear-gradient(to right, transparent 0%, #000 18%, #000 82%, transparent 100%), linear-gradient(to bottom, transparent 0%, #000 30%, #000 70%, transparent 100%);
  -webkit-mask-composite: source-in; mask-image: linear-gradient(to right, transparent 0%, #000 18%, #000 82%, transparent 100%), linear-gradient(to bottom, transparent 0%, #000 30%, #000 70%, transparent 100%);
  mask-composite: intersect; }
.mist { position: absolute; top: 0; height: 100%; background-repeat: repeat-x; background-size: 900px 100%; will-change: transform; }
.mist-night { background-image:
  radial-gradient(ellipse 210px 30% at 14% 50%, rgba(214,217,224,0.95), rgba(214,217,224,0) 100%),
  radial-gradient(ellipse 260px 26% at 44% 42%, rgba(214,217,224,0.85), rgba(214,217,224,0) 100%),
  radial-gradient(ellipse 190px 28% at 70% 58%, rgba(214,217,224,0.9), rgba(214,217,224,0) 100%),
  radial-gradient(ellipse 150px 22% at 92% 46%, rgba(214,217,224,0.8), rgba(214,217,224,0) 100%); }
.mist-day { background-image:
  radial-gradient(ellipse 210px 30% at 14% 50%, rgba(255,252,246,0.95), rgba(255,252,246,0) 100%),
  radial-gradient(ellipse 260px 26% at 44% 42%, rgba(255,252,246,0.85), rgba(255,252,246,0) 100%),
  radial-gradient(ellipse 190px 28% at 70% 58%, rgba(255,252,246,0.9), rgba(255,252,246,0) 100%),
  radial-gradient(ellipse 150px 22% at 92% 46%, rgba(255,252,246,0.8), rgba(255,252,246,0) 100%); }
.dustw i { position: absolute; left: 0; top: 0; width: 4px; height: 4px; border-radius: 50%; opacity: 0; filter: blur(0.8px); will-change: transform, opacity; }
.dustw i.dn { background: rgba(255,244,225,1); } .dustw i.dd { background: rgba(255,255,250,1); }
.bird { overflow: visible; opacity: 0; will-change: transform; }
/* morning light rising: warm soft-light veil over the whole shot (blends only inside its own shot) */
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
<div id="ek-root" data-composition-id="ek" data-width="1920" data-height="1080">
__SHOTS__
</div>
<script>
(function () {
  const SID = "ek", DUR = __DUR__;
  const root = document.getElementById("ek-root");
  __CORE__
  const DATA = __DATA__;
  const core = EkCore(DATA);
  const TAU = 2 * Math.PI;
  const els = DATA.shots.map((sh, i) => {
    const el = root.querySelector('[data-shot="' + i + '"]');
    const fx = sh.fx.map((f, j) => {
      const e = el.querySelector('[data-fx="' + j + '"]');
      return { e: e, kids: e ? Array.from(e.children) : [], paths: e ? Array.from(e.querySelectorAll("path")) : [] };
    });
    return { el: el, cam: el.querySelector(".cam"), grade: el.querySelector(".grade"), fx: fx };
  });
  const tq = (k) => root.querySelector("[data-" + k + "]");
  const tveil = tq("tveil"), tblack = tq("tblack"), tmain = tq("tmain"), trule = tq("trule"), tsub = tq("tsub");
  const smooth = (u) => { u = u < 0 ? 0 : u > 1 ? 1 : u; return u * u * (3 - 2 * u); };
  const hash = (a, b, c) => { const v = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return v - Math.floor(v); };
  const STEAM = { full: 0.50, thin: 0.30, smoke: 0.32 };

  // ---- the ambient kit: each item is a pure function of the film time t (so it runs on across panel dissolves)
  const KIT = {
    // bulb glow breathing: about 2 to 3% of brightness over 6 to 7 s, smooth sine, never a flicker or dropout
    glow(f, x, sh, t) { x.e.style.opacity = (f.op * (1 + 0.28 * Math.sin(TAU * t / 6.4 + f.seed))).toFixed(4); },
    // moth: slow loop round its point, wings fluttering by a whole-sprite squeeze
    moth(f, x, sh, t) {
      const px = (f.x + f.ax * Math.sin(TAU * t / 4.3 + f.seed) + 0.3 * f.ax * Math.sin(TAU * t / 1.9 + 2 * f.seed)) / 100 * sh.cw;
      const py = (f.y + f.ay * Math.cos(TAU * t / 3.4 + f.seed) + 0.25 * f.ay * Math.sin(TAU * t / 2.3 + f.seed)) / 100 * sh.ch;
      const flap = 0.5 + 0.5 * Math.abs(Math.sin(TAU * 5.5 * t + f.seed));
      x.e.style.transform = "translate(" + px.toFixed(2) + "px," + py.toFixed(2) + "px) scale(" + (f.s * flap).toFixed(3) + "," + f.s.toFixed(3) + ")";
    },
    // moth shadow: one small soft shadow sliding across wall or floor, fading in and out
    mshadow(f, x, sh, t) {
      const u = (t - f.t0) / f.dur;
      if (u <= 0 || u >= 1) { x.e.style.opacity = "0"; return; }
      const px = (f.x0 + (f.x1 - f.x0) * u) / 100 * sh.cw, py = (f.y0 + (f.y1 - f.y0) * u) / 100 * sh.ch;
      x.e.style.opacity = (0.13 * Math.pow(Math.sin(Math.PI * u), 2)).toFixed(4);
      x.e.style.transform = "translate(" + px.toFixed(2) + "px," + py.toFixed(2) + "px)";
    },
    // steam: soft curling ribbons (blurred stroked curves), the curl travelling up, leaning a little with the breeze
    steam(f, x, sh, t) {
      const Wd = f.wpx, Hd = f.hpx, N = 16;
      x.e.style.opacity = STEAM[f.level].toFixed(3);
      for (let k = 0; k < x.paths.length; k++) {
        const ph = k * 2.1 + f.seed, T = 3.6 + 0.7 * k, amp = Wd * (0.15 + 0.05 * k);
        const x0 = Wd / 2 + (k - (f.n - 1) / 2) * Wd * 0.17;
        let d = "", qx = 0, qy = 0;
        for (let i = 0; i <= N; i++) {
          const v = i / N;
          const px = x0 + amp * Math.pow(v, 0.8) * Math.sin(TAU * (v * 1.15 - t / T) + ph) + f.lean * Hd * v * v;
          const py = Hd * (1 - v);
          if (i === 0) d = "M" + px.toFixed(1) + " " + py.toFixed(1);
          else d += " Q" + qx.toFixed(1) + " " + qy.toFixed(1) + " " + ((qx + px) / 2).toFixed(1) + " " + ((qy + py) / 2).toFixed(1);
          qx = px; qy = py;
        }
        const p = x.paths[k];
        p.setAttribute("d", d);
        p.setAttribute("opacity", (0.8 + 0.2 * Math.sin(TAU * t / 5.3 + ph)).toFixed(3));
      }
    },
    // ground mist: one wide soft band, 8 px per second
    mist(f, x, sh, t) {
      const sx = (((f.d * 8 * t + f.seed * 140) % f.tile) + f.tile) % f.tile;
      x.e.style.left = (-f.tile) + "px"; x.e.style.width = "calc(100% + " + (2 * f.tile) + "px)";
      x.e.style.opacity = Math.min(0.6, f.op * (f.day ? 1.3 : 1.7)).toFixed(3); // gain: the first pass was too faint to see
      x.e.style.transform = "translateX(" + sx.toFixed(2) + "px)";
    },
    // dust: a few slow specks inside the light, each fading in and out
    dust(f, x, sh, t) {
      const X0 = f.x0 / 100 * sh.cw, X1 = f.x1 / 100 * sh.cw, Y0 = f.y0 / 100 * sh.ch, Y1 = f.y1 / 100 * sh.ch;
      for (let i = 0; i < x.kids.length; i++) {
        const Ti = 5 + (i * 1.37) % 3, tau = t + i * 1.9 + f.seed, cyc = Math.floor(tau / Ti), u = tau / Ti - cyc;
        const px = X0 + hash(i, cyc, f.seed) * (X1 - X0) + (u - 0.5) * Ti * (4 + 3 * hash(i, 7, f.seed));
        const py = Y0 + hash(i + 31, cyc, f.seed) * (Y1 - Y0) - (u - 0.5) * Ti * 3 + 5 * Math.sin(TAU * u * 1.3 + i);
        x.kids[i].style.opacity = ((f.day ? 0.42 : 0.5) * Math.pow(Math.sin(Math.PI * u), 2)).toFixed(4);
        x.kids[i].style.transform = "translate(" + px.toFixed(2) + "px," + py.toFixed(2) + "px)";
      }
    },
    // bird: a small far bird crossing free sky, wings beating
    bird(f, x, sh, t) {
      const u = (t - f.t0) / f.dur;
      const px = (f.x0 + (f.x1 - f.x0) * u) / 100 * sh.cw, py = (f.y0 + (f.y1 - f.y0) * u) / 100 * sh.ch + 3 * Math.sin(TAU * t / 1.7 + f.seed);
      const dy = 4.5 * Math.sin(TAU * 2.6 * t + f.seed);
      x.paths[0].setAttribute("d", "M-9 " + dy.toFixed(2) + " Q-4 " + (-0.6 * dy - 1).toFixed(2) + " 0 0 Q4 " + (-0.6 * dy - 1).toFixed(2) + " 9 " + dy.toFixed(2));
      x.e.style.opacity = "0.7";
      x.e.style.transform = "translate(" + px.toFixed(2) + "px," + py.toFixed(2) + "px) scale(" + f.s + ")";
    },
  };

  function apply(t) {
    for (let i = 0; i < DATA.shots.length; i++) {
      const sh = DATA.shots[i], e = els[i], st = core.shotState(sh, t);
      if (st.op <= 0) { if (e.vis !== 0) { e.el.style.visibility = "hidden"; e.el.style.opacity = "0"; e.vis = 0; } continue; }
      e.vis = 1;
      e.el.style.visibility = "visible";
      e.el.style.opacity = st.op.toFixed(4);
      e.cam.style.transform = "translate(960px,540px) rotate(" + st.r.toFixed(4) + "deg) scale(" + st.s.toFixed(6) + ") translate(" +
        (-st.cx * sh.Wl).toFixed(3) + "px," + (-st.cy * sh.Hl).toFixed(3) + "px)";
      for (let j = 0; j < sh.fx.length; j++) KIT[sh.fx[j].k](sh.fx[j], e.fx[j], sh, t);
      if (e.grade) {
        const u = Math.min(1, Math.max(0, (t - sh.cam0) / (sh.cam1 - sh.cam0)));
        e.grade.style.opacity = (sh.grade[0] + (sh.grade[1] - sh.grade[0]) * u).toFixed(4);
      }
    }
    const u = t + core.EPS - DATA.titleAt, tail = DUR - DATA.titleAt;
    tveil.style.opacity = smooth(u / 2.5).toFixed(4);
    const m = smooth((u - 0.3) / 2.2);
    tmain.style.opacity = m.toFixed(4);
    tmain.style.filter = "blur(" + ((1 - m) * 10).toFixed(2) + "px)";
    const ls = 0.44 - 0.1 * Math.min(1, Math.max(0, (u - 0.3) / (tail - 0.3)));
    tmain.style.letterSpacing = ls.toFixed(4) + "em"; tmain.style.paddingLeft = ls.toFixed(4) + "em";
    trule.style.width = (180 * smooth((u - 1.3) / 1.4)).toFixed(2) + "px";
    tsub.style.opacity = (0.8 * smooth((u - 1.6) / 1.6)).toFixed(4);
    tblack.style.opacity = smooth((t + core.EPS - (DUR - 1.2)) / 1.2).toFixed(4);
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
