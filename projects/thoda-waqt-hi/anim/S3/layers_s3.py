"""Thoda Waqt S3 step 2: code layers (ANIM-BRIEF-S3-STEP2.md, Worker LAYERS). No video model, no wind.

Every layer works in PLATE space (it moves with the camera box) and is a function of SCENE time only (one clock: a
layer that spans a join is continuous). Plates are the approved board frames (941 x 1672). Each layer is soft (blurred
masks, low-res fields upsampled), and kept off faces unless the brief asks for light on him (the phone glow, the
rain light), where it is a uniform or very large, slow change, never a texture.

apply(name, t, arr) -> arr  (arr: float32 H x W x 3, 0..255, the plate; returns the layered plate)
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import map_coordinates

PW, PH = 941, 1672


# ------------------------------------------------------------------ helpers
def _soft_mask(size, polys=(), rects=(), blur=12):
    """L mask from polygons/rects in plate %, blurred (plate px)."""
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    w, h = size
    for p in polys:
        d.polygon([(x * w / 100, y * h / 100) for x, y in p], fill=255)
    for x0, y0, x1, y1 in rects:
        d.rectangle([x0 * w / 100, y0 * h / 100, x1 * w / 100, y1 * h / 100], fill=255)
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(m, np.float32) / 255


def _up(f, size):
    """Low-res float field to plate size (bilinear)."""
    return np.asarray(Image.fromarray(f.astype(np.float32), "F").resize(size, Image.BILINEAR), np.float32)


_fields = {}


def _field(seed, n=64, blur=2.0):
    """A tileable smooth random field n x n, values about -1..1."""
    if (seed, n, blur) not in _fields:
        rng = np.random.default_rng(seed)
        f = rng.standard_normal((n, n)).astype(np.float32)
        F = np.fft.fft2(f)
        ky = np.fft.fftfreq(n)[:, None]
        kx = np.fft.fftfreq(n)[None, :]
        F *= np.exp(-((kx ** 2 + ky ** 2) * (2 * math.pi * blur) ** 2) / 2)
        f = np.real(np.fft.ifft2(F))
        _fields[(seed, n, blur)] = np.clip(f / (2.2 * f.std() + 1e-9), -1, 1).astype(np.float32)   # std about 0.45
    return _fields[(seed, n, blur)]


def drift_field(seed, t, size, scale, vel, n=64, blur=2.0, res=8):
    """A smooth field drifting at vel (plate % per second), feature size `scale` (plate % of width), at plate size."""
    w, h = size
    lw, lh = max(2, w // res), max(2, h // res)
    f = _field(seed, n, blur)
    ys, xs = np.mgrid[0:lh, 0:lw].astype(np.float32)
    # plate % coordinates of each low-res pixel, moved back by the drift
    px = xs / lw * 100 - vel[0] * t
    py = ys / lh * 100 * (h / w) - vel[1] * t * (h / w)
    cx = (px / scale) % n
    cy = (py / scale) % n
    v = map_coordinates(f, [cy, cx], order=1, mode="wrap")
    return _up(v, size)


def lum(arr):
    return arr @ np.array([0.299, 0.587, 0.114], np.float32)


# ------------------------------------------------------------------ plate analysis (cached)
_cache = {}


def _sun_mask(name, arr, exclude):
    """Warm sunlit patches (bright, R well over B), minus people; soft."""
    key = ("sun", name)
    if key not in _cache:
        L = lum(arr)
        warm = (arr[..., 0] - arr[..., 2])
        m = np.clip((L - 125) / 50, 0, 1) * np.clip((warm - 25) / 40, 0, 1)
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)), np.float32) / 255
        if exclude:
            m *= 1 - _soft_mask((arr.shape[1], arr.shape[0]), polys=exclude, blur=10)
        _cache[key] = m
    return _cache[key]


def _cool_mask(name, arr, region, blur=10, lo=110):
    """The cool screen/window light on him: bright, B over R, inside a region; soft."""
    key = ("cool", name)
    if key not in _cache:
        L = lum(arr)
        cool = arr[..., 2] - arr[..., 0]
        m = np.clip((L - lo) / 60, 0, 1) * np.clip((cool + 10) / 40, 0, 1)
        m *= _soft_mask((arr.shape[1], arr.shape[0]), polys=[region], blur=20)
        m = np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255
        _cache[key] = m
    return _cache[key]


# ------------------------------------------------------------------ steam (one clock; particles by index)
def steam(arr, t, src, seed, n=10, rise=7.0, life=2.6, spread=2.2, r0=1.2, r1=4.5, alpha=0.16, tint=(255, 250, 244),
          sway=1.2, res=2):
    """Soft wisps rising from src (plate %): each puff is born on its own fixed cycle, rises `rise` % of the plate
    height over its life, sways, grows from r0 to r1 (% of width) and fades in then out. Screen-blended."""
    h, w = arr.shape[:2]
    lw, lh = w // res, h // res
    acc = np.zeros((lh, lw), np.float32)
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, life, n)
    xo = rng.uniform(-spread, spread, n)
    sw = rng.uniform(0.6, 1.4, n)
    ys, xs = np.mgrid[0:lh, 0:lw].astype(np.float32)
    xs = xs / lw * 100
    ys = ys / lh * 100 * (h / w)       # y in units of % of width (round blobs)
    for i in range(n):
        u = ((t + ph[i]) % life) / life                # 0..1 age
        cx = src[0] + xo[i] + sway * sw[i] * math.sin(2 * math.pi * (0.35 * t + i * 0.37)) * u
        cy = (src[1] - rise * u) * (h / w)
        r = r0 + (r1 - r0) * u
        a = math.sin(math.pi * u) ** 1.5
        acc += a * np.exp(-((xs - cx) ** 2 + (ys - cy) ** 2) / (2 * r * r))
    acc = np.clip(acc, 0, 1.6) / 1.6
    a = _up(acc, (w, h))[..., None] * alpha
    tint = np.array(tint, np.float32)
    return arr + (tint - arr) * a      # lighten toward the steam colour


# ------------------------------------------------------------------ rain on the window glass (S3-09)
def window_rain(arr, t, rect, t0, ramp=2.5, seed=7, ndrops=70, nruns=10):
    """Drops on the glass and a few running down (rect in plate %). Density grows from t0 over `ramp` s."""
    h, w = arr.shape[:2]
    x0, y0, x1, y1 = rect
    rng = np.random.default_rng(seed)
    grow = np.clip((t - t0) / ramp, 0, 1)
    out = np.zeros((h, w), np.float32)
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    # still drops (they appear one by one as the rain starts)
    dx = rng.uniform(x0, x1, ndrops)
    dy = rng.uniform(y0, y1, ndrops)
    dt = rng.uniform(0, 1, ndrops)
    dr = rng.uniform(0.9, 2.0, ndrops)
    for i in range(ndrops):
        if dt[i] < grow:
            X, Y = dx[i] * w / 100, dy[i] * h / 100
            d.ellipse([X - dr[i], Y - dr[i] * 1.2, X + dr[i], Y + dr[i] * 1.2], fill=int(160 + 60 * (dr[i] - 0.9)))
    # runs: a drop slides down (slow, then a quicker slip), leaving a faint trail
    for k in range(nruns):
        period = rng.uniform(3.0, 5.5)
        ph = rng.uniform(0, period)
        x = rng.uniform(x0 + 1, x1 - 1)
        if (k + 0.5) / nruns > grow:
            continue
        u = ((t + ph) % period) / period
        yy = y0 + (y1 - y0) * (u ** 1.6)
        X, Y = x * w / 100, yy * h / 100
        top = max(y0, yy - (y1 - y0) * 0.35) * h / 100
        d.line([(X, top), (X, Y)], fill=55, width=1)
        d.ellipse([X - 1.8, Y - 2.4, X + 1.8, Y + 2.4], fill=230)
    out = np.asarray(img.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    out *= _soft_mask((w, h), rects=[rect], blur=4)
    col = np.array([200, 222, 255], np.float32)
    a = out[..., None] * 0.55
    return arr + (col - arr) * a


# ------------------------------------------------------------------ the layer table per plate
STALL07 = [[(12, 24), (82, 24), (82, 57), (12, 57)], [(0, 95), (100, 95), (100, 100), (0, 100)]]   # v5 S3-07: stall, ground
DYN_EXCL06 = None   # v5: plate-size alpha of his walking figure in S3-06 (set per frame by the builder), kept out of light layers
STALL_EXCL = {
    "S3-06": [[(18, 45), (40, 45), (40, 74), (18, 74)], [(48, 49), (68, 49), (68, 72), (48, 72)]],
    # v5: the NEW S3-07a/b/c (2026-11-17 redraw: him left, A beside him with the glass, B behind on the stool)
    "S3-07a": [[(0, 48), (13, 45), (14, 35), (25, 33), (39, 36), (42, 46), (41, 52), (48, 55), (49, 100), (0, 100)],
               [(35, 57), (48, 56), (53, 52), (59, 50), (59, 41), (66, 37), (79, 38), (84, 46), (83, 52), (98, 57),
                (100, 100), (47, 100), (47, 71), (36, 70)],
               [(81, 31), (97, 30), (100, 35), (100, 59), (83, 59), (81, 45)]],
    "S3-12": [[(20, 54), (68, 54), (68, 77), (20, 77)]],
}


def apply(name, t, arr):
    arr = _apply_v4(name, t, arr)
    return apply_v5(name, t, arr) if V5 else arr


_GT = None


def _glass07(base):
    """v5c: steam source (plate %) on the handover drawings: 07b's source moved by the tracked glass
    (handover-video/work/glass-s1234.json, plate px)."""
    global _GT
    if _GT is None:
        import json as _j
        g = _j.loads((_Path(__file__).resolve().parent / "handover-video/work/glass-s1234.json").read_text())
        _GT = dict(zip([n.replace(".png", "") for n in g["names"]], [(q["x"], q["y"]) for q in g["glass"]]))
    x0, y0 = _GT["S3-07b"]
    x, y = _GT[base]
    return 43.2 + (x - x0) / PW * 100, 58.4 + (y - y0) / PH * 100


def _apply_v4(name, t, arr):
    base = name.split("#")[0]
    hv = base.startswith("S3-07v")
    if hv:   # v5c: the handover drawings (07c outside the moving arms): 07c's layers, the glass steam on the glass
        base = "S3-07c"
    h, w = arr.shape[:2]
    size = (w, h)
    # ---------------- afternoon: sun through leaves (S3-01, 01b, 02a/b), steam from the thali
    if base == "S3-02ab":   # v5c: the hands-leaving in-between (S3-02a's pixels outside her hands): 02a's layers
        base = "S3-02a"
    if base in ("S3-01", "S3-01b", "S3-02a", "S3-02b"):
        excl = {"S3-01": [[(51, 15), (74, 15), (74, 80), (51, 80)]],
                "S3-01b": [[(24, 5), (100, 5), (100, 100), (24, 100)]],
                "S3-02a": [[(44, 14), (57, 14), (57, 56), (44, 56)], [(45, 28), (100, 28), (100, 100), (62, 100)]],
                "S3-02b": [[(44, 14), (57, 14), (57, 56), (44, 56)]]}[base]
        m = _sun_mask(base, arr, excl)
        f = drift_field(11, t, size, scale=2.2, vel=(1.4, 0.5), blur=1.6)     # two leaf layers crossing: a shimmer
        g = drift_field(12, t, size, scale=3.6, vel=(-0.9, 0.2), blur=1.6)
        k = 1 + 0.10 * (0.6 * f + 0.4 * g) * m
        arr = arr * k[..., None]
        if base in ("S3-02a", "S3-02b"):
            # v5 M2: the steam starts on the plate's landing (clink 5.78), fading in to 6.3
            sa = 0.20 * (_ss((t - 5.78) / 0.52) if V5 else 1.0)
            if sa > 0:
                arr = steam(arr, t, (41.0, 61.0), seed=21, n=9, rise=11, life=3.0, spread=3.0, r0=1.0, r1=3.8, alpha=sa)
        return arr
    # ---------------- night: the phone's cool glow on him, a very slight flicker (uniform in the glow)
    if base in ("S3-03", "S3-03c"):
        region = {"S3-03": [(30, 22), (62, 22), (62, 52), (30, 52)],
                  "S3-03c": [(25, 45), (80, 45), (80, 100), (25, 100)]}[base]
        m = _cool_mask(base, arr, region)
        fl = 0.022 * math.sin(2 * math.pi * 1.7 * t) + 0.012 * math.sin(2 * math.pi * 4.3 * t + 1.1) \
            + 0.008 * math.sin(2 * math.pi * 0.6 * t + 2.0)
        if V5 and base == "S3-03c":   # M6: his tap stops the message at 12.4: the glow dips a touch, then steady
            d = t - 12.4
            fl *= 1 - 0.75 * _ss(d / 0.2)
            fl += -0.025 * _ss(d / 0.06) - 0.045 * (math.exp(-d / 0.18) if d > 0 else 0) * _ss(d / 0.06)
        return arr * (1 + fl * m)[..., None]
    # ---------------- tea stall: kettle and glass steam, leaf shadows drifting on the ground, the bulb (S3-12)
    if base in ("S3-06", "S3-07a", "S3-07b", "S3-07c", "S3-08a", "S3-08b", "S3-12"):
        key = "S3-07a" if base.startswith("S3-07") else base
        if key in ("S3-06", "S3-07a", "S3-12"):
            ground = {"S3-06": [(0, 66), (100, 66), (100, 84), (0, 84)],
                      "S3-07a": [(0, 0), (12, 0), (12, 60), (0, 60)],   # v5: the trunk (+ STALL07 below)
                      "S3-12": [(0, 72), (100, 72), (100, 82), (0, 82)]}[key]
            polys = [ground] + (STALL07 if key == "S3-07a" else [])
            gm = _soft_mask(size, polys=polys, blur=18) * (1 - _soft_mask(size, polys=STALL_EXCL[key], blur=8))
            if key == "S3-06" and DYN_EXCL06 is not None:      # v5: the walking figure (it moves), not the plate pose
                gm = _soft_mask(size, polys=[ground], blur=18) * (1 - _soft_mask(size, polys=STALL_EXCL[key][1:], blur=8))
                gm = gm * (1 - DYN_EXCL06)
            sh = drift_field(31, t, size, scale=3.0, vel=(0.9, 0.1), blur=1.5)
            amp = 0.06 if key != "S3-12" else 0.025     # dusk: the leaf light is faint
            arr = arr * (1 + amp * sh * gm)[..., None]
        if base == "S3-06":
            arr = steam(arr, t, (79.5, 46.5), seed=41, n=7, rise=4.5, life=2.4, spread=0.8, r0=0.5, r1=1.6, alpha=0.18)
        if base.startswith("S3-07"):
            # v5: the glass in A's hand (07a/b) and in his two hands (07c v10), and the kettle on the stall behind them
            gx, gy = (43.2, 58.4) if base != "S3-07c" else (26.7, 60.1)   # 07c v10: the glass in both his hands (= the handover track end)
            if hv:
                gx, gy = _glass07(name.split("#")[0])
            arr = steam(arr, t, (gx, gy), seed=42, n=6, rise=5.0, life=2.8, spread=0.5, r0=0.5, r1=1.8, alpha=0.11)
            arr = steam(arr, t, (43.4, 34.2), seed=46, n=7, rise=6.0, life=2.6, spread=0.8, r0=0.5, r1=1.8, alpha=0.12)
        if base in ("S3-08a", "S3-08b"):
            arr = steam(arr, t, (35.5, 38.5), seed=43, n=10, rise=10, life=2.8, spread=1.2, r0=1.0, r1=3.6, alpha=0.20)
            arr = steam(arr, t, (16.5, 76.0), seed=44, n=6, rise=6, life=2.6, spread=0.5, r0=0.5, r1=1.8, alpha=0.10)
        if base == "S3-12":
            arr = steam(arr, t, (86.0, 50.5), seed=45, n=6, rise=4.0, life=2.4, spread=0.6, r0=0.4, r1=1.4, alpha=0.14)
            # the bare bulb breathes very gently: a warm radial glow, +-12% over about 2.6 s
            key2 = ("bulb", base)
            if key2 not in _cache:
                ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
                bx, by = 48.8 * w / 100, 50.6 * h / 100
                _cache[key2] = np.exp(-((xs - bx) ** 2 + (ys - by) ** 2) / (2 * (0.075 * w) ** 2))
            br = 0.5 + 0.5 * math.sin(2 * math.pi * t / 2.6) * 0.8 + 0.2 * math.sin(2 * math.pi * t / 0.9)
            glow = _cache[key2] * (0.10 + 0.05 * br)
            arr = arr + glow[..., None] * np.array([255, 170, 80], np.float32)
        return arr
    # ---------------- crying night: rain on the glass (S3-09), soft moving rain light on him and the wall
    if base in ("S3-09", "S3-10", "S3-11"):
        T0 = 34.1   # 3E starts (the dissolve); the rain on the glass grows from here
        if base == "S3-09":
            lit = _cool_mask(base, arr, [(30, 18), (100, 18), (100, 75), (30, 75)], blur=6, lo=70)  # before the drops
        else:
            lit = _cool_mask(base, arr, [(0, 0), (100, 0), (100, 100), (0, 100)], blur=10, lo=60)
        f = drift_field(51, t, size, scale=3.5, vel=(0.0, 3.0), blur=1.4)    # drop shadows slide down, large and slow
        grow = np.clip((t - T0) / 2.5, 0, 1)
        if base == "S3-09":   # on the wall: a finer second field too (the drops' shadows); never on him here
            g = drift_field(52, t, size, scale=1.6, vel=(0.1, 2.6), blur=1.2)
            arr = arr * (1 + 0.09 * grow * (0.7 * f + 0.3 * g) * lit)[..., None]
            return window_rain(arr, t, (31.5, 21.0, 66.5, 39.5), T0)
        big = drift_field(53, t, size, scale=6.5, vel=(0.0, 3.0), blur=1.4)   # on him: large, soft blobs only
        return arr * (1 + 0.07 * grow * big * lit)[..., None]
    return arr


# ================================================================== v5: MOTION DESIGN (MOTION-PLAN-v5.md, worker motion)
# Off unless the builder sets V5 = True (build_slideshow_v5.py), so v4 stays reproducible. Same rules: plate space,
# scene clock (the v4 clock: timing-shots-v4.json joins + audio/S3/timing.json beats), soft masks, faces untouched.
from pathlib import Path as _Path

V5 = False
SCOOTER = True             # the scooter sprites (sprites/, worker sprites); False = no scooter (if he rejects them)
SCOOTER_STANDIN = False    # test only: a plain grey stand-in shape on the same path
PARALLAX_07 = False        # M9 parallax on A's shoulder: off (S3-07 is being redrawn with a new camera, 2026-11-17)
TARP_07 = True             # M9 tarp flicker: re-aimed to the NEW S3-07 (TARP07), on in v5
_SPR = _Path(__file__).resolve().parent / "sprites"
_FRAMES = _Path(__file__).resolve().parents[2] / "board" / "frames"


def _ss(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def _lighten(arr, a, col):
    """Screen-like lift toward col by alpha field a (H x W)."""
    return arr + (np.asarray(col, np.float32) - arr) * a[..., None]


def _mask_c(key, size, polys=(), rects=(), blur=12, excl=(), eblur=10):
    k = ("m5", key)
    if k not in _cache:
        m = _soft_mask(size, polys=polys, rects=rects, blur=blur)
        if excl:
            m = m * (1 - _soft_mask(size, polys=excl, blur=eblur))
        _cache[k] = m
    return _cache[k]


def _splat(acc, x, y, r, a):
    """Add a soft disc (gaussian, sigma r px) of peak a at plate px (x, y) into acc (in place)."""
    h, w = acc.shape
    R = int(3 * r + 2)
    x0, x1, y0, y1 = max(0, int(x) - R), min(w, int(x) + R + 1), max(0, int(y) - R), min(h, int(y) + R + 1)
    if x0 >= x1 or y0 >= y1:
        return
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    acc[y0:y1, x0:x1] += a * np.exp(-((xs - x) ** 2 + (ys - y) ** 2) / (2 * r * r))


# ---- M1 dust motes in the afternoon sunbeam (few, soft, out of focus, only inside the light, never on his face)
HIM01 = [(50, 14), (75, 14), (75, 83), (50, 83)]
HIM02 = [(42.5, 12), (58.5, 12), (58.5, 58), (42.5, 58)]
HER02 = [(64, 28), (100, 20), (100, 100), (58, 100), (60, 60)]
MOTES = {   # zone polygon (the light), exclusions, count, seed; 02a and 02b share one set (continuous over the swap)
    "S3-01": ([(64, 22), (100, 28), (100, 93), (66, 93), (74, 48)], [HIM01], 20, 101),
    "S3-01b": ([(0, 8), (25, 8), (25, 46), (0, 46)], [[(23, 0), (100, 0), (100, 100), (23, 100)],
                                                     [(0, 47), (23, 47), (23, 100), (0, 100)]], 9, 102),
    "S3-02": ([(26, 12), (60, 12), (72, 57), (18, 57)], [HIM02, HER02], 20, 103),
}


def motes(arr, t, key):
    h, w = arr.shape[:2]
    zone, excl, n, seed = MOTES[key]
    m = _mask_c(("motes", key), (w, h), polys=[zone], blur=28, excl=excl, eblur=12)
    xs_ = [p[0] for p in zone]
    ys_ = [p[1] for p in zone]
    bx0, bx1 = max(0, min(xs_) - 6), min(100, max(xs_) + 6)
    by0, by1 = max(0, min(ys_) - 6), min(100, max(ys_) + 6)
    rng = np.random.default_rng(seed)
    px = rng.uniform(0, 1, n)
    py = rng.uniform(0, 1, n)
    vx = rng.uniform(-0.6, 0.6, n)           # % of plate per second
    vy = rng.uniform(-0.25, 0.45, n)
    wa = rng.uniform(0.4, 1.1, n)            # wander amplitude (%)
    wp = rng.uniform(5, 9, n)                # wander period (s)
    ph = rng.uniform(0, 2 * math.pi, n)
    big = rng.uniform(0, 1, n) < 0.25        # a few out-of-focus discs
    tw = rng.uniform(0.25, 0.6, n)           # twinkle rate (Hz): a mote turning in the light
    acc = np.zeros((h, w), np.float32)
    for i in range(n):
        x = bx0 + ((px[i] * (bx1 - bx0) + vx[i] * t + wa[i] * math.sin(2 * math.pi * t / wp[i] + ph[i])) % (bx1 - bx0))
        y = by0 + ((py[i] * (by1 - by0) + vy[i] * t + 0.6 * wa[i] * math.cos(2 * math.pi * t / (1.3 * wp[i]) + ph[i]))
                   % (by1 - by0))
        X, Y = x * w / 100, y * h / 100
        if m[min(h - 1, int(Y)), min(w - 1, int(X))] < 0.02:
            continue
        a = 0.55 + 0.45 * math.sin(2 * math.pi * tw[i] * t + 3 * ph[i])
        if big[i]:
            _splat(acc, X, Y, 4.5, 0.16 * a)
        else:
            _splat(acc, X, Y, 1.6, 0.55 * a)
    return _lighten(arr, np.clip(acc, 0, 0.6) * m, (255, 243, 210))


# ---- M3 her soft shadow on S3-02b slides off the desk top and the wall with her steps (6.55, 7.05, 7.55), gone 7.3
def her_shadow(arr, t):
    h, w = arr.shape[:2]
    u = _ss((t - 6.55) / (7.30 - 6.55))
    if u >= 1:
        return arr
    lw, lh = w // 4, h // 4
    ys, xs = np.mgrid[0:lh, 0:lw].astype(np.float32)
    xs = xs / lw * 100
    ys = ys / lh * 100
    cx = 94 + 22 * u                                       # slides right, out of frame
    f = np.exp(-((xs - cx) / 7.5) ** 2 / 2) * np.clip((ys - 14) / 10, 0, 1) * np.clip((99 - ys) / 8, 0, 1)
    f *= 1 - 0.35 * np.exp(-((ys - 72) / 9) ** 2)          # lighter on the bright desk edge, as a shadow falls
    f = _up(f, (w, h))
    return arr * (1 - 0.17 * (1 - u) * f)[..., None]


# ---- M4 light sweeps inside the four time-passing dissolves (one soft band, warm/cool turning as the dissolve crosses)
WARM, COOL, MORN = (255, 205, 140), (150, 180, 255), (255, 228, 175)
SWEEP_EXCL = {
    "S3-02a": [HIM02, HER02], "S3-02b": [HIM02],
    "S3-03": [[(21, 22), (84, 22), (84, 100), (21, 100)]],
    "S3-05": [[(21, 26), (100, 26), (100, 100), (21, 100)]],
    "S3-06": STALL_EXCL["S3-06"] + [[(80, 40), (94, 40), (94, 52), (80, 52)]],
    "S3-07": STALL_EXCL["S3-07a"],
    "S3-08a": [[(0, 45), (100, 45), (100, 100), (0, 100)], [(52, 27), (71, 27), (71, 52), (52, 52)]],
    "S3-11": [[(0, 22), (82, 22), (82, 78), (0, 78)]],
    "S3-12": STALL_EXCL["S3-12"] + [[(80, 47), (96, 47), (96, 60), (80, 60)]],
}
SWEEPS = [   # (dissolve start, end, colour out, colour in, plates)
    (7.65, 8.35, WARM, COOL, ("S3-02a", "S3-02b", "S3-03")),
    (19.25, 19.95, COOL, WARM, ("S3-05", "S3-06")),
    (28.75, 29.45, WARM, MORN, ("S3-08a", "S3-07a", "S3-07b", "S3-07c")),   # v5: S3-07 back in (people out)
    (41.25, 41.95, COOL, WARM, ("S3-11", "S3-12")),
]


def sweep(arr, t, base):
    for a, b, c0, c1, plates in SWEEPS:
        if base in plates and a <= t <= b:
            h, w = arr.shape[:2]
            u = (t - a) / (b - a)
            # people of BOTH plates of the dissolve stay out of the band (they overlap on screen while it crosses)
            ex = []
            for q in plates:
                ex += SWEEP_EXCL["S3-07" if q.startswith("S3-07") else q]
            m = _mask_c(("sweepx", a, w, h), (w, h), rects=[(0, 0, 100, 100)], blur=0, excl=ex, eblur=70)   # wide: no box edge
            if base == "S3-06" and DYN_EXCL06 is not None:
                m = m * (1 - DYN_EXCL06)
            lw, lh = w // 8, h // 8
            ys, xs = np.mgrid[0:lh, 0:lw].astype(np.float32)
            s = (xs / lw * 100) * 0.94 + (ys / lh * 100 * h / w) * 0.34     # % of width along the band's travel
            p = -25 + 170 * u
            band = _up(np.exp(-((s - p) / 13.0) ** 2 / 2), (w, h))
            col = [c0[i] + (c1[i] - c0[i]) * _ss(u) for i in range(3)]
            env = math.sin(math.pi * u)
            return _lighten(arr, 0.11 * env * band * m, col)
    return arr


# ---- M5 the desk lamp breathes very gently (as the bulb in S3-12); his figure masked out
LAMPS = {"S3-03": (16.3, 34.3, 8.0, [[(21, 22), (84, 22), (84, 100), (21, 100)]]),
         "S3-03c": (6.4, 57.8, 5.0, [[(10, 10), (100, 10), (100, 100), (10, 100)]]),
         "S3-05": (17.0, 34.3, 8.0, [[(21, 26), (100, 26), (100, 100), (21, 100)]])}


def lamp_breath(t):
    return 0.5 * math.sin(2 * math.pi * t / 2.6) * 0.8 + 0.2 * math.sin(2 * math.pi * t / 0.9 + 0.7)


def lamp(arr, t, base):
    h, w = arr.shape[:2]
    k = ("lamp", base)
    if k not in _cache:
        lx, ly, sg, excl = LAMPS[base]
        ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
        g = np.exp(-((xs - lx * w / 100) ** 2 + (ys - ly * h / 100) ** 2) / (2 * (sg * w / 100) ** 2))
        warm = np.clip((arr[..., 0] - arr[..., 2] - 15) / 50, 0, 1) * np.clip((lum(arr) - 50) / 60, 0, 1)
        warm *= _soft_mask((w, h), rects=[(0, 0, 24, 100)], blur=20)     # its light on the desk and the floor tiles
        g = np.maximum(g, 0.6 * np.asarray(Image.fromarray((warm * 255).astype(np.uint8)).filter(
            ImageFilter.GaussianBlur(6)), np.float32) / 255)
        _cache[k] = g * (1 - _soft_mask((w, h), polys=excl, blur=12))
    return arr * (1 + 0.07 * lamp_breath(t) * _cache[k])[..., None]


# ---- M7 S3-05: a far two-wheeler's headlight sweeps across the ceiling and walls (18.0 to 19.2)
def headlight_sweep(arr, t):
    if not 18.0 <= t <= 19.2:
        return arr
    h, w = arr.shape[:2]
    u = (t - 18.0) / 1.2
    m = _mask_c("hl05", (w, h), rects=[(0, 0, 100, 13), (0, 0, 39, 47), (84, 0, 100, 44)], blur=14,
                excl=[[(21, 26), (100, 26), (100, 100), (21, 100)], [(39, 14), (84, 14), (84, 41), (39, 41)]], eblur=10)
    lw, lh = w // 8, h // 8
    ys, xs = np.mgrid[0:lh, 0:lw].astype(np.float32)
    s = xs / lw * 100 - 0.45 * (ys / lh * 100 * h / w)       # a slanted band (the window's shape thrown up)
    p = 115 - 150 * u                                        # right to left
    band = _up(np.exp(-((s - p) / 9.0) ** 2 / 2), (w, h))
    env = _ss(u / 0.25) * _ss((1 - u) / 0.3)
    return _lighten(arr, 0.18 * env * band * m, (215, 228, 255))


# ---- sky masks (birds fly behind the leaves and wires: drawn only where the plate is sky)
def _sky(base, arr, ymax):
    k = ("sky", base)
    if k not in _cache:
        r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
        blue = np.clip((b - g - 4) / 20, 0, 1) * np.clip((b - 110) / 40, 0, 1)
        pink = np.clip((r - 165) / 30, 0, 1) * np.clip((b - 135) / 30, 0, 1) * np.clip((r - g - 15) / 25, 0, 1)
        m = np.maximum(blue, pink)
        m *= _soft_mask((arr.shape[1], arr.shape[0]), rects=[(0, 0, 100, ymax)], blur=6)
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))
                       .filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 255
        _cache[k] = m
    return _cache[k]


def birds(arr, t, base, flock, sky):
    """flock: list of (x at t0 %, y %, t0, speed %/s (negative = leftward), size % of width, flap Hz)."""
    h, w = arr.shape[:2]
    img = Image.new("L", (w * 2, h * 2), 0)
    d = ImageDraw.Draw(img)
    any_ = False
    for x0, y0, t0, v, sz, fz in flock:
        x = x0 + v * (t - t0)
        y = y0 + 0.4 * math.sin(2 * math.pi * 0.35 * (t - t0) + x0)
        if not -3 < x < 103:
            continue
        any_ = True
        X, Y, S = x * w / 50, y * h / 50, sz * w / 50
        fl = math.sin(2 * math.pi * fz * t + x0 * 0.7)              # wing beat: tips up and down
        tip = -0.45 * S * fl
        d.line([(X - S, Y + tip), (X - 0.35 * S, Y - 0.12 * S + 0.3 * tip), (X, Y)], fill=255, width=max(2, int(S / 4)))
        d.line([(X, Y), (X + 0.35 * S, Y - 0.12 * S + 0.3 * tip), (X + S, Y + tip)], fill=255, width=max(2, int(S / 4)))
    if not any_:
        return arr
    a = np.asarray(img.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5)), np.float32) / 255
    a *= sky * 0.8
    return arr * (1 - a[..., None]) + a[..., None] * np.array([42, 38, 48], np.float32)


# ---- falling leaves (S3-06): slow, swaying, turning over
LEAVES06 = [   # (x %, y % at t0, t0, fall %/s, sway %, sway period s, size % of width, seed)
    (12.0, 24.0, 19.2, 5.5, 2.2, 2.4, 2.6, 1),
    (71.0, 27.0, 19.2, 5.0, 2.0, 2.8, 2.3, 2),
    (40.0, 22.0, 20.3, 6.0, 1.8, 2.2, 2.4, 3),
]


def leaves(arr, t, spec):
    h, w = arr.shape[:2]
    out = arr
    for x0, y0, t0, vf, sw, sp, sz, sd in spec:
        if t < t0:
            continue
        dt = t - t0
        x = x0 + sw * math.sin(2 * math.pi * dt / sp + sd)
        y = y0 + vf * dt + 0.6 * math.sin(4 * math.pi * dt / sp + sd)       # dips on each swing
        flip = math.cos(2 * math.pi * dt / (0.55 * sp) + sd)                 # turning over: width and shade
        ang = 25 * math.sin(2 * math.pi * dt / sp + sd + 1.2)
        L, Wd = sz * w / 100, max(0.18, abs(flip)) * sz * w / 100 * 0.45
        S = 4
        pw = int(L * S * 2.4) + 4
        patch = Image.new("RGBA", (pw, pw), (0, 0, 0, 0))
        dd = ImageDraw.Draw(patch)
        col = (226, 200, 52) if flip > 0 else (160, 142, 38)
        c = pw / 2
        # a pointed leaf (two arcs meeting at the tip and the stalk), outlined a shade darker as the plate's leaves
        pts = [(c + L * S / 2 * math.cos(math.pi * k / 12), c + Wd * S / 2 * math.sin(math.pi * k / 12) ** 1.0
                * (1 if k <= 12 else 1)) for k in range(0, 13)]
        pts = [(x_, c + (y_ - c)) for x_, y_ in pts] + [(x_, 2 * c - y_) for x_, y_ in pts[::-1]]
        dd.polygon(pts, fill=col + (240,), outline=(120, 100, 30, 230))
        dd.line([(c - L * S / 2, c), (c - L * S / 2 - L * S * 0.18, c + Wd * S * 0.1)], fill=(110, 92, 40, 220),
                width=S)
        patch = patch.rotate(ang, resample=Image.BICUBIC)
        patch = patch.resize((pw // S, pw // S), Image.LANCZOS)
        p = np.asarray(patch, np.float32)
        X, Y = int(x * w / 100 - p.shape[1] / 2), int(y * h / 100 - p.shape[0] / 2)
        x0_, y0_ = max(0, X), max(0, Y)
        x1_, y1_ = min(w, X + p.shape[1]), min(h, Y + p.shape[0])
        if x0_ >= x1_ or y0_ >= y1_:
            continue
        if out is arr:
            out = arr.copy()
        sub = p[y0_ - Y:y1_ - Y, x0_ - X:x1_ - X]
        a = sub[..., 3:4] / 255
        out[y0_:y1_, x0_:x1_] = out[y0_:y1_, x0_:x1_] * (1 - a) + sub[..., :3] * a
    return out


# ---- the passing scooter (S3-06 at 20.05, S3-12 at 43.0, the same one, dusk headlight on)
# Sprites (worker sprites, 2026-11-17): sprites/sprites.json + scooter-<day|dusk>-body.png, wheel-<day|dusk>-<rear|front>.png
# (the spoke rings, rotated about their centre, pasted at paste_xy between body and over), scooter-<day|dusk>-over.png.
# Canvas 1672 x 941, true side view, moves LEFT TO RIGHT, wheels on the canvas's alpha bottom; no shadow or beam drawn
# (both are code below). Fallback without sprites.json: scooter-<day|dusk>.png (plain). SCOOTER = False switches it off.
SCOOT = {   # plate: (centre time, lane ground y %, height % of plate height, speed % of width per second, dusk)
    "S3-06": (20.05, 95.0, 33.0, 150.0, False),
    "S3-12": (43.0, 95.0, 33.0, 150.0, True),
}
HEADLIGHT = (0.743, 0.338)   # the headlight lens in the trimmed sprite (fractions of its box): the dusk beam starts here
_sprite_cache = {}


def _scooter_sprite(dusk, ang_rad=0.0, spin=0.0):
    """(RGBA trimmed sprite at canvas scale, tyre radius in its px). ang_rad: wheel turn (clockwise positive); spin: the
    turn during the shutter (rad): the spoke rings are averaged over it (rotational motion blur, no wagon-wheel)."""
    tod = "dusk" if dusk else "day"
    if SCOOTER:
        js = _SPR / "sprites.json"
        if "json" not in _sprite_cache and js.exists():
            import json as _json
            _sprite_cache["json"] = _json.loads(js.read_text())
        J = _sprite_cache.get("json")
        if J is not None:
            k = ("layers", tod)
            if k not in _sprite_cache:
                body = Image.open(_SPR / J[tod]["body"]).convert("RGBA")
                over = Image.open(_SPR / J[tod]["over"]).convert("RGBA")
                bb = Image.open(_SPR / J[tod]["plain"]).getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
                wh = [(Image.open(_SPR / w_["file"]).convert("RGBA"), tuple(w_["paste_xy"]))
                      for w_ in J[tod]["wheels"].values()]
                _sprite_cache[k] = (body, over, bb, wh, J["tyre_radius_px"])
            body, over, bb, wh, R = _sprite_cache[k]
            im = body.copy()
            nb = max(1, min(9, int(abs(spin) / 0.05)))
            for wim, (px_, py_) in wh:
                acc = np.zeros((wim.size[1], wim.size[0], 4), np.float32)
                for j in range(nb):
                    a_ = ang_rad + spin * ((j + 0.5) / nb - 0.5)
                    r_ = np.asarray(wim.rotate(-math.degrees(a_), resample=Image.BICUBIC), np.float32)
                    r_[..., :3] *= r_[..., 3:4] / 255
                    acc += r_
                acc /= nb
                acc[..., :3] /= np.maximum(acc[..., 3:4], 1e-3) / 255
                im.alpha_composite(Image.fromarray(np.clip(acc, 0, 255).astype(np.uint8), "RGBA"), (px_, py_))
            im.alpha_composite(over)
            return im.crop(bb), R
        p = _SPR / f"scooter-{tod}.png"
        if p.exists():
            k = ("plain", tod)
            if k not in _sprite_cache:
                im = Image.open(p).convert("RGBA")
                _sprite_cache[k] = im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
            return _sprite_cache[k], 131
    if SCOOTER_STANDIN:      # plain grey stand-in: body, two wheels with a spoke, rider block
        k = ("standin", tod)
        if k not in _sprite_cache:
            S = 4
            W_, H_ = 260 * S, 240 * S
            im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            g = (128, 132, 138, 255) if not dusk else (70, 74, 92, 255)
            d.rounded_rectangle([40 * S, 140 * S, 230 * S, 205 * S], radius=26 * S, fill=g)
            d.rectangle([200 * S, 70 * S, 222 * S, 160 * S], fill=g)
            d.rectangle([120 * S, 40 * S, 168 * S, 140 * S], fill=(96, 98, 104, 255))
            d.ellipse([124 * S, 4 * S, 164 * S, 44 * S], fill=(200, 200, 204, 255))
            for cx in (62, 208):
                d.ellipse([(cx - 30) * S, 180 * S, (cx + 30) * S, 240 * S], fill=(30, 30, 32, 255))
                d.line([(cx * S, 182 * S), (cx * S, 238 * S)], fill=(150, 150, 150, 255), width=3 * S)
            _sprite_cache[k] = im.resize((W_ // S, H_ // S), Image.LANCZOS)
        return _sprite_cache[k], 30
    return None, None


def scooter(arr, t, base):
    if not (SCOOTER or SCOOTER_STANDIN) or base not in SCOOT:
        return arr
    tc, gy, hp, v, dusk = SCOOT[base]
    spr, R = _scooter_sprite(dusk)
    if spr is None:
        return arr
    h, w = arr.shape[:2]
    sh = hp * h / 100
    k_ = sh / spr.size[1]                                  # plate px per sprite px
    sw = spr.size[0] * k_
    vpx = v * w / 100                                      # px per second
    cx = w / 2 + vpx * (t - tc)                             # centre crosses the plate's centre at tc
    if cx + sw / 2 + 60 < 0 or cx - sw / 2 - 60 > w:
        return arr
    # the wheels roll: angle = distance travelled (sprite px) / tyre radius; then the sprite at this size and motion
    # blur over a 180-degree shutter (1/48 s)
    spr, _ = _scooter_sprite(dusk, (vpx * (t - tc) / k_) / R, (vpx / 48 / k_) / R)
    base_spr = spr.resize((max(1, int(round(sw))), max(1, int(round(sh)))), Image.LANCZOS)
    P = np.asarray(base_spr, np.float32)
    rgb, al = P[..., :3] * (P[..., 3:4] / 255), P[..., 3] / 255        # premultiplied
    blur = vpx / 48.0
    pad = int(blur) + 2
    Hs, Ws = al.shape
    accC = np.zeros((Hs, Ws + 2 * pad, 3), np.float32)
    accA = np.zeros((Hs, Ws + 2 * pad), np.float32)
    N = max(3, int(blur) | 1)          # one copy per px: no stepped ghost edges
    for j in range(N):
        o = pad + int(round((j / (N - 1) - 0.5) * blur))
        accC[:, o:o + Ws] += rgb
        accA[:, o:o + Ws] += al
    accC /= N
    accA /= N
    out = arr.copy()
    # its shadow on the road: a soft dark ellipse under the wheels (sun from the left in the day, faint at dusk)
    lw, lh = w // 4, h // 4
    ys, xs = np.mgrid[0:lh, 0:lw].astype(np.float32)
    shx = cx + (0.06 * sw if not dusk else 0)
    f = np.exp(-(((xs * 4 - shx) / (0.48 * sw + blur / 2)) ** 6) - ((ys * 4 - gy * h / 100 + 4) / (0.018 * h)) ** 2)
    f = _up(f, (w, h))
    out *= (1 - (0.42 if not dusk else 0.3) * f)[..., None]
    # dusk: the headlight's beam on the road ahead (to the right) and a small glow at the lens
    if dusk:
        hx, hy = cx - sw / 2 + HEADLIGHT[0] * sw, gy * h / 100 - sh + HEADLIGHT[1] * sh
        road = _mask_c("road12", (w, h), rects=[(0, 84.5, 100, 100)], blur=6)
        bx = xs * 4 - hx
        by = ys * 4 - gy * h / 100
        # a pool of light on the asphalt ahead of the front wheel, widening away from it (a cone seen from the side)
        beam = np.exp(-(((bx - 0.30 * w) / (0.26 * w)) ** 2) - (by / (0.022 * h + 0.035 * np.clip(bx, 0, None))) ** 2)
        beam *= np.clip(bx / (0.06 * w), 0, 1)
        beam = _up(beam, (w, h)) * road
        out = _lighten(out, 0.55 * beam, (255, 238, 196))
        gl = np.exp(-((xs * 4 - hx) ** 2 + (ys * 4 - hy) ** 2) / (2 * (0.03 * w) ** 2))
        out = out + _up(gl, (w, h))[..., None] * np.array([150, 132, 90], np.float32)
    # composite the blurred sprite (premultiplied over)
    X0 = int(round(cx - Ws / 2)) - pad
    Y0 = int(round(gy * h / 100 - Hs))
    x0, y0 = max(0, X0), max(0, Y0)
    x1, y1 = min(w, X0 + Ws + 2 * pad), min(h, Y0 + Hs)
    if x0 < x1 and y0 < y1:
        c = accC[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0]
        a = accA[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0][..., None]
        out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - a) + c
    return out


# ---- M9 S3-07a/b/c: sun flicker through the leaves on the TARP (light only)
TARP07 = [(9, 19.5), (30, 15.5), (60, 12.5), (85, 9.8), (100, 9.2), (100, 18.0), (85, 20.0), (60, 22.0), (35, 23.8),
          (14, 23.0)]   # v5: the tarp of the NEW S3-07 (2026-11-17 redraw), measured on work/v5b/grid-S3-07a.png


def tarp_flicker(arr, t):
    h, w = arr.shape[:2]
    m = _mask_c("tarp07", (w, h), polys=[TARP07], blur=4)
    f = drift_field(61, t, (w, h), scale=2.4, vel=(1.6, 0.4), blur=1.5)
    g = drift_field(62, t, (w, h), scale=4.0, vel=(-1.0, 0.2), blur=1.5)
    return arr * (1 + 0.13 * (0.6 * f + 0.4 * g) * m)[..., None]


# ---- M10 S3-08a/b: gas flame flicker, the chai pour flowing, slow morning light rays in the top background
FLAME08 = (32.6, 45.4, 39.8, 47.2)
POUR08 = (66.2, 41.6, 68.3, 44.4)


def flame_and_pour(arr, t):
    h, w = arr.shape[:2]
    out = arr
    # flame: blue pixels in the burner box brighten and dim, fast and irregular
    k = ("flame08",)
    if k not in _cache:
        x0, y0, x1, y1 = [int(round(v * s / 100)) for v, s in zip(FLAME08, (w, h, w, h))]
        sub = arr[y0:y1, x0:x1]
        m = np.clip((sub[..., 2] - sub[..., 0] - 40) / 50, 0, 1) * np.clip((sub[..., 2] - 110) / 60, 0, 1)
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
        _cache[k] = (x0, y0, x1, y1, m)
    x0, y0, x1, y1, m = _cache[k]
    n = 0.5 * math.sin(2 * math.pi * 7.3 * t) + 0.3 * math.sin(2 * math.pi * 11.1 * t + 1.3) \
        + 0.2 * math.sin(2 * math.pi * 3.7 * t + 0.4)
    # per-column phase: the flame tongues flicker separately
    cols = np.linspace(0, 1, x1 - x0, dtype=np.float32)
    nc = n + 0.5 * np.sin(2 * math.pi * (5.3 * t + 6 * cols))
    a = (0.20 * (0.5 + 0.5 * nc))[None, :] * m
    out = arr.copy()
    out[y0:y1, x0:x1] = _lighten(out[y0:y1, x0:x1], a, (165, 210, 255))
    # pour: inside the orange stream only, a texture moving down (non-periodic, so it never strobes)
    k = ("pour08",)
    if k not in _cache:
        px0, py0, px1, py1 = [int(round(v * s / 100)) for v, s in zip(POUR08, (w, h, w, h))]
        sub = arr[py0:py1, px0:px1]
        m2 = np.clip((sub[..., 0] - sub[..., 2] - 60) / 40, 0, 1) * np.clip((sub[..., 0] - 150) / 40, 0, 1)
        m2 = np.asarray(Image.fromarray((m2 * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))
                        .filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255
        rng = np.random.default_rng(81)
        noise = rng.standard_normal(4096).astype(np.float32)
        noise = np.convolve(noise, np.exp(-np.arange(-8, 9) ** 2 / 8.0), "same")
        noise /= np.abs(noise).max()
        _cache[k] = (px0, py0, px1, py1, m2, noise)
    px0, py0, px1, py1, m2, noise = _cache[k]
    ys = np.arange(py1 - py0, dtype=np.float32)
    idx = ((ys - 170.0 * t) % 4096).astype(np.int64)        # flows down at about 170 plate px per second
    v = 1 + 0.16 * noise[idx][:, None] * m2
    out[py0:py1, px0:px1] *= v[..., None]
    return out


def morning_rays(arr, t):
    h, w = arr.shape[:2]
    m = _mask_c("rays08", (w, h), rects=[(0, 0, 100, 27)], blur=40,
                excl=[[(52, 25), (71, 25), (71, 52), (52, 52)], [(0, 44), (100, 44), (100, 100), (0, 100)]], eblur=16)
    lw, lh = w // 8, h // 8
    ys, xs = np.mgrid[0:lh, 0:lw].astype(np.float32)
    s = xs / lw * 100 + 0.42 * (ys / lh * 100 * h / w)       # rays slant down to the left (sun high right)
    f = np.zeros_like(s)
    for c0, v, wd, a, ph in ((18, 0.7, 4.5, 1.0, 0.0), (47, 0.5, 6.0, 0.8, 1.7), (78, 0.6, 3.5, 0.9, 3.1),
                             (104, 0.55, 5.0, 0.7, 4.4)):
        c = c0 + v * t
        f += a * (0.75 + 0.25 * math.sin(2 * math.pi * t / 4.5 + ph)) * np.exp(-((s - c) / wd) ** 2 / 2)
    f = _up(f, (w, h))
    return _lighten(arr, 0.085 * np.clip(f, 0, 1.2) * m, (255, 232, 180))


# ---- M11 S3-09: thin rain streaks falling OUTSIDE the glass (behind the grille), low opacity, from 34.1
PANES09 = [[(36.2, 21.5), (46.0, 22.5), (46.0, 53.8), (36.2, 53.8)], [(49.9, 23.5), (63.4, 25.0), (63.4, 53.0), (49.9, 53.0)]]


def rain_outside(arr, t, T0=34.1):
    h, w = arr.shape[:2]
    grow = _ss((t - T0) / 1.6)
    if grow <= 0:
        return arr
    k = ("rain09",)
    if k not in _cache:
        L = lum(arr)
        nogrille = np.clip((L - 18) / 12, 0, 1)                     # the dark bars and frames stay in front
        nogrille = np.asarray(Image.fromarray((nogrille * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))
                              .filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
        _cache[k] = nogrille * _soft_mask((w, h), polys=PANES09, blur=2)
    m = _cache[k]
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(91)
    n = 60
    period = rng.uniform(0.32, 0.5, n)          # one fall across the window
    ph = rng.uniform(0, 1, n)
    for i in range(n):
        if (i + 0.5) / n > grow:
            continue
        cyc = (t / period[i] + ph[i])
        j = int(math.floor(cyc))
        u = cyc - j
        r = np.random.default_rng(1000 * i + j)          # a new x for each fall
        x = r.uniform(35.5, 64.0)
        ln = r.uniform(2.0, 3.6)
        y = 19.0 + (56.0 - 19.0 + ln) * u
        X0, Y0 = x * w / 100, (y - ln) * h / 100
        X1, Y1 = (x - 0.12 * ln) * w / 100, y * h / 100
        d.line([(X0, Y0), (X1, Y1)], fill=int(r.uniform(150, 255)), width=2)
    a = np.asarray(img.filter(ImageFilter.GaussianBlur(0.55)), np.float32) / 255
    return _lighten(arr, 0.5 * a * m, (190, 212, 245))


# ---- M12 S3-12: the sky deepens, clouds drift, two house windows light up, birds fly home (scooter: above)
WIN12 = [((80.9, 36.3, 85.9, 39.4), 42.75), ((65.2, 35.5, 67.7, 37.0), 44.30)]   # (rect %, light-on time)
BIRDS12 = [(104, 21.0, 41.6, -13.0, 1.0, 3.2), (109, 23.5, 41.6, -12.0, 0.9, 3.6), (113, 20.0, 41.6, -13.5, 0.85, 3.0),
           (118, 22.5, 41.6, -12.5, 0.95, 3.4)]
BIRDS06 = [(103, 16.5, 19.3, -12.0, 0.9, 3.4), (108, 18.5, 19.3, -11.0, 0.8, 3.0), (112, 15.5, 19.3, -12.5, 0.85, 3.7)]


def dusk_sky(arr, t, sky):
    h, w = arr.shape[:2]
    u = _ss((t - 41.25) / (45.6 - 41.25))
    c = drift_field(71, t, (w, h), scale=7.0, vel=(-0.7, 0.0), blur=2.0)
    cl = np.clip((c - 0.15) / 0.45, 0, 1) * sky
    arr = _lighten(arr, 0.10 * cl, (238, 196, 214))
    k = 1 - 0.11 * u * sky
    return arr * np.stack([k * 0.985 + 0.015, k * 0.99 + 0.01, k], -1) if u > 0 else arr


def windows_on(arr, t):
    h, w = arr.shape[:2]
    out = arr
    for i, (rect, ton) in enumerate(WIN12):
        on = _ss((t - ton) / 0.22)
        if on <= 0:
            continue
        k = ("win12", i)
        if k not in _cache:
            x0, y0, x1, y1 = [int(round(v * s / 100)) for v, s in zip(rect, (w, h, w, h))]
            sub = arr[y0:y1, x0:x1]
            # the glass, not the dark frames and bars, not the plant leaves in front (green)
            pane = np.clip((lum(sub) - 30) / 25, 0, 1) * np.clip((sub[..., 0] - sub[..., 1] + 10) / 25, 0, 1)
            pane = np.asarray(Image.fromarray((pane * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)),
                              np.float32) / 255
            _cache[k] = (x0, y0, x1, y1, pane)
        x0, y0, x1, y1, pane = _cache[k]
        if out is arr:
            out = arr.copy()
        out[y0:y1, x0:x1] = _lighten(out[y0:y1, x0:x1], 0.8 * on * pane, (255, 205, 125))
    return out


# ---- M9 parallax (TRY): A's out-of-focus shoulder scales a little more than the plate during the push
A07 = [(79, 9), (86, 5), (100, 2), (100, 100), (78, 100), (80, 80), (82, 64), (84.5, 56), (86.5, 50), (85, 40),
       (83.5, 30), (81, 20)]


def parallax07(arr, t):
    h, w = arr.shape[:2]
    u = min(1.0, max(0.0, (t - 22.433) / (29.45 - 22.433)))
    s = 1.17 ** (0.25 * u)                                   # A ends 4% larger than the background
    m = _mask_c("A07", (w, h), polys=[A07], blur=5)
    px, py = 84.5 * w / 100, 57.0 * h / 100                  # pivot: where the arm leaves the shirt (stays put)
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    sx, sy = px + (xs - px) / s, py + (ys - py) / s
    fg = np.stack([map_coordinates(arr[..., c], [sy, sx], order=1, mode="nearest") for c in range(3)], -1)
    mm = map_coordinates(m, [sy, sx], order=1, mode="constant")
    return arr * (1 - mm[..., None]) + fg * mm[..., None]


def apply_v5(name, t, arr):
    """v5 additions on top of v4's layers (called by apply when V5 is on)."""
    base = name.split("#")[0]
    if base == "S3-02ab":   # v5c: the in-between gets 02a's motes (one set for 02a/02ab/02b: continuous)
        base = "S3-02a"
    h, w = arr.shape[:2]
    if base in ("S3-01", "S3-01b"):
        arr = motes(arr, t, base)
    elif base in ("S3-02a", "S3-02b"):
        if base == "S3-02b":
            arr = her_shadow(arr, t)
        arr = motes(arr, t, "S3-02")
    elif base in LAMPS:
        arr = lamp(arr, t, base)
        if base == "S3-05":
            arr = headlight_sweep(arr, t)
    elif base == "S3-06":
        sky = _sky(base, arr, 32)
        arr = birds(arr, t, base, BIRDS06, sky)
        arr = leaves(arr, t, LEAVES06)
        arr = scooter(arr, t, base)
    elif base.startswith("S3-07"):
        if PARALLAX_07:
            arr = parallax07(arr, t)
        if TARP_07:
            arr = tarp_flicker(arr, t)
    elif base in ("S3-08a", "S3-08b"):
        arr = morning_rays(arr, t)
        arr = flame_and_pour(arr, t)
    elif base == "S3-09":
        arr = rain_outside(arr, t)
    elif base == "S3-12":
        sky = _sky(base, arr, 33)
        arr = dusk_sky(arr, t, sky)
        arr = windows_on(arr, t)
        arr = birds(arr, t, base, BIRDS12, sky)
        arr = scooter(arr, t, base)
    return sweep(arr, t, base)
