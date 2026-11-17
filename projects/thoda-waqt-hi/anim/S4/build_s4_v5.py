"""Thoda Waqt S4 v5 (worker qa45, QA S19 + N6 in anim/JOIN/QA-S1-S5.md): v4 with ONLY the title timing and x changed:
words in from 4.65 (0.12 s apart, 0.9 s each), English + rule from 4.90, all fully in by 5.80 (film 115.82); exit
6.92 to 7.22 (the approved S4>S5 join exit, now in this file too, gone before the dissolve centre 7.25); the whole
title block (text, glow, shade band, rule) 15 px left (English line ended 11 px into the right rail). Same length.
Thoda Waqt S4 v4: v3 with ONLY the title's entrance (and a touch softer exit) changed (ANIM-BRIEF-S4-V4-TITLE-IN.md):
a slow soft 1.25 s fade with a gentle rise from below, the Hindi words one after another, the English 0.4 s later.
Everything else (picture, clock, camera, length, audio) is v3's code unchanged.

v3: v2 with the title redesigned (design B, ANIM-BRIEF-S4-V3-TITLE.md) and 10-frame fast days
(flash-safety margin, s4v3_clock.py). Timing, length, camera and plates exactly as v2.

v2 notes follow (the title section further down is v3's).


Four seasons through his window on a fast day/night time-lapse: MONSOON (rain) > OCTOBER (green, racing clouds) >
WINTER (bare tree, the maroon razai on the bed, low sun) > BLOOM (pink, the first warm morning), about 10 days
accelerating then braking onto the bloom, where the title lands. The clock is s4v2_clock.py (shared with the mix).

Pixel lock: every plate is registered to the NIGHT base (2 px rule, v1 regcheck); monsoon.png and winter.png are
day.png with ONLY the glass (and, for winter, the bed) pasted (mkseasons.py). A frame = one composite of registered
full plates: per region (room / glass / bed) a season mix, per day phase (day / dusk / night) a light mix. Code light
only (grades, clouds, rain, mist, the sun patch, leaves, petals): never a moved part of a drawing.

Plates (941 x 1672), season x phase:
  OCT    day.png | dusk.png | S0-window-night
  MON    monsoon.png (+ cool grey room grade) | dusk.png + the monsoon glass relit to dusk | NIGHT + S3-09's rain glass
  WIN    winter.png (+ warm low-sun grade) | dusk.png + winter glass/razai relit to dusk | NIGHT + winter glass/razai
         relit to night (the code night, plan's first choice)
  BLOOM  S0-window-bloom (the landing morning) | dusk.png + bloom glass relit | night2.png
The time shutter: per frame the phase weights and the sun patch are the mean of 3 sub-frames (1/3-frame steps of the
phase), the clouds and rain get a motion blur as long as their per-frame travel: clouds become streaks, the day/night
a pulse.

Camera (kept from v1): the S3-09 corner camera, ONE push 1.00 > 1.20, centre (50, 50) > (55, 41.7), constant speed,
eased only under the two 0.7 s dissolves. The desk graded 15% darker in every day state.
Title: work/title-l1.png / title-l2.png (make_title.py, Chrome-shaped Devanagari + the English line), screen-fixed.

Run (.venv-parler): python build_s4_v4.py [--fps 30] [--still T ...] [--join] [--sheet]
"""
import json, math, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s4v3_clock as C  # noqa: E402

PROJ = HERE.parents[1]
FR = PROJ / "board" / "frames"
WK = HERE / "work"
QA = WK / "qa-v5"
QA.mkdir(exist_ok=True)


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


W, H = 1080, 1920
RFPS = int(arg("--fps", 24))
OUT = HERE / ("S4-v5.mp4" if RFPS == 24 else f"S4-v5-{RFPS}fps.mp4")
AUDIO = PROJ / "audio/S4/S4-v3-FINAL-music.wav"
T0, T1, DIS = C.T0, C.T1, C.DIS
PW, PH = 941, 1672
GX0, GX1, GY0, GY1 = 250, 620, 335, 905          # the glass box (plate px), all glass work is cropped to it


# ================================================================ helpers
def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def lmask(p):
    return np.asarray(Image.open(p).convert("L"), np.float32) / 255.0


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def poly_mask(pts, blur, shape=(PH, PW)):
    m = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(m, np.float32) / 255.0


def screen(im, light):
    return 255 - (255 - im) * (1 - np.clip(light, 0, 1))


# ================================================================ plates and masks
NIGHT = load(FR / "S0-window-night.png")
DAY = load(WK / "day.png")
DUSK = load(WK / "dusk.png")
MONS = load(WK / "monsoon.png")
WINT = load(WK / "winter.png")
BLOOM = load(FR / "S0-window-bloom.png")
NIGHT2 = load(WK / "night2.png")
S309 = load(FR / "S3-09.png")

GLASS0 = lmask(WK / "glass-mask.png")
BEDM = (lmask(WK / "bed-mask-winter.png") > 0.5)
_mg = (GLASS0 > 0.5) | (MONS != DAY).any(2) | ((WINT != DAY).any(2) & ~BEDM)
# soft edges inward only (outside the masks stays the room plate's own pixels)
MG = np.clip(nd.distance_transform_edt(_mg) / 2.0, 0, 1).astype(np.float32)[..., None]
MB = np.clip(nd.distance_transform_edt(BEDM) / 2.0, 0, 1).astype(np.float32)[..., None]
MB = MB * (1 - MG)
MR = 1 - MG - MB
GL = GLASS0[..., None]

DESK = poly_mask([(0, 860), (250, 860), (260, 1130), (330, 1120), (420, 1235), (470, 1290), (760, 1500), (760, 1672),
                  (0, 1672)], 30)[..., None]
