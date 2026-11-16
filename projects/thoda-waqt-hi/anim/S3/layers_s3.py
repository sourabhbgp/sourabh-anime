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
STALL_EXCL = {
    "S3-06": [[(18, 45), (40, 45), (40, 74), (18, 74)], [(48, 49), (68, 49), (68, 72), (48, 72)]],
    "S3-07a": [[(12, 15), (60, 15), (62, 100), (10, 100)], [(80, 30), (100, 30), (100, 100), (80, 100)]],
    "S3-12": [[(20, 54), (68, 54), (68, 77), (20, 77)]],
}


def apply(name, t, arr):
    base = name.split("#")[0]
    h, w = arr.shape[:2]
    size = (w, h)
    # ---------------- afternoon: sun through leaves (S3-01, 01b, 02a/b), steam from the thali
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
            arr = steam(arr, t, (41.0, 61.0), seed=21, n=9, rise=11, life=3.0, spread=3.0, r0=1.0, r1=3.8, alpha=0.20)
        return arr
    # ---------------- night: the phone's cool glow on him, a very slight flicker (uniform in the glow)
    if base in ("S3-03", "S3-03c"):
        region = {"S3-03": [(30, 22), (62, 22), (62, 52), (30, 52)],
                  "S3-03c": [(25, 45), (80, 45), (80, 100), (25, 100)]}[base]
        m = _cool_mask(base, arr, region)
        fl = 0.022 * math.sin(2 * math.pi * 1.7 * t) + 0.012 * math.sin(2 * math.pi * 4.3 * t + 1.1) \
            + 0.008 * math.sin(2 * math.pi * 0.6 * t + 2.0)
        return arr * (1 + fl * m)[..., None]
    # ---------------- tea stall: kettle and glass steam, leaf shadows drifting on the ground, the bulb (S3-12)
    if base in ("S3-06", "S3-07a", "S3-07b", "S3-07c", "S3-08a", "S3-08b", "S3-12"):
        key = "S3-07a" if base.startswith("S3-07") else base
        if key in ("S3-06", "S3-07a", "S3-12"):
            ground = {"S3-06": [(0, 66), (100, 66), (100, 84), (0, 84)],
                      "S3-07a": [(0, 62), (100, 62), (100, 100), (0, 100)],
                      "S3-12": [(0, 72), (100, 72), (100, 82), (0, 82)]}[key]
            gm = _soft_mask(size, polys=[ground], blur=18) * (1 - _soft_mask(size, polys=STALL_EXCL[key], blur=8))
            sh = drift_field(31, t, size, scale=3.0, vel=(0.9, 0.1), blur=1.5)
            amp = 0.06 if key != "S3-12" else 0.025     # dusk: the leaf light is faint
            arr = arr * (1 + amp * sh * gm)[..., None]
        if base == "S3-06":
            arr = steam(arr, t, (79.5, 46.5), seed=41, n=7, rise=4.5, life=2.4, spread=0.8, r0=0.5, r1=1.6, alpha=0.18)
        if base.startswith("S3-07"):
            gx, gy = (64.5, 61.5) if base == "S3-07a" else (63.5, 61.0)
            arr = steam(arr, t, (gx, gy), seed=42, n=6, rise=5.0, life=2.8, spread=0.5, r0=0.5, r1=1.8, alpha=0.11)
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
