"""Thoda Waqt Scenes 6+7: the full motion design pass (Sourabh 2026-11-17: as rich as Scene 5 v2).

Plate space, one scene clock, code only: no wind on hair or cloth, no part warps (nothing is moved or bent: light,
water and air are drawn over the still), and NOTHING on faces (every layer is undone inside a soft face mask at the end).

Outside (Scene 1's wet blue night, rain just stopped): drips from the eaves, the vines and the tree leaves (a bead
swells, falls under gravity with a short streak, then a splash crown with two flying droplets on hard ground, or rings
on water), rings in the road puddles, the kneel-spot puddle ripple on his step, the lamp and streetlight reflections
shimmering and running, the porch lamp's glow breathing with a halo, the far streetlights, two birds settling into the
tree (S6-01), the warm window breathing (the last wide).
Inside: the stove flame flickering, the kadhai steam curling (two layers: dense close wisps and thin long curls), the
warm bulb and its halo breathing, the stove's flicker on the wall and counter beside it, a slow cloud drift in the
small back window's evening sky.

apply(name, t, arr, protect=True) -> arr   (arr float32 plate 1672 x 941 x 3, 0..255; name = the board plate)
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import layers_s3 as L3

PW, PH = 941, 1672
WORK67 = Path(__file__).resolve().parents[2] / "board" / "work" / "s67"
_c = {}


def _blend(arr, a, col):
    return arr + (np.asarray(col, np.float32) - arr) * a[..., None]


def _ell(key, ells, blur=10):
    k = ("ell", key)
    if k not in _c:
        m = Image.new("L", (PW, PH), 0)
        d = ImageDraw.Draw(m)
        for cx, cy, rx, ry in ells:
            d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
        _c[k] = np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255
    return _c[k]


def _poly(key, polys, blur=8):
    k = ("poly", key)
    if k not in _c:
        m = Image.new("L", (PW, PH), 0)
        d = ImageDraw.Draw(m)
        for p in polys:
            d.polygon(p, fill=255)
        _c[k] = np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255
    return _c[k]


# ---------------------------------------------------------------- faces (plate px ellipses): nothing drawn on them
FACES = {
    "S6-03": [(315, 585, 75, 95)],
    "S6-04a": [(410, 470, 190, 250)], "S6-04b": [(410, 470, 190, 250)], "S6-04c": [(735, 440, 190, 250)],
    "S7-01a": [(400, 630, 62, 74), (700, 655, 58, 70)], "S7-01b": [(445, 650, 62, 74), (700, 670, 58, 70)],
    "S7-02a": [(268, 690, 140, 160), (680, 745, 140, 160)], "S7-02b": [(370, 745, 130, 150), (600, 770, 130, 150)],
    "S7-03a": [(410, 695, 55, 60), (468, 735, 55, 60)],
    "S7-03x": [(500, 690, 30, 34), (540, 695, 30, 34)],
}


# ---------------------------------------------------------------- drips
def drop_times(seed, t_from, t_to, mean):
    rng = np.random.default_rng(seed)
    ts, t = [], t_from + rng.uniform(0, mean)
    while t < t_to:
        ts.append(t)
        t += rng.uniform(0.55, 1.6) * mean
    return ts


# (x px, top px, land px, px per metre, seed, mean interval s, landing: "splash" | ring rx px | "none", extra times)
DRIPS = {
    "S6-01": [(196, 612, 905, 260, 11, 1.4, "splash", ()), (292, 598, 880, 260, 12, 1.7, "splash", ()),
              (470, 196, 470, 260, 13, 1.5, "none", ()), (612, 128, 420, 260, 14, 2.0, "none", ()),
              (88, 300, 640, 260, 15, 1.6, "none", ()), (150, 240, 560, 260, 16, 1.3, "none", ()),
              (335, 248, 575, 260, 17, 1.8, "none", ()), (398, 350, 518, 260, 18, 1.2, "none", ()),
              (40, 470, 735, 260, 19, 1.9, "none", ()), (705, 360, 410, 260, 20, 2.2, "none", ()),
              (250, 585, 912, 260, 21, 2.1, "splash", ()), (130, 300, 950, 260, 22, 2.6, "splash", ())],
    "S6-02": [(170, 6, 300, 420, 21, 1.0, 16, ()), (520, 4, 290, 420, 22, 1.3, 14, ()), (735, 6, 305, 420, 23, 1.6, 12, ()),
              (95, 175, 245, 420, 24, 1.8, "none", ()), (700, 170, 240, 420, 25, 2.0, "none", ()),
              (360, 4, 295, 420, 26, 1.5, 14, ())],
    "S6-03": [(108, 410, 720, 300, 31, 1.4, "splash", ()), (88, 430, 700, 300, 32, 1.9, "splash", ())],
    "S7-03x": [(232, 418, 760, 300, 41, 1.5, "none", ()), (520, 492, 800, 300, 42, 2.0, "none", ()),
               (640, 486, 800, 300, 43, 1.8, "none", (19.79,)), (130, 412, 760, 300, 44, 2.2, "none", ()),
               (330, 424, 735, 300, 45, 1.7, "none", ()), (60, 380, 520, 300, 46, 1.6, "none", ()),
               (700, 495, 840, 300, 47, 2.4, "none", ()), (300, 520, 1110, 300, 48, 2.8, "splash", ())],
}
RINGS = {"S6-01": [(612, 1340, 36, 51, 2.0), (180, 1460, 30, 52, 2.4), (790, 1560, 36, 53, 2.2),
                   (700, 1100, 28, 54, 2.6), (480, 1250, 30, 55, 2.3), (870, 950, 24, 56, 2.8), (380, 1560, 32, 57, 2.5)],
         "S7-03x": [(520, 1280, 30, 61, 2.1), (226, 1187, 26, 62, 2.7), (760, 1450, 36, 63, 2.3), (420, 1500, 34, 64, 2.6),
                    (880, 1180, 26, 65, 2.4), (640, 1620, 38, 66, 2.9)]}
KNEEL = (332, 1146)


def drips(t, key, t_lo, t_hi, puddle_step=None):
    img = Image.new("L", (PW, PH), 0)
    d = ImageDraw.Draw(img)
    rip = Image.new("L", (PW, PH), 0)
    dr = ImageDraw.Draw(rip)
    for x, y0, y1, ppm, seed, mean, land, extra in DRIPS.get(key, []):
        g = 9.8 * ppm
        tf = math.sqrt(2 * (y1 - y0) / g)
        for ts in list(drop_times(seed, t_lo - 3, t_hi + 1, mean)) + [e - tf for e in extra]:
            u = t - ts
            if -0.5 <= u < 0:                                     # the bead swells at the edge
                r = 1.0 + 2.0 * (u + 0.5) / 0.5
                d.ellipse([x - r, y0 - r * 0.6, x + r, y0 + r * 1.6], fill=int(140 + 110 * (u + 0.5) / 0.5))
            elif 0 <= u < tf:                                     # the fall, a streak along the motion
                y = y0 + 0.5 * g * u * u
                ln = max(8.0, min(38.0, g * u / 24 * 0.75))
                d.line([(x, y - ln), (x, y)], fill=240, width=3)
                d.ellipse([x - 2.6, y - 2.6, x + 2.6, y + 2.6], fill=255)
            elif land == "splash" and tf <= u < tf + 0.22:        # a crown, then two droplets thrown up and out
                k = (u - tf) / 0.22
                r = 3 + 7 * k
                d.ellipse([x - r, y1 - 2.2, x + r, y1 + 2.2], outline=int(235 * (1 - k)), width=2)
                for sx in (-1, 1):
                    px = x + sx * (4 + 16 * k)
                    py = y1 - 14 * k + 22 * k * k
                    d.ellipse([px - 1.8, py - 1.8, px + 1.8, py + 1.8], fill=int(240 * (1 - k)))
            if isinstance(land, (int, float)) and not isinstance(land, bool) and tf <= u < tf + 1.1:
                k = (u - tf) / 1.1
                for j, lag in enumerate((0.0, 0.25)):
                    kk = k - lag
                    if kk > 0:
                        r = 3 + land * kk ** 0.6
                        dr.ellipse([x - r, y1 - 0.3 * r, x + r, y1 + 0.3 * r], outline=int((230 - 80 * j) * (1 - kk) ** 1.3),
                                   width=2)
    for x, y, rx, seed, mean in RINGS.get(key, []):
        for ts in drop_times(seed, t_lo - 2, t_hi + 1, mean):
            k = (t - ts) / 1.3
            if 0 <= k < 1:
                for j, lag in enumerate((0.0, 0.22)):
                    kk = k - lag
                    if kk > 0:
                        r = 2 + rx * kk ** 0.6
                        dr.ellipse([x - r, y - 0.26 * r, x + r, y + 0.26 * r],
                                   outline=int((210 - 70 * j) * (1 - kk) ** 1.3), width=2)
    if key == "S6-01" and puddle_step is not None:            # his step at the spot where he knelt
        k = (t - puddle_step) / 1.8
        if 0 <= k < 1:
            for j, lag in enumerate((0.0, 0.16, 0.34)):
                kk = k - lag
                if kk > 0:
                    r = 4 + 78 * kk ** 0.55
                    dr.ellipse([KNEEL[0] - r, KNEEL[1] - 0.27 * r, KNEEL[0] + r, KNEEL[1] + 0.27 * r],
                               outline=int((235 - 65 * j) * (1 - kk) ** 1.2), width=3)
    a = np.asarray(img.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    b = np.asarray(rip.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    return a, b


# ---------------------------------------------------------------- wet reflections
ROAD = {"S6-01": [[(0, 1036), (941, 100), (941, 1672), (0, 1672)]],
        "S6-02": [[(75, 234), (772, 234), (772, 345), (75, 345)]],
        "S6-03": [[(40, 690), (125, 690), (125, 770), (40, 770)]],
        "S7-03x": [[(0, 955), (941, 835), (941, 1672), (0, 1672)]]}


def shimmer(arr, t, key, excl):
    if key not in ROAD:
        return arr
    k = ("wet", key)
    if k not in _c:
        _c[k] = _poly("road" + key, ROAD[key], 10) * np.clip((L3.lum(arr) - 60) / 70, 0, 1)
    m = _c[k] * (1 - excl)
    f = L3.drift_field(91, t, (PW, PH), scale=0.9, vel=(0.0, 2.4), blur=1.2)     # ripples running along the streaks
    g = L3.drift_field(92, t, (PW, PH), scale=2.4, vel=(0.7, -0.6), blur=1.6)
    h = L3.drift_field(93, t, (PW, PH), scale=0.5, vel=(0.3, 3.2), blur=1.0)     # fine glints
    return arr * (1 + (0.20 * f + 0.09 * g + 0.10 * np.clip(h, 0, 1)) * m)[..., None]


# ---------------------------------------------------------------- lights
def _blob(name, arr, region, lum_min, warm=True):
    """centre and radius of the bright (warm) light inside region (x0, y0, x1, y1 plate px)."""
    k = ("blob", name, region)
    if k not in _c:
        x0, y0, x1, y1 = region
        sub = arr[y0:y1, x0:x1]
        m = L3.lum(sub) > lum_min
        if warm:
            m &= sub[..., 0] > sub[..., 2] + 10
        ys, xs = np.nonzero(m)
        if len(xs) < 4:
            _c[k] = None
        else:
            _c[k] = (x0 + xs.mean(), y0 + ys.mean(), max(6.0, math.sqrt(len(xs) / math.pi)))
    return _c[k]


LIGHTS = {   # name: [(region, lum min, warm?, halo radius x, breath amplitude, period s, phase)]
    "S6-01": [((150, 300, 290, 420), 225, True, 3.2, 0.10, 2.9, 0.0), ((760, 260, 820, 320), 200, True, 2.5, 0.08, 2.3, 1.0),
              ((840, 120, 920, 170), 200, False, 2.5, 0.07, 3.3, 0.5)],
    "S6-02": [((560, 0, 680, 80), 225, True, 3.2, 0.10, 2.9, 0.0)],
    "S6-03": [((95, 360, 170, 440), 215, True, 2.6, 0.09, 2.9, 0.0)],
    "S6-04a": [((0, 200, 110, 420), 215, True, 2.4, 0.08, 2.9, 0.0)], "S6-04b": [((0, 200, 110, 420), 215, True, 2.4, 0.08, 2.9, 0.0)],
    "S6-04c": [((0, 200, 110, 420), 215, True, 2.4, 0.08, 2.9, 0.0)],
    "S7-01a": [((380, 40, 600, 160), 238, True, 3.0, 0.05, 3.7, 0.0)], "S7-01b": [((380, 40, 600, 160), 238, True, 3.0, 0.05, 3.7, 0.0)],
    "S7-03a": [((380, 60, 620, 200), 238, True, 3.0, 0.05, 3.7, 0.0)],
    "S7-02a": [((240, 0, 560, 140), 238, True, 2.6, 0.05, 3.7, 0.0)], "S7-02b": [((240, 0, 560, 140), 238, True, 2.6, 0.05, 3.7, 0.0)],
    "S7-03x": [((120, 400, 220, 520), 225, True, 3.2, 0.10, 2.9, 0.0), ((820, 410, 890, 470), 190, False, 2.5, 0.07, 3.1, 0.8)],
}


def lights(arr, t, name):
    out = arr
    for region, lm, warm, hx, amp, per, ph in LIGHTS.get(name, []):
        b = _blob(name, arr, region, lm, warm)
        if b is None:
            continue
        cx, cy, r = b
        k = ("halo", name, region)
        if k not in _c:
            ys, xs = np.mgrid[0:PH, 0:PW].astype(np.float32)
            d2 = (xs - cx) ** 2 + (ys - cy) ** 2
            R = r * hx
            _c[k] = (np.exp(-d2 / (2 * R * R)).astype(np.float32), np.exp(-d2 / (2 * (R * 2.2) ** 2)).astype(np.float32),
                     np.clip(arr[int(cy), int(cx)], 0, 255))
        core, wide, col = _c[k]
        br = amp * (0.65 * math.sin(2 * math.pi * t / per + ph) + 0.35 * math.sin(2 * math.pi * t / (per * 0.31) + ph * 2))
        out = out * (1 + br * core)[..., None]
        out = _blend(out, np.clip(0.10 + 0.6 * br, 0, 0.3) * wide * 0.5, (255, 214, 150) if warm else (190, 215, 255))
    return out


def window_glow(arr, t):
    k = ("win",)
    if k not in _c:
        _c[k] = _poly("winx", [[(393, 493), (602, 493), (602, 769), (393, 769)]], 6) * np.clip((L3.lum(arr) - 100) / 60, 0, 1)
    br = 0.04 * math.sin(2 * math.pi * t / 3.4 + 0.3) + 0.015 * math.sin(2 * math.pi * t / 1.1)
    out = arr * (1 + br * _c[k])[..., None]
    # its warm light spills a little on the wall and the plants below the sill, breathing with it
    sp = _ell("spill", [(500, 800, 170, 60)], 30)
    return _blend(out, sp * (0.05 + 0.6 * br), (255, 200, 130))


# ---------------------------------------------------------------- kitchen: flame, steam, stove light, back-window sky
FLAME = {"S7-01a": (430, 770, 640, 880), "S7-01b": (430, 770, 640, 880), "S7-03a": (640, 760, 800, 860)}
STEAM = {"S7-01a": (55.6, 44.6), "S7-01b": (55.6, 44.6), "S7-03a": (76.2, 44.0), "S7-02a": (93.0, 88.0), "S7-02b": (93.0, 88.0)}
STEAM_SCALE = {"S7-02a": 2.0, "S7-02b": 2.0}
SKY_WIN = {"S7-01a": (187, 480, 423, 697), "S7-01b": (187, 480, 423, 697), "S7-03a": (150, 470, 330, 640),
           "S7-02a": (140, 300, 500, 700), "S7-02b": (140, 300, 500, 700)}


def flame(arr, t, name):
    if name not in FLAME:
        return arr
    x0, y0, x1, y1 = FLAME[name]
    k = ("flame", name)
    if k not in _c:
        sub = arr[y0:y1, x0:x1]
        m = np.clip((sub[..., 2] - sub[..., 0] - 40) / 50, 0, 1) * np.clip((sub[..., 2] - 110) / 60, 0, 1)
        _c[k] = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    m = _c[k]
    n = 0.5 * math.sin(2 * math.pi * 7.3 * t) + 0.3 * math.sin(2 * math.pi * 11.1 * t + 1.3) + 0.2 * math.sin(2 * math.pi * 3.7 * t + 0.4)
    cols = np.linspace(0, 1, x1 - x0, dtype=np.float32)
    nc = n + 0.5 * np.sin(2 * math.pi * (5.3 * t + 6 * cols))
    out = arr.copy()
    out[y0:y1, x0:x1] = _blend(out[y0:y1, x0:x1], (0.30 * (0.5 + 0.5 * nc))[None, :] * m, (175, 220, 255))
    # the flame's light flickers on the stove top, the kadhai's belly and the tiles just above (soft, warm-blue)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    glow = _ell("fl" + name, [(cx, cy - 40, (x1 - x0) * 0.9, 90)], 26)
    return _blend(out, glow * (0.035 + 0.03 * n), (150, 190, 255))


def steam(arr, t, name):
    if name not in STEAM:
        return arr
    s = STEAM_SCALE.get(name, 1.0)
    src = STEAM[name]
    out = L3.steam(arr, t, src, seed=71, n=10, rise=8.5 * s, life=2.9, spread=1.3 * s, r0=0.9 * s, r1=3.2 * s,
                   alpha=0.17, sway=2.6 * s)
    out = L3.steam(out, t + 1.3, (src[0] + 0.6, src[1] - 1.0), seed=77, n=6, rise=13.0 * s, life=3.8, spread=0.8 * s,
                   r0=0.5 * s, r1=1.6 * s, alpha=0.12, sway=4.2 * s)      # thin long curls rising higher
    return out


def back_sky(arr, t, name):
    if name not in SKY_WIN:
        return arr
    k = ("bsky", name)
    if k not in _c:
        x0, y0, x1, y1 = SKY_WIN[name]
        m = np.zeros((PH, PW), np.float32)
        sub = arr[y0:y1, x0:x1]
        mm = np.clip((sub[..., 2] - sub[..., 0] - 10) / 30, 0, 1) * np.clip((L3.lum(sub) - 120) / 40, 0, 1)
        m[y0:y1, x0:x1] = mm
        _c[k] = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))
                           .filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 255
    cl = L3.drift_field(95, t, (PW, PH), scale=1.6, vel=(0.9, 0.0), blur=2.0)
    return _blend(arr, np.clip(cl, 0, 1) * 0.22 * _c[k], (236, 222, 245))


# ---------------------------------------------------------------- birds (S6-01): glide in and settle into the tree
BIRDS = [(104, 3.0, -0.3, -9.0, 1.1, 3.2, 74, 9.0), (110, 6.0, 0.0, -10.5, 1.0, 3.6, 70, 10.5),
         (112, 1.5, 0.6, -8.0, 0.9, 3.0, 78, 7.5)]


def birds(arr, t):
    img = Image.new("L", (PW * 2, PH * 2), 0)
    d = ImageDraw.Draw(img)
    any_ = False
    for x0, y0, t0, v, sz, fz, xland, yland in BIRDS:
        u = t - t0
        if u < 0:
            continue
        x = x0 + v * u
        if x < xland:
            continue
        p = (x0 - x) / (x0 - xland)
        y = y0 + (yland - y0) * p ** 1.6
        fade = 1.0 if p < 0.8 else max(0.0, 1 - (p - 0.8) / 0.2)
        if fade <= 0:
            continue
        any_ = True
        X, Y, S = x * PW / 50, y * PH / 50, sz * PW / 50 * (1 - 0.25 * p)
        fl = math.sin(2 * math.pi * fz * t + x0) * (1 - 0.7 * p)
        tip = -0.45 * S * fl
        wd = max(2, int(S / 4))
        col = int(255 * fade)
        d.line([(X - S, Y + tip), (X - 0.35 * S, Y - 0.12 * S + 0.3 * tip), (X, Y)], fill=col, width=wd)
        d.line([(X, Y), (X + 0.35 * S, Y - 0.12 * S + 0.3 * tip), (X + S, Y + tip)], fill=col, width=wd)
    if not any_:
        return arr
    a = np.asarray(img.resize((PW, PH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5)), np.float32) / 255
    return arr * (1 - 0.85 * a[..., None]) + 0.85 * a[..., None] * np.array([14, 16, 26], np.float32)


# ---------------------------------------------------------------- people masks (shimmer and rings stay off them)
CLEAN = {"S6-01a": WORK67 / "S6-01-plate-s1.png", "S6-01b": WORK67 / "S6-01-plate-s1.png",
         "S7-03x": WORK67 / "X-plate-s1.png"}


def person_mask(name, arr):
    if name not in CLEAN:
        return np.zeros((PH, PW), np.float32)
    k = ("pm", name)
    if k not in _c:
        c = np.asarray(Image.open(CLEAN[name]).convert("RGB"), np.float32)[:PH, :PW]
        c = np.pad(c, ((0, PH - c.shape[0]), (0, PW - c.shape[1]), (0, 0)), mode="edge")
        dd = (np.abs(arr - c).max(-1) > 14).astype(np.uint8) * 255
        _c[k] = np.asarray(Image.fromarray(dd).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6)),
                           np.float32) / 255
    return _c[k]


# ---------------------------------------------------------------- apply
def apply(name, t, arr, t_lo, t_hi, puddle_step=None, people=None, protect=True, excl=None):
    """people: the plate used to find the people (the board plate; the walk move passes its own matte later)."""
    base = arr
    key = "S6-01" if name.startswith("S6-01") else name
    if excl is None:
        excl = person_mask(name, people if people is not None else arr) if name in CLEAN else np.zeros((PH, PW), np.float32)
    out = shimmer(arr, t, key, excl)
    out = lights(out, t, name if name in LIGHTS else key)
    if name == "S7-03x":
        out = window_glow(out, t)
    out = back_sky(out, t, name)
    out = flame(out, t, name)
    out = steam(out, t, name)
    if key in DRIPS or key in RINGS:
        a, b = drips(t, key, t_lo, t_hi, puddle_step)
        out = _blend(out, a * 0.88, (232, 236, 242))
        out = _blend(out, b * (1 - excl) * 0.6, (255, 226, 180) if key != "S6-02" else (255, 232, 200))
    if key == "S6-01":
        out = birds(out, t)
    if protect and name in FACES:
        f = _ell("face" + name, FACES[name], 8)
        out = out * (1 - f[..., None]) + base * f[..., None]
    return out


# ---------------------------------------------------------------- v3 (build67, 2026-11-17): the new kitchen finals
def use_v3(eave=None):
    """S7-01a/b now stand for the kitchen move (P1 > P2 > P3, moves/kitchen/frames, P1's room): flame, steam, bulb,
    back window and faces re-measured on kitchen/frames/P1.png at plate size. P4 (two-shot laugh), P5 (head on his
    shoulder), P6 (wide hold) and S7-03x (= S7-03x-v2, eyes open) are the new plates; old S7-02a/b, S7-03a gone."""
    for d in (FACES, FLAME, STEAM, STEAM_SCALE, SKY_WIN, LIGHTS):
        for k in ("S7-01a", "S7-01b", "S7-02a", "S7-02b", "S7-03a"):
            d.pop(k, None)
    p1_faces = [(330, 688, 82, 92), (372, 700, 70, 84), (738, 706, 66, 82)]     # him (P1 and his reach/bite lean), her
    FACES.update({"S7-01a": p1_faces, "S7-01b": p1_faces,
                  "P4": [(240, 430, 112, 142), (760, 445, 112, 150)],
                  "P5": [(215, 345, 96, 112), (420, 425, 102, 142)],
                  "P6": [(285, 695, 40, 50), (365, 735, 44, 54)],
                  "S7-03x": [(494, 662, 24, 28), (531, 674, 24, 28)]})
    FLAME.update({"S7-01a": (490, 922, 705, 962), "S7-01b": (490, 922, 705, 962),
                  "P4": (625, 1018, 765, 1078), "P5": (870, 895, 941, 955), "P6": (590, 942, 820, 982)})
    STEAM.update({"S7-01a": (56.3, 52.0), "S7-01b": (56.3, 52.0), "P4": (50.5, 58.5), "P5": (95.6, 49.6),
                  "P6": (66.8, 53.8)})
    STEAM_SCALE.update({"P4": 2.0, "P5": 2.0})
    SKY_WIN.update({"S7-01a": (160, 430, 410, 700), "S7-01b": (160, 430, 410, 700), "P4": (0, 0, 230, 480),
                    "P5": (0, 0, 460, 240), "P6": (150, 430, 395, 700)})
    LIGHTS.update({"S7-01a": [((400, 165, 545, 262), 238, True, 3.0, 0.05, 3.7, 0.0)],
                   "S7-01b": [((400, 165, 545, 262), 238, True, 3.0, 0.05, 3.7, 0.0)],
                   "P6": [((400, 170, 550, 262), 238, True, 3.0, 0.05, 3.7, 0.0)]})
    CLEAN.pop("S7-03x", None)      # S7-03x-v2 is a redraw: its people sit inside the window, far from the road layers
    if eave is not None:           # E1 (build67b): the mix's one eave drip (picture left, the lamp side) lands at `eave`
        dr = DRIPS["S7-03x"]
        dr[0] = dr[0][:7] + ((eave,),)
        dr[2] = dr[2][:7] + ((),)