WALL = poly_mask([(662, 300), (941, 300), (941, 848), (668, 850)], 3)[..., None]
# the open sheet / razai top (pillow, chair, bottle, glass, lamp excluded) and the floor right of the chair
SHEET = poly_mask([(440, 1035), (660, 1012), (941, 1012), (941, 1318), (745, 1262), (712, 1196), (470, 1188)], 4)[..., None]
FLOOR = poly_mask([(752, 1452), (941, 1420), (941, 1672), (770, 1672)], 4)[..., None]


def band_stats(img, m, sig=55):
    """Per-row mean and std of img inside mask m (smoothed over rows): a vertical-gradient-aware colour profile."""
    w = m[..., 0]
    s = (img * w[..., None]).sum(1)
    s2 = (img ** 2 * w[..., None]).sum(1)
    n = w.sum(1)[:, None]
    s, s2, n = (nd.gaussian_filter1d(x, sig, axis=0) for x in (s, s2, n))
    mu = s / np.maximum(n, 1e-3)
    sd = np.sqrt(np.maximum(s2 / np.maximum(n, 1e-3) - mu ** 2, 1.0))
    return mu[:, None, :], sd[:, None, :]


def relight_glass(src, ref, k_sd=0.9, k_mu=1.0, desat=0.0):
    """src's glass in ref's light: row-banded mean/std transfer inside the glass (keeps ref's sky gradient)."""
    ms, ss = band_stats(src, MG)
    mr, sr = band_stats(ref, MG)
    out = (src - ms) / ss * sr * k_sd + mr * k_mu
    if desat:
        g = out.mean(2, keepdims=True)
        out = g + (out - g) * (1 - desat)
    return np.clip(out, 0, 255)


def relight_ratio(src, base_from, base_to, sig=6):
    """Relight src by the local light ratio between two registered plates of the same place (bed / razai)."""
    a = nd.gaussian_filter(base_from, (sig, sig, 0)) + 8
    b = nd.gaussian_filter(base_to, (sig, sig, 0)) + 8
    return np.clip(src * (b / a), 0, 255)


LAMP = (526.0, 496.0)
YY, XX = np.mgrid[0:PH, 0:PW].astype(np.float32)
LAMP_D = np.hypot(XX - LAMP[0], YY - LAMP[1])


def lamp_mask(night):
    nl = night.mean(2)
    lamp = np.clip((nl - nd.gaussian_filter(nl, 30) - 25) / 60, 0, 1)
    return nd.gaussian_filter(lamp * (LAMP_D < 70), 1)[..., None]


def night_glass(src):
    """The v1 NIGHT 2 recipe on any season's glass: global stat transfer to NIGHT's glass + NIGHT's streetlight."""
    g = MG[..., 0] > 0.5
    a, r = src[g], NIGHT[g]
    out = (src - a.mean(0)) / (a.std(0) + 1e-6) * r.std(0) * 0.9 + r.mean(0) * 1.06
    lm = lamp_mask(NIGHT)
    return np.clip(out * (1 - lm) + NIGHT * lm, 0, 255)


def comp(room, glass, bed):
    return room * MR + glass * MG + bed * MB


def prep():
    dk = 1 - 0.15 * DESK
    # room grades (day only): monsoon cool grey overcast, winter warm low sun
    g = DAY.mean(2, keepdims=True)
    mon_room = (g + (DAY - g) * 0.72) * np.array([0.86, 0.89, 0.95], np.float32)
    win_room = DAY * np.array([1.05, 1.0, 0.92], np.float32)
    P = {}
    P["OCT"] = dict(day=DAY * dk, dusk=DUSK, night=NIGHT)
    P["MON"] = dict(day=comp(mon_room, MONS, DAY) * dk,
                    dusk=comp(DUSK, relight_glass(MONS, DUSK, 0.8, 0.82, desat=0.55), DUSK),
                    night=comp(NIGHT, S309, NIGHT))
    P["WIN"] = dict(day=comp(win_room, WINT, WINT) * dk,
                    dusk=comp(DUSK, relight_glass(WINT, DUSK), relight_ratio(WINT, DAY, DUSK)),
                    night=comp(NIGHT, night_glass(WINT), relight_ratio(WINT, DAY, NIGHT)))
    P["BLOOM"] = dict(day=BLOOM * dk, dusk=comp(DUSK, relight_glass(BLOOM, DUSK), DUSK), night=NIGHT2)
    return P


P = prep()


def sky_masks():
    """Real sky inside the glass of each season's day plate (not leaves, branches or grille)."""
    out = {}
    for s, im in (("OCT", DAY), ("MON", MONS), ("WIN", WINT), ("BLOOM", BLOOM)):
        r, g, b = im[..., 0], im[..., 1], im[..., 2]
        lum = im.mean(2)
        sat = im.max(2) - im.min(2)
        if s == "OCT":
            m = (b > r + 18) & (b > 150) & (g > 120)
        elif s == "MON":
            m = (sat < 40) & (lum > 95) & ~((g > r + 10) & (g > b))
        elif s == "WIN":
            m = (lum > 165) & (sat < 90)
        else:
            m = (lum > 150) & ((r - g) < 35)
        m = nd.binary_opening(m, iterations=1)
        m = nd.binary_erosion(m, iterations=1)
        out[s] = (nd.gaussian_filter(m.astype(np.float32), 0.8)[..., None] * GL)[GY0:GY1, GX0:GX1]
    return out


SKY = sky_masks()
# the grille bars and frame inside the glass box (dark, brownish in DAY): leaves, petals and rain pass BEHIND them
_gb = DAY[GY0:GY1, GX0:GX1]
GRILLE = ((_gb.mean(2) < 95) & (_gb[..., 0] > _gb[..., 2] + 5)).astype(np.float32)
GRILLE = nd.gaussian_filter(nd.binary_dilation(GRILLE > 0.5, iterations=1).astype(np.float32), 0.7)[..., None]
BEHIND = GL[GY0:GY1, GX0:GX1] * (1 - GRILLE)
GH, GW = GY1 - GY0, GX1 - GX0


# ================================================================ procedural layers (the glass box)
def fractal(h, w, seed, octaves=((40, 1.0), (18, 0.5), (8, 0.25), (3, 0.12))):
    rng = np.random.default_rng(seed)
    x = np.zeros((h, w), np.float32)
    for s, a in octaves:
        x += nd.gaussian_filter(rng.standard_normal((h, w)).astype(np.float32), (s * 0.7, s), mode="wrap") * a * s
    x -= x.mean()
    return x / x.std()


CW = 4096                                            # cloud texture width (wraps)
CLOUD_FAR = fractal(GH, CW, 3)
CLOUD_NEAR = fractal(GH, CW, 5, ((55, 1.0), (24, 0.5), (10, 0.25), (4, 0.12)))
VSHADE = np.linspace(1.0, 0.0, GH, dtype=np.float32)[:, None]     # clouds denser toward the top of the glass


def _cum(fun):
    ff = np.arange(-12, 200, 1 / 3)
    v = np.array([fun(f) for f in ff])
    return ff, np.concatenate([[0], np.cumsum(v[1:] * (1 / 3))])


def cloud_speed(f, near):
    """px a FRAME (plate px): real speed about 10 px/s, the 9-frame days 300 (far) / 750 (near) px/s; winter 0.6x."""
    k = float(C.tl(f))
    gw = C.season_w("glass", f)
    sf = gw.get("MON", 0) * 1.15 + gw.get("OCT", 0) * 1.0 + gw.get("WIN", 0) * 0.6 + gw.get("BLOOM", 0) * 0.6
    vs = (750 if near else 300) * k * sf + 10 * (1 - k)
    return vs / 24


_CF = _cum(lambda f: cloud_speed(f, False))
_CN = _cum(lambda f: cloud_speed(f, True))


def cloud_alpha(tex, off, blur_px, thr, soft):
    xs = (np.arange(GW) + int(round(off))) % CW
    a = tex[:, xs]
    if blur_px > 1.5:
        a = nd.uniform_filter1d(a, int(round(blur_px)), axis=1, mode="wrap")
    return smoothstep((a - thr) / soft)


# cloud look per season: (threshold, softness, alpha, colour day)
CLOOK = {"MON": (-0.6, 1.2, 0.85, (150, 154, 160)), "OCT": (0.55, 0.7, 0.9, (250, 250, 248)),
         "WIN": (1.1, 0.9, 0.45, (240, 240, 238)), "BLOOM": (1.2, 0.9, 0.35, (255, 236, 222))}

# rain: thin streaks falling outside (behind the grille) + a few drips running down the glass
_rng = np.random.default_rng(11)
RAIN_TEX = np.zeros((GH * 2, GW), np.float32)
for _ in range(900):
    x, y, ln = _rng.integers(0, GW), _rng.integers(0, GH * 2), _rng.integers(6, 18)
    RAIN_TEX[y:y + ln, x] = _rng.uniform(0.4, 1.0)
DRIPS = [(int(_rng.integers(10, GW - 10)), float(_rng.uniform(0, GH)), float(_rng.uniform(25, 60))) for _ in range(16)]


def rain_layer(f, sub_t):
    k = float(C.tl(f))
    sp = 1500 / 24                                    # px a frame at real speed (falls 1500 px/s)
    off = int(sub_t * 1500) % (GH * 2)
    blur = int(min(160, 22 + 900 * k * 0.15 + 0.6 * sp))
    tex = np.roll(RAIN_TEX, off, 0)[:GH]
    a = nd.uniform_filter1d(tex, max(1, blur), axis=0) * 0.9
    # drips: real speed 25-60 px/s; in the time-lapse they stretch into long trails, then thin out
    d = np.zeros((GH, GW), np.float32)
    teff = sub_t
    for x, y0, v in DRIPS:
        y = (y0 + v * teff) % GH
        trail = int(min(GH * 0.6, 6 + v / 24 * (1 + 30 * k)))
        y0i = int(y) - trail
        d[max(0, y0i):int(y) + 1, x] += np.linspace(0.15, 1.0, int(y) + 1 - max(0, y0i)) * 0.8
        d[int(y):int(y) + 3, max(0, x - 1):x + 2] += 0.9
    d = nd.gaussian_filter(d, 0.8)
    return np.clip(a, 0, 1), np.clip(d, 0, 1)


# dry leaves (last October cycle) and petals (bloom hold): small sprites, glass only, behind the grille
LEAVES = [dict(x0=float(_rng.uniform(20, GW - 20)), f0=float(_rng.uniform(C.LEAF_FALL[0], C.LEAF_FALL[1] - 8)),
               vy=float(_rng.uniform(26, 40)), sway=float(_rng.uniform(6, 16)), ph=float(_rng.uniform(0, 6.3)),
               sz=float(_rng.uniform(4.0, 6.5))) for _ in range(9)]
PETALS = [dict(x0=float(_rng.uniform(30, GW - 30)), f0=float(_rng.uniform(116, 170)), vy=float(_rng.uniform(1.4, 2.4)),
               sway=float(_rng.uniform(10, 22)), ph=float(_rng.uniform(0, 6.3)), sz=float(_rng.uniform(3.0, 4.5)))
          for _ in range(6)]


def sprites(lst, f, frames_life):
    a = Image.new("L", (GW * 2, GH * 2), 0)
    d = ImageDraw.Draw(a)
    any_ = False
    for s in lst:
        u = f - s["f0"]
        if u < 0 or u > frames_life:
            continue
        y = -10 + s["vy"] * u
        if y > GH + 10:
            continue
        x = s["x0"] + s["sway"] * math.sin(s["ph"] + u * 0.35)
        r = s["sz"]
        rot = math.cos(s["ph"] * 2 + u * 0.5)
        d.ellipse([2 * (x - r), 2 * (y - r * 0.45 * abs(rot) - 1), 2 * (x + r), 2 * (y + r * 0.45 * abs(rot) + 1)],
                  fill=255)
        any_ = True
    if not any_:
        return None
    return np.asarray(a.resize((GW, GH), Image.LANCZOS), np.float32)[..., None] / 255.0


# ================================================================ the sun patch (light only)
def wall_pattern(night):
    lum = night.mean(2)
    hi = lum - nd.gaussian_filter(lum, 22)
    m = np.clip((hi - 4) / 14, 0, 1)
    reg = np.zeros_like(m)
    reg[600:850, 700:941] = 1
    reg[470:725, 728:895] = 0
    m = nd.gaussian_filter(m * nd.gaussian_filter(reg, 6), 2.0)
    return m / max(m.max(), 1e-6)


WALLPAT = wall_pattern(NIGHT)


def homography(quad):
    """3x3 H mapping plate (x, y) -> unit square (u, v) for the quad (TL, TR, BR, BL)."""
    src = np.array(quad, np.float64)
    dst = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], np.float64)
    A, b = [], []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    h = np.linalg.solve(np.array(A), np.array(b))
    return np.r_[h, 1].reshape(3, 3)


def grille_light(quad, cols=3, rows=4, box=(380, 980, 941, 1672)):
    """The window grille's light as panes inside quad (plate space), soft-edged."""
    x0, y0, x1, y1 = box
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float64)
    Hm = homography(quad)
    den = Hm[2, 0] * xx + Hm[2, 1] * yy + Hm[2, 2]
    u = (Hm[0, 0] * xx + Hm[0, 1] * yy + Hm[0, 2]) / den
    v = (Hm[1, 0] * xx + Hm[1, 1] * yy + Hm[1, 2]) / den
    inside = smoothstep(np.minimum.reduce([u, 1 - u, v, 1 - v]) * 14)
    fu, fv = (u * cols) % 1.0, (v * rows) % 1.0
    pane = smoothstep((np.minimum(fu, 1 - fu) - 0.06) * 18) * smoothstep((np.minimum(fv, 1 - fv) - 0.06) * 18)
    out = np.zeros((PH, PW), np.float32)
    out[y0:y1, x0:x1] = (inside * pane).astype(np.float32)
    return nd.gaussian_filter(out, 3.0)


# per season: the sun's day in phase q (start, end), how far it reaches, size, colour shift
SUN = {"OCT": dict(q=(0.33, 0.80), deep=0.0, size=0.85, warm=0.0, amp=0.55),
       "WIN": dict(q=(0.31, 0.80), deep=1.0, size=1.25, warm=0.35, amp=0.62),
       "BLOOM": dict(q=(0.30, 0.80), deep=0.3, size=1.0, warm=0.15, amp=0.50)}


def sun_patch(q, season):
    """Light (0..1, per pixel) and colour of the sun patch at day phase q for one season, or None."""
    S = SUN[season]
    a, b = S["q"]
    if not (a < q < b):
        return None
    s = (q - a) / (b - a)                               # 0 (enters on the sheet) .. 1 (high on the wall, gone)
    env = smoothstep(s / 0.12) * (1 - smoothstep((s - 0.72) / 0.28))    # fades in on the sheet, out high on the wall
    if season == "BLOOM":
        # the landing morning: the patch is already on the wall, low, and creeps at real speed; it rises with the sun
        s = 0.50 + (q - 0.33) * 0.6
        env = smoothstep((q - 0.28) / 0.09)
    out = np.zeros((PH, PW, 1), np.float32)
    # the sheet: s 0 .. 0.55, sliding from near the window to the right edge of the bed (deeper in winter)
    ks = 1 - smoothstep((s - 0.42) / 0.16)
    if ks > 0.01:
        u = min(1.0, s / 0.55)
        cx = 520 + 330 * u
        cy = 1055 + 95 * u + 70 * S["deep"]
        z = S["size"]
        quad = [(cx - 85 * z, cy - 30 * z), (cx + 95 * z, cy - 48 * z), (cx + 120 * z, cy + 45 * z * (1 + S["deep"])),
                (cx - 60 * z, cy + 65 * z * (1 + S["deep"]))]
        out += grille_light(quad)[..., None] * SHEET * ks
    # the floor (winter only, the low sun reaches past the bed)
    if S["deep"] > 0.5:
        kf = smoothstep(s / 0.15) * (1 - smoothstep((s - 0.40) / 0.15))
        if kf > 0.01:
            u = min(1.0, s / 0.55)
            cx, cy = 815 + 70 * u, 1530 - 50 * u
            quad = [(cx - 60, cy - 40), (cx + 70, cy - 55), (cx + 90, cy + 50), (cx - 40, cy + 70)]
            out += grille_light(quad, 3, 3)[..., None] * FLOOR * kf * 0.8
    # the wall: s 0.42 .. 1, the v1 climb (the grille pattern NIGHT draws there), stretching taller
    kw = smoothstep((s - 0.40) / 0.16)
    if kw > 0.01:
        uw = (s - 0.40) / 0.60
        dy = 60 - 330 * uw - 60 * S["deep"] * (1 - uw)
        sy = 1.0 + (0.35 + 0.3 * S["deep"]) * uw
        cyw = 740.0
        pat = nd.affine_transform(WALLPAT, [1 / sy, 1.0], offset=[cyw - (cyw + dy) / sy, 0.0], order=1, mode="constant")
        out += nd.gaussian_filter(pat, 2.5)[..., None] * WALL * kw
    col0 = np.array([255, 214, 140], np.float32)
    col1 = np.array([255, 150, 70], np.float32)
    w = min(1.0, max(0.0, s * 0.9 + S["warm"]))
    col = col0 * (1 - w) + col1 * w
    return np.clip(out, 0, 1) * env * S["amp"], col


# ================================================================ one plate-space frame
def weights_avg(f):
    """Mean phase weights over the 3 shutter sub-frames + the sub-phases themselves."""
    cap = C.night_cap(f)
    ws = []
    ps = []
    for d in (-1 / 3, 0.0, 1 / 3):
        p = float(C.phase(f + d))
        ps.append(p)
        ws.append(C.day_weights(p, cap))
    w = np.mean(np.array(ws), 0)
    return w, ps


def plate_at(t):
    f = t * C.FPS
    (wd, wu, wn, gold, dawn), ps = weights_avg(f)
    regions = {r: C.season_w(r, f) for r in ("room", "glass", "bed")}
    masks = {"room": MR, "glass": MG, "bed": MB}
    out = np.zeros((PH, PW, 3), np.float32)
    # dusk plate graded pink at dawn, day plate warm in the gold hour
    for ph, wph in (("day", wd), ("dusk", wu), ("night", wn)):
        if wph < 1e-4:
            continue
        acc = None
        for r, sw in regions.items():
            for s, k in sw.items():
                x = P[s][ph] * (masks[r] * k)
                acc = x if acc is None else acc + x
        if ph == "dusk" and dawn > 0:
            acc = acc * np.array([1 + 0.06 * dawn, 1 - 0.02 * dawn, 1 + 0.05 * dawn], np.float32)
        if ph == "day" and gold > 0:
            acc = acc * np.array([1 + 0.07 * gold, 1 + 0.005 * gold, 1 - 0.13 * gold], np.float32)
        out += acc * wph
    # monsoon overcast: the grey day brightens softly at noon (no sun patch)
    room_mon = regions["room"].get("MON", 0)
    if room_mon > 0:
        q = ps[1] % 1
        lift = room_mon * wd * 0.06 * math.sin(math.pi * min(1, max(0, (q - 0.3) / 0.45)))
        out = out * (1 + lift * MR)

    # ---- the glass box: clouds, mist, rain, leaves, petals
    gb = out[GY0:GY1, GX0:GX1]
    gw = regions["glass"]
    light_lvl = wd + 0.45 * wu
    for s, k in gw.items():
        thr, soft, alpha, cday = CLOOK[s]
        sky = SKY[s] * k
        for tex, cum, far in ((CLOUD_FAR, _CF, True), (CLOUD_NEAR, _CN, False)):
            off = float(np.interp(f, cum[0], cum[1]))
            blur = cloud_speed(f, not far) * 1.0
            a = cloud_alpha(tex, off * (1 if far else 1), blur, thr + (0.25 if far else 0.0), soft)[..., None]
            a = a * (VSHADE[..., None] * 0.6 + 0.4) * alpha * (0.6 if far else 1.0)
            # colour: day colour, lit pink-orange at dusk/dawn, dark silhouettes at night
            cd = np.array(cday, np.float32)
            cu = np.array([230, 165, 150], np.float32) if s != "MON" else np.array([120, 110, 125], np.float32)
            col_day = cd * wd + cu * wu
            dark = gb * 0.55
            col = col_day[None, None, :] + dark * wn
            aa = a * sky * (wd + wu + wn * 0.5)
            gb = gb * (1 - aa) + col * aa
    # winter mist at dawn
    if gw.get("WIN", 0) > 0:
        q = ps[1] % 1
        mist = gw["WIN"] * max(0.0, 1 - abs(q - 0.26) / 0.12) * 0.40
        if mist > 0:
            vg = np.linspace(0.2, 1.0, GH, dtype=np.float32)[:, None, None]
            gb = gb * (1 - mist * vg * BEHIND) + np.array([228, 226, 232], np.float32) * (mist * vg * BEHIND)
    # rain (monsoon glass): streaks outside behind the grille, drips on the glass
    km = gw.get("MON", 0)
    if km > 0:
        rs, dr = rain_layer(f, t)
        loc = nd.gaussian_filter(gb.mean(2), 6)[..., None]
        rc = np.clip(loc * 1.25 + 30, 0, 255)
        ra = rs[..., None] * BEHIND * 0.22 * km
        gb = gb * (1 - ra) + rc * ra
        da = dr[..., None] * GL[GY0:GY1, GX0:GX1] * 0.35 * km * (1 - 0.8 * float(C.tl(f)))
        gb = gb * (1 - da) + np.clip(loc * 1.4 + 40, 0, 255) * da
    # the October tree yellows before it goes bare (green leaves only)
    ky = ease((f - C.YELLOW[0]) / (C.YELLOW[1] - C.YELLOW[0])) * gw.get("OCT", 0)
    if ky > 0:
        g = gb[..., 1]
        green = np.clip((g - np.maximum(gb[..., 0], gb[..., 2]) - 4) / 30, 0, 1)[..., None] * GL[GY0:GY1, GX0:GX1]
        tint = gb * np.array([1.35, 1.02, 0.62], np.float32)
        gb = gb * (1 - green * ky * 0.75) + tint * (green * ky * 0.75)
    # dry leaves, then petals
    lv = sprites(LEAVES, f, 30)
    if lv is not None:
        la = lv * BEHIND * 0.95
        lc = np.array([150, 100, 52], np.float32) * (0.35 + 0.65 * light_lvl)
        gb = gb * (1 - la) + lc * la
    if f > 110:
        pt = sprites(PETALS, f, 200)
        if pt is not None:
            pa = pt * BEHIND * 0.9 * gw.get("BLOOM", 0)
            gb = gb * (1 - pa) + np.array([246, 178, 205], np.float32) * pa
    out[GY0:GY1, GX0:GX1] = gb

    # ---- the sun patch (screen), averaged over the 3 sub-frames: the shutter smears it into a sweep
    rw = regions["room"]
    lit = None
    for p in ps:
        for s, k in rw.items():
            if s not in SUN or k < 1e-3:
                continue
            sp = sun_patch(p % 1, s)
            if sp is None:
                continue
            li, col = sp
            x = li * (col / 255) * (k / 3)
            lit = x if lit is None else lit + x
    if lit is not None:
        out = screen(out, lit)
    return np.clip(out, 0, 255)


# ================================================================ the camera (v1, on the new clock)
Z0, Z1 = 1.00, 1.20
C0, C1 = (50.0, 50.0), (55.0, 100 / Z1 / 2)


def u_of(t):
    a, b, r = T0, T1, DIS
    vmax = 1.0 / ((b - a) - r)
    t = min(b, max(a, t))
    if t < a + r:
        return 0.5 * vmax * (t - a) ** 2 / r
    if t > b - r:
        return 1.0 - 0.5 * vmax * (b - t) ** 2 / r
    return vmax * (r / 2 + (t - a - r))


def box_at(t):
    u = u_of(t)
    z = Z0 * (Z1 / Z0) ** u
    w = 100.0 / z
    cx = C0[0] + (C1[0] - C0[0]) * u
    cy = C0[1] + (C1[1] - C0[1]) * u
    x0 = min(max(cx - w / 2, 0.0), 100 - w)
    y0 = min(max(cy - w / 2, 0.0), 100 - w)
    return x0, y0, w, z


BW, BH = PH * 9 / 16, PH
OX = (PW - BW) / 2


def crop(img, t):
    x0, y0, w, _ = box_at(t)
    im = Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8))
    X0, Y0 = OX + BW * x0 / 100, BH * y0 / 100
    return im.resize((W, H), Image.LANCZOS, box=(X0, Y0, X0 + BW * w / 100, Y0 + BH * w / 100))


# ================================================================ the title, design B2 (screen-fixed, centred)
# v4 = v3's look unchanged (Sourabh's pick, the director's toned-down B, board/S4-TITLE-OPINION.md; layers from
# make_title_v3.py B2: Eczar SemiBold 125 px / 60 px caps tracked 0.16 em, a 220 px rule, block centre y 1010; band of
# shade 30% (hh 260) + frame 4% dimmer, shadow 0.55/10, warm white glow r16 0.15, #FFF7EA). ONLY the entrance changed
# (ANIM-BRIEF-S4-V4-TITLE-IN.md: v3 "appears instantly"; v3 was 0.45 s ease-out cubic = a 25% first-frame jump):
#  - opacity: ease-in-out cubic-bezier(0.42, 0, 0.58, 1) over 1.25 s (largest step 5.7% a frame at 24 fps);
#  - the Hindi words one after another, 0.15 s apart, from 4.88 (after the first warm sun, f 117 = 4.875);
#  - the English line and the rule 0.40 s after line 1 (5.28), the same way; the rule draws out from the centre (1.5 s);
#  - blur 12 > 0 over 1.45 s (ease-out, long tail); the rise is ONE decelerating move from +30 px to -5 px that runs
#    to the scene's end (power 2.5): about 25 px of it while the words fade in, the rest a slow settle, no stop;
#  - the shade, dim and glow follow the text's own opacity (no pop);
#  - exit a touch softer than v3: 7.00 to 7.55 (v3 7.20 to 7.55), cosine, blur 0 > 6.
TY0, TY1 = 650, 1370                                  # the band the title, its glow and shadow live in
TDX = -15                                             # v5 (QA N6): the whole title block 15 px left
TB = {k: np.roll(lmask(WK / f"title-v3-B2-{k}.png")[TY0:TY1], TDX, axis=1) for k in ("l1", "l2", "orn")}
assert all(float(v[:, TDX:].max()) == 0 for v in TB.values())   # nothing wrapped round
TCOL = np.array([255, 247, 234], np.float32)
GLOW = np.array([255, 225, 190], np.float32)
TCYF = 1010                                           # the block centre (frame px)
TCY = TCYF - TY0                                      # block centre inside the band
_by, _bx = np.mgrid[0:H, 0:W].astype(np.float32)
_band = np.clip(1 - np.abs(_by - TCYF) / 260, 0, 1) ** 1.4
_band = _band * (0.75 + 0.25 * np.clip(1 - np.abs(_bx - (W / 2 + TDX)) / (W * 0.9), 0, 1))
SHADE = nd.gaussian_filter(_band, 20)[..., None]

# line 1 split into its words at the empty columns between them (the words never touch: spaces)
_cols = TB["l1"].max(axis=0) > 0.02
_runs, _x = [], 0
while _x < W:
    if _cols[_x]:
        _x0 = _x
        while _x < W and _cols[_x]:
            _x += 1
        _runs.append([_x0, _x])
    _x += 1
_words = [list(_runs[0])]
for r in _runs[1:]:                                   # gaps under 18 px are inside a word (matra, letter spacing)
    if r[0] - _words[-1][1] < 18:
        _words[-1][1] = r[1]
    else:
        _words.append(list(r))
WORDS = []
for i, (x0, x1) in enumerate(_words):
    lo = 0 if i == 0 else (_words[i - 1][1] + x0) // 2
    hi = W if i == len(_words) - 1 else (x1 + _words[i + 1][0]) // 2
    m = np.zeros_like(TB["l1"])
    m[:, lo:hi] = TB["l1"][:, lo:hi]
    WORDS.append(m)
assert len(WORDS) == 3, f"expected 3 words in line 1, found {len(WORDS)}"

T_IN1, STAG, T_IN2 = 4.65, 0.12, 4.90               # v5 (QA S19); v4 4.88, 0.15, 5.28                 # line 1 word starts, word stagger, line 2 + rule start
D_OP, D_BLUR, BLUR0 = 0.90, 1.10, 12.0                # v5; v4 1.25, 1.45
RISE0, RISE1, RISE_P = 30.0, -5.0, 2.5                # rise: +30 px (below) to -5 px at TEND, power 2.5
T_OUT, D_OUT, TEND = 6.85, 0.37, 7.55                 # v5: gone at 7.22 as the S4>S5 join (v4 7.00, 0.55)


def _bezier(p1x, p1y, p2x, p2y, n=4001):
    s = np.linspace(0, 1, n)
    bx = 3 * (1 - s) ** 2 * s * p1x + 3 * (1 - s) * s * s * p2x + s ** 3
    by = 3 * (1 - s) ** 2 * s * p1y + 3 * (1 - s) * s * s * p2y + s ** 3
    return lambda x: float(np.interp(min(1.0, max(0.0, x)), bx, by))


EASE_IO = _bezier(0.42, 0.0, 0.58, 1.0)               # opacity: ease-in-out
EASE_OUT = _bezier(0.25, 0.1, 0.25, 1.0)              # blur and rule: gentle start, long tail


def line_state(t, t_in):
    """alpha, blur px, rise px (positive = below) for a line/word that starts at t_in."""
    k = EASE_IO((t - t_in) / D_OP)
    ko = ease((t - T_OUT) / D_OUT)
    alpha = k * (1 - ko)
    b = BLUR0 * (1 - EASE_OUT((t - t_in) / D_BLUR)) + 6 * ko
    p = min(1.0, max(0.0, (t - t_in) / (TEND - t_in)))
    rise = RISE1 + (RISE0 - RISE1) * (1 - p) ** RISE_P
    return alpha, b, rise


def place_layer(a, rise, sx=1.0, blur_px=0.0):
    """x-only stretch sx about x 540 (the rule), shift down by rise px, then blur."""
    if abs(sx - 1) > 1e-4 or abs(rise) > 1e-3:
        zx = max(sx, 1e-3)
        cx = 540 + TDX
        a = nd.affine_transform(a, [1.0, 1 / zx], offset=[-rise, cx - cx / zx], order=1, mode="constant")
    if blur_px > 0.05:
        a = nd.gaussian_filter(a, blur_px / 2.0)
    return a


def title_alpha(t):
    """the text's opacity per part (for the curve check)"""
    return [line_state(t, T_IN1 + i * STAG)[0] for i in range(3)] + [line_state(t, T_IN2)[0]]


def add_title(fr, t):
    st = [line_state(t, T_IN1 + i * STAG) for i in range(3)]
    s2 = line_state(t, T_IN2)
    ka = max([s[0] for s in st] + [s2[0]])
    if ka <= 1e-3:
        return fr
    x = fr.astype(np.float32)
    # the frame dims 4% and the band of shade comes in with the text's own opacity
    x = x * (1 - 0.04 * ka) * (1 - 0.30 * ka * SHADE)
    m1 = np.zeros_like(TB["l1"])
    for wm, (a, b, r) in zip(WORDS, st):
        if a > 1e-4:
            m1 = m1 + place_layer(wm, r, 1.0, b) * a
    m1 = np.clip(m1, 0, 1)
    a2, b2, r2 = s2
    m2 = place_layer(TB["l2"], r2, 1.0, b2) * a2 * 0.97
    sx = max(0.02, EASE_OUT((t - T_IN2) / 1.2))
    mo = place_layer(TB["orn"], r2, sx, b2 * 0.5) * a2 * 0.97
    allm = np.maximum.reduce([m1, m2, mo])
    band = x[TY0:TY1]
    sh = nd.gaussian_filter(nd.shift(allm, (3, 0), order=1), 10) * 0.55 + nd.gaussian_filter(allm, 25) * 0.22
    band = band * (1 - np.clip(sh, 0, 1))[..., None]
    g = nd.gaussian_filter(allm, 16) * 0.15
    band = 255 - (255 - band) * (1 - g[..., None] * GLOW / 255)
    band = band * (1 - allm[..., None]) + TCOL * allm[..., None]
    x[TY0:TY1] = band
    return x


def frame(t):
    im = np.asarray(crop(plate_at(t), t), np.float32)
    return np.clip(add_title(im, t) + 0.5, 0, 255).astype(np.uint8)


# ================================================================ output
def encode(frames_iter, out, audio=AUDIO, fps=None):
    fps = fps or RFPS
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
           "-i", "-"]
    if audio and Path(audio).exists():
        cmd += ["-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(out)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = 0
    for im in frames_iter:
        enc.stdin.write(im.tobytes())
        n += 1
        if n % 24 == 0:
            print("frame", n, flush=True)
    enc.stdin.close()
    enc.wait()
    print("frames", n, "->", out)


def nframes(fps):
    return int(math.floor((T1 - T0) * fps + 1e-6)) + 1


def write_json():
    rows = [dict(t=round(T0 + k / 24, 4), u=round(u_of(T0 + k / 24), 4), box=[round(v, 3) for v in box_at(T0 + k / 24)])
            for k in range(0, nframes(24), 24)]
    json.dump(dict(scene="Thoda Waqt S4 v5", fps=24, file=[T0, T1], clock="s4v2_clock.py", landmarks=C.landmarks(),
                   season_crossfades_f=C.XF, camera=dict(zoom=[Z0, Z1], centre_start=C0,
                                                          centre_end=[C1[0], round(C1[1], 2)], samples=rows),
                   title=dict(design="B2 (director's toned-down B)", file="title.txt",
                              font="Eczar (OFL): line 1 SemiBold 125 px, line 2 SemiBold 60 px caps tracked 0.16 em, "
                              "a 220 px rule between", block="centred, y 860 to 1127 (centre 1010)",
                              look="band shade 30% (hh 260) + frame dim 4%, shadow 0.55/10, warm white glow r16 0.15, "
                                   "#FFF7EA",
                              line1_words_in=[[T_IN1 + i * STAG, T_IN1 + i * STAG + D_OP] for i in range(3)], line2_in=[T_IN2, T_IN2 + D_OP], rise_px=[RISE0, RISE1], blur=[BLUR0, 0], out=[T_OUT, T_OUT + D_OUT]),
                   audio=str(AUDIO.relative_to(PROJ))), open(HERE / "timing-s4-v5.json", "w"), indent=1)


# ================================================================ the join preview: S3 v4's last 3 s > S4 v2
def join():
    v4 = PROJ / "anim/S3/S3-slideshow-v4.mp4"
    S3_END = 45.6
    n_pre = round(2.65 * 24)
    j0 = (S3_END - 0.35) - n_pre / 24
    n_all = n_pre + round((T1 - T0) * 24)
    # past the end of S3 v4's file (45.54) its last frame is held under the fading half of the dissolve: S3-12 rests
    # there anyway (v1 note 2), and S3's builder is being changed by another job, so it is never re-rendered here.
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{j0:.4f}", "-i", str(v4), "-frames:v",
                            str(round(0.35 * 24) + n_pre + 1), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    v4f = [np.frombuffer(dec.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3)
           for _ in range(n_pre + round(0.35 * 24))]
    dec.stdout.close()

    def frames():
        for n in range(n_all):
            tj = j0 + n / 24
            t4 = tj - S3_END
            if tj < S3_END - 0.35:
                yield v4f[n]
                continue
            k = ease((t4 + 0.35) / DIS)
            if k >= 1 - 1e-4:
                yield frame(t4)
                continue
            a = v4f[min(n, len(v4f) - 1)].astype(np.float32)
            yield np.clip(a * (1 - k) + frame(t4).astype(np.float32) * k + 0.5, 0, 255).astype(np.uint8)

    wav = WK / "_join.wav"
    s3a = PROJ / "audio/S3/S3-FINAL-music.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{j0:.5f}", "-t", f"{2.65 + 0.2:.3f}", "-i", str(s3a),
                    "-i", str(AUDIO), "-filter_complex",
                    f"[0:a]afade=t=out:st={n_pre / 24:.5f}:d=0.2:curve=tri[a];[1:a]afade=t=in:st=0:d=0.2:curve=tri,"
                    f"adelay={n_pre / 24 * 1000:.2f}|{n_pre / 24 * 1000:.2f}[b];[a][b]amix=inputs=2:normalize=0",
                    "-c:a", "pcm_s24le", str(wav)], check=True)
    encode(frames(), HERE / "S3S4-join-v4.mp4", audio=wav, fps=24)
    wav.unlink()


def join_final():
    """S3S4-join-final.mp4 (worker v5build, 2026-11-17): Scene 3 v5c's last 2.65 s (its own 24 fps file) into this
    Scene 4. Past Scene 3's end (45.6) S3-12 is rendered LIVE by Scene 3's builder (v5 layers, faces and friends
    patches on): its pull-back keeps easing to 1.00 at 45.95 under the dissolve (no rest; S3 v5 TAIL)."""
    v5c = PROJ / "anim/S3/S3-slideshow-v5c.mp4"
    S3_END = 45.6
    n_pre = round(2.65 * 24)
    j0 = (S3_END - 0.35) - n_pre / 24
    n_all = n_pre + round((T1 - T0) * 24)
    argv = sys.argv[:]
    sys.argv = [sys.argv[0], "--no-walk", "--json-only"]
    sys.path.insert(0, str(PROJ / "anim" / "S3"))
    import importlib
    b3 = importlib.import_module("build_slideshow_v5")
    sys.argv = argv
    s3 = b3.SHOTS[-1]
    n_file = round((S3_END - j0) * 24)                    # S3 frames from its file: j0 .. 45.6 (exclusive)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{j0:.4f}", "-i", str(v5c), "-frames:v", str(n_file),
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    s3f = [np.frombuffer(dec.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3) for _ in range(n_file)]
    dec.stdout.close()

    def s3_at(n, tj):
        if n < len(s3f):
            return s3f[n].astype(np.float32)
        return b3.render_shot(s3, tj)                       # live past 45.6 (box_at runs to 45.95)

    def frames():
        for n in range(n_all):
            tj = j0 + n / 24
            t4 = tj - S3_END
            if tj < S3_END - 0.35:
                yield s3f[n]
                continue
            k = ease((t4 + 0.35) / DIS)
            if k >= 1 - 1e-4:
                yield frame(t4)
                continue
            yield np.clip(s3_at(n, tj) * (1 - k) + frame(t4).astype(np.float32) * k + 0.5, 0, 255).astype(np.uint8)

    wav = WK / "_join.wav"
    s3a = PROJ / "audio/S3/S3-FINAL-music.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{j0:.5f}", "-t", f"{2.65 + 0.2:.3f}", "-i", str(s3a),
                    "-i", str(AUDIO), "-filter_complex",
                    f"[0:a]afade=t=out:st={n_pre / 24:.5f}:d=0.2:curve=tri[a];[1:a]afade=t=in:st=0:d=0.2:curve=tri,"
                    f"adelay={n_pre / 24 * 1000:.2f}|{n_pre / 24 * 1000:.2f}[b];[a][b]amix=inputs=2:normalize=0",
                    "-c:a", "pcm_s24le", str(wav)], check=True)
    encode(frames(), HERE / "S3S4-join-final.mp4", audio=wav, fps=24)
    wav.unlink()


def sheet(ts, name, scale=0.25):
    ims = [Image.fromarray(frame(t)).resize((int(W * scale), int(H * scale))) for t in ts]
    cols = min(len(ims), 8)
    rows = (len(ims) + cols - 1) // cols
    s = Image.new("RGB", (cols * ims[0].width, rows * ims[0].height))
    for i, im in enumerate(ims):
        s.paste(im, ((i % cols) * im.width, (i // cols) * im.height))
        ImageDraw.Draw(s).text(((i % cols) * im.width + 4, (i // cols) * im.height + 4), f"{ts[i]:.2f}",
                               fill=(255, 0, 0))
    s.save(QA / name, quality=88)


def main():
    write_json()
    if "--still" in sys.argv:
        i = sys.argv.index("--still")
        for v in sys.argv[i + 1:]:
            try:
                t = float(v)
            except ValueError:
                break
            Image.fromarray(frame(t)).save(QA / f"still_{t:.3f}.png")
        return
    if "--sheet" in sys.argv:
        ts = [float(v) for v in arg("--sheet", "").split(",")]
        sheet(ts, arg("--name", "sheet.jpg"), float(arg("--scale", 0.25)))
        return
    if "--join-final" in sys.argv:
        join_final()
        return
    if "--join" in sys.argv:
        join()
        return
    n = nframes(RFPS)
    encode((frame(T0 + k / RFPS) for k in range(n)), OUT)


if __name__ == "__main__":
    main()
