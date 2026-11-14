#!/usr/bin/env python3
"""Film 02 shared motion module (MOTION-DESIGN.md section 5, jobs 1 to 4). Imported by the three block builders
(video/cuts/H1/build_A.py, video/cuts/_B/render_b.py, video/cuts/S6-01/build_C.py); jobs 5 (handles, assembly) live
in handles.py and assemble.py next to this file. Notes and tests: MOTION-NOTES.md, test_motion.py.

Rules every function keeps (MOTION-DESIGN 3):
- the drawn plate is never warped, rotated or skewed in part: a matte only selects where a filter (blur, light, grade)
  applies, or which WHOLE copy of the plate is composited; our own overlay layers (light, shadow bands, dust, fan
  streaks, the auto sprite) may move and scale freely because they are not part of the drawing;
- no shake, no jitter; every value is a pure function of the frame number (randomness is a hash of the FILM frame,
  so it continues across a cut);
- images are float32 RGB arrays in plate pixels (1672x941 for our drawings), 0..255, applied BEFORE the camera so
  everything rides the camera; `view` is the one camera (same math as build_A.camera, render_b.shoot, build_C.view).

Index (MOTION-DESIGN code -> function):
  CAM2   ease, ease_fast, cam_keys, legal, view
  blur   blur, BlurStack
  POOL   pool, lamp_breath, flame_level
  SCRL   scrl_level, scrl (behaviours: breathe, flicker, die)
  BLOOM  bloom          ADAPT  adapt_out, adapt_in       GRADE  grade, vignette, memory
  WEDGE  wedge          SWEEP  sweep      DAPPLE dapple   HAZE haze   FAN fan   STREAK streak_sprite, streak
  PLX    load_matte, plx_g, plx_g_travel, plx_c           RACK   Rack
  sound  tl, cut_info, film_frame, ev, line_frames
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

LIB = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.abspath(os.path.join(LIB, '..', '..'))
FPS, W, H, SAFE = 24, 1920, 1080, 1.012
PW, PH = 1672, 941


def clamp(u): return max(0.0, min(1.0, u))
def lerp(a, b, u): return a + (b - a) * u


# ------------------------------------------------------------------ eases (whystorio lib/motion.ts)
def _bezier(p1x, p1y, p2x, p2y):
    """CSS cubic-bezier(p1x, p1y, p2x, p2y) as u -> eased u (Newton with bisection fallback)."""
    def bx(t): return 3 * p1x * t * (1 - t) ** 2 + 3 * p2x * t * t * (1 - t) + t ** 3
    def by(t): return 3 * p1y * t * (1 - t) ** 2 + 3 * p2y * t * t * (1 - t) + t ** 3
    def dbx(t): return 3 * p1x * (1 - t) ** 2 + 6 * (p2x - p1x) * t * (1 - t) + 3 * (1 - p2x) * t * t
    def f(u):
        u = clamp(u)
        if u in (0.0, 1.0): return u
        t = u
        for _ in range(8):
            d = dbx(t)
            if abs(d) < 1e-6: break
            t2 = t - (bx(t) - u) / d
            if not 0 <= t2 <= 1: break
            t = t2
        if abs(bx(t) - u) > 1e-5:  # bisection
            lo, hi = 0.0, 1.0
            for _ in range(40):
                t = (lo + hi) / 2
                if bx(t) < u: lo = t
                else: hi = t
        return by(t)
    return f

ease = _bezier(0.45, 0, 0.2, 1)        # the film's one slow editorial in-out
ease_fast = _bezier(0.16, 1, 0.3, 1)   # fast ease-out: only for light arriving (a door opening)
def ease_lin_in(u):
    """Starts already moving (slope 1 = the segment's mean speed), eases out to 0: u + u^2 - u^3."""
    u = clamp(u); return u + u * u - u ** 3
def ease_lin_out(u):
    """Eases in from 0, leaves still moving (slope 1 at the end): mirror of ease_lin_in."""
    return 1 - ease_lin_in(1 - u)


# ------------------------------------------------------------------ camera (CAM2)
def legal(z, cx, cy, iw=PW, ih=PH):
    """Clamp a camera centre (plate fractions) to the window the plate allows at zoom z."""
    s = max(W / iw, H / ih) * z * SAFE
    hw, hh = W / s / 2 / iw, H / s / 2 / ih
    return min(max(cx, hw), 1 - hw), min(max(cy, hh), 1 - hh)

ZMIN = 1.0 / SAFE + 1e-4  # below this the 1920x1080 window leaves the plate


def cam_keys(f, keys, entry='ease', exit='ease', drift=0.0025, still=False, iw=PW, ih=PH, flow=True):
    """Multi-key camera. keys = [(frame, zoom, cx, cy), ...] (cx, cy plate fractions; each key clamped to the plate).
    Zoom is interpolated in log space (an even push), the centre linearly, both on `ease` per segment.
    entry / exit = 'linear' makes the first / last segment start / end at its mean speed (a shot that enters or
    leaves on a HARD cut hits already moving; a shot joined by a dissolve keeps 'ease').
    Before the first and after the last key (incl. handle frames): a linear exit/entry keeps its speed; an eased one
    creeps on at `drift` zoom per second in the same direction (ramped in over 12 frames), so no frame is frozen.
    still=True: no drift (the two dead-still moments, S3-04 after the tap and S7-09).
    Three or more keys (flow=True): one smooth curve through all keys (cubic Hermite, monotone slopes, no overshoot),
    so the camera never stops at an interior key (a drift that bends, S1-08); flow=False eases to a stop at each key.
    Returns (z, cx, cy)."""
    ks = sorted(keys)
    ks = [(float(k[0]), float(k[1])) + legal(k[1], k[2], k[3], iw, ih) for k in ks]
    if len(ks) == 1: ks = ks + [(ks[0][0] + 1, ks[0][1], ks[0][2], ks[0][3])]
    L = [math.log(k[1]) for k in ks]
    last = len(ks) - 2

    def seg_ease(i):
        a = entry == 'linear' and i == 0; b = exit == 'linear' and i == last
        if a and b: return lambda u: clamp(u)
        if a: return ease_lin_in
        if b: return ease_lin_out
        return ease

    def at(i, u):
        if len(ks) > 2 and flow: return tuple(_hermite(ch, i, u) for ch in chans)
        e = seg_ease(i)(u); k0, k1 = ks[i], ks[i + 1]
        return math.exp(lerp(L[i], L[i + 1], e)), lerp(k0[2], k1[2], e), lerp(k0[3], k1[3], e)

    if len(ks) > 2 and flow:  # value and slope per key, per channel (log zoom, cx, cy)
        T_ = [k[0] for k in ks]
        chans = []
        for vals in (L, [k[2] for k in ks], [k[3] for k in ks]):
            sl = _pchip_slopes(T_, vals)
            sl[0] = (vals[1] - vals[0]) / (T_[1] - T_[0]) if entry == 'linear' else 0.0
            sl[-1] = (vals[-1] - vals[-2]) / (T_[-1] - T_[-2]) if exit == 'linear' else 0.0
            chans.append((T_, vals, sl))
        chans[0] = (chans[0][0], chans[0][1], chans[0][2], 'exp')

    if f < ks[0][0]:
        k0, k1 = ks[0], ks[1]; d = f - k0[0]; span = k1[0] - k0[0]
        if entry == 'linear':  # keep the entry speed backwards
            z = math.exp(L[0] + (L[1] - L[0]) / span * d)
            cx, cy = k0[2] + (k1[2] - k0[2]) / span * d, k0[3] + (k1[3] - k0[3]) / span * d
        else:
            sgn = 1.0 if L[1] >= L[0] else -1.0
            z = math.exp(L[0] + (0 if still else sgn * drift / FPS * _ramp(-d)) * -1)
            cx, cy = k0[2], k0[3]
    elif f > ks[-1][0]:
        k0, k1 = ks[-2], ks[-1]; d = f - k1[0]; span = k1[0] - k0[0]
        if exit == 'linear':
            z = math.exp(L[-1] + (L[-1] - L[-2]) / span * d)
            cx, cy = k1[2] + (k1[2] - k0[2]) / span * d, k1[3] + (k1[3] - k0[3]) / span * d
        else:
            sgn = 1.0 if L[-1] >= L[-2] else -1.0
            z = math.exp(L[-1] + (0 if still else sgn * drift / FPS * _ramp(d)))
            cx, cy = k1[2], k1[3]
    else:
        i = 0
        while i < last and f > ks[i + 1][0]: i += 1
        k0, k1 = ks[i], ks[i + 1]
        z, cx, cy = at(i, (f - k0[0]) / (k1[0] - k0[0]))
    z = max(z, ZMIN)
    cx, cy = legal(z, cx, cy, iw, ih)
    return z, cx, cy


def _pchip_slopes(T, V):
    """Monotone (Fritsch-Carlson) slopes at the keys: 0 where the direction changes, so no overshoot."""
    n = len(T); h = [T[i + 1] - T[i] for i in range(n - 1)]; dl = [(V[i + 1] - V[i]) / h[i] for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if dl[i - 1] * dl[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / dl[i - 1] + w2 / dl[i])
    return m


def _hermite(ch, i, u):
    T, V, S = ch[0], ch[1], ch[2]; h = T[i + 1] - T[i]; u = clamp(u)
    h00, h10, h01, h11 = 2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, -2 * u ** 3 + 3 * u * u, u ** 3 - u * u
    v = h00 * V[i] + h10 * h * S[i] + h01 * V[i + 1] + h11 * h * S[i + 1]
    return math.exp(v) if len(ch) > 3 else v


def _ramp(d, k=12.0):
    """Integral of a velocity that ramps 0 -> 1 over k frames (so a drift starts without a kink). d >= 0 frames."""
    d = max(0.0, d)
    return d * d / (2 * k) if d < k else d - k / 2


def view(img, z, cx, cy):
    """THE camera: float crop box at zoom z (over cover-fit, SAFE added), centre (cx, cy) in plate fractions, clamped
    inside the plate, resampled ONCE with lanczos to 1920x1080. Bit-identical to build_A.camera / render_b.shoot /
    build_C.view for the same inputs."""
    ih, iw = img.shape[:2]
    s = max(W / iw, H / ih) * z * SAFE
    w, h = W / s, H / s
    x = min(max(cx * iw - w / 2, 0), iw - w); y = min(max(cy * ih - h / 2, 0), ih - h)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return im.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))


# ------------------------------------------------------------------ blur levels
def blur(img, sigma):
    """Gaussian blur in px (sigma), per channel. sigma <= 0 returns the input."""
    if sigma <= 0.01: return img
    if img.ndim == 3: return ndimage.gaussian_filter(img, (sigma, sigma, 0))
    return ndimage.gaussian_filter(img, sigma)


class BlurStack:
    """Precomputed blur levels of one image, blended between neighbours so any blur in range costs one mix per frame.
    weight (HxW, 0..1): normalised convolution blur(img*w)/blur(w), so pixels outside the zone never bleed into it
    (a rack's sharp front does not leave a halo in the soft back). Levels in px (sigma)."""
    LEVELS = (0.0, 1.5, 3.0, 5.0, 7.0)

    def __init__(self, img, weight=None, levels=LEVELS, fill=30.0):
        self.levels = tuple(levels); self.stack = []
        w = None if weight is None else np.asarray(weight, np.float32).reshape(img.shape[0], img.shape[1], 1)
        if w is not None:  # under the other zone (weight ~ 0) the zone is filled from a wide blur of its own pixels
            wide = blur(img * w, fill) / np.maximum(blur(w, fill), 1e-4)
        for s in self.levels:
            if w is None: self.stack.append(blur(img, s).astype(np.float32))
            else:
                num = blur(img * w, s); den = blur(w, s)
                lv = num / np.maximum(den, 1e-4); a = np.clip(den / 0.5, 0, 1)
                self.stack.append((lv * a + wide * (1 - a)).astype(np.float32))

    def at(self, s):
        lv = self.levels
        if s <= lv[0]: return self.stack[0]
        if s >= lv[-1]: return self.stack[-1]
        i = max(k for k in range(len(lv)) if lv[k] <= s)
        if lv[i] == s: return self.stack[i]
        u = (s - lv[i]) / (lv[i + 1] - lv[i])
        return self.stack[i] * (1 - u) + self.stack[i + 1] * u


# ------------------------------------------------------------------ light pools (POOL)
_PCACHE = {}
def _falloff(shape, x, y, rx, ry, key=None):
    """Soft ellipse light, exp(-2 d^2) (d = 1 on the ellipse), computed on its 2.5-radius box (value at the box edge
    is 4e-6: no visible rectangle). Returns (L, ys, xs) with L sized to the box."""
    k = key or (shape[0], shape[1], round(x, 2), round(y, 2), round(rx, 2), round(ry, 2))
    if k not in _PCACHE:
        ih, iw = shape[:2]
        x0, x1 = max(0, int(x - 2.5 * rx)), min(iw, int(x + 2.5 * rx) + 1)
        y0, y1 = max(0, int(y - 2.5 * ry)), min(ih, int(y + 2.5 * ry) + 1)
        if x1 <= x0 or y1 <= y0: _PCACHE[k] = (None, None, None)
        else:
            yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
            d2 = ((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2
            _PCACHE[k] = (np.exp(-2 * d2)[..., None], slice(y0, y1), slice(x0, x1))
        if len(_PCACHE) > 400: _PCACHE.pop(next(iter(_PCACHE)))
    return _PCACHE[k]


def pool(img, x, y, rx, ry=None, colour=(255, 255, 255), amt=0.1, mode='screen'):
    """A soft light (screen: brightens toward colour) or shade (multiply: darkens toward colour, black by default).
    In place on img (float RGB, plate px) and returned. Replaces the three glow kits (once each cut is redone).
    screen:   255 - (255 - img) * (1 - L * amt * colour/255)
    multiply: img * (1 - L * amt * (1 - colour/255))
    add:      img + L * amt * colour (the old glow kits' maths)"""
    ry = rx if ry is None else ry
    if amt == 0: return img
    L, ys, xs = _falloff(img.shape, x, y, rx, ry)
    if L is None: return img
    c = np.asarray(colour, np.float32) / 255.0
    reg = img[ys, xs]
    if mode == 'screen': img[ys, xs] = 255 - (255 - reg) * (1 - L * amt * c)
    elif mode == 'multiply': img[ys, xs] = reg * (1 - L * amt * (1 - c))
    elif mode == 'add': img[ys, xs] = reg + L * amt * c * 255
    else: raise ValueError(mode)
    return img


def lamp_breath(t, period=6.4, depth=0.03):
    """Lamp breath multiplier: 1 + 0.03 sin(2 pi t / 6.4). t in seconds (use the film clock)."""
    return 1 + depth * math.sin(2 * math.pi * t / period)


def _hash(a, b=0.0):
    v = math.sin(a * 127.1 + b * 311.7) * 43758.5453
    return v - math.floor(v)


def flame_level(g, depth=0.15, seed=3.0):
    """Gas flame strength: stepped on twos, +/- 15 %. g = FILM frame."""
    return 1 + depth * (2 * _hash(g // 2, seed) - 1)


# ------------------------------------------------------------------ sound and the film clock
_TL = None
def tl():
    global _TL
    if _TL is None: _TL = json.load(open(os.path.join(FILM, 'audio', 'timeline.json')))
    return _TL

def cut_info(cid):
    for c in tl()['cuts']:
        if c['id'] == cid: return c
    raise KeyError(cid)

def film_frame(cid, f):
    """Film frame number of cut frame f (handles included)."""
    return cut_info(cid)['start_frame'] + f

def ev(cid, key, handles=0):
    """Cut-relative frames of the sound events whose text contains `key` (case-insensitive) inside the cut
    (plus `handles` frames either side). Sorted. Empty list (and a note on stderr) if none: never asserts."""
    c = cut_info(cid); n = c['frames']
    out = sorted(round(e['t'] * FPS) - c['start_frame'] for e in tl()['sound_events'] if key.lower() in e['what'].lower())
    out = [f for f in out if -handles <= f < n + handles]
    if not out: print('motion.ev: no %r event in %s' % (key, cid), file=sys.stderr)
    return out

def line_frames(cid, who=None, line_id=None):
    """[(in_f, out_f)] cut-relative frames of the line(s) by `who` or with `line_id` that overlap the cut."""
    c = cut_info(cid); s, n = c['start_frame'], c['frames']; r = []
    for l in tl()['lines']:
        if (who and l['who'] != who) or (line_id and l['id'] != line_id): continue
        a, b = round(l['in'] * FPS) - s, round(l['out'] * FPS) - s
        if b >= 0 and a < n: r.append((a, b))
    return r


# ------------------------------------------------------------------ screen light (SCRL)
def scrl_level(cid, f, behaviour='breathe', flashes=(), flash_amt=0.6, f_die=None, depth=None, seed=7.0):
    """Strength multiplier of a screen's light on cut frame f.
    breathe: 1 +/- 3 % on a 6 s sine (phone). flicker: a new random level every 2 frames, +/- 8 %, plus a 4-frame
    flash (+flash_amt decaying) at each frame in `flashes` (a list, or a sound-event key such as 'gunfire').
    f_die (any behaviour): the light fades to 0 over 6 frames from that frame (screen off). Randomness and the
    breath phase run on the FILM frame, so they continue across a cut."""
    g = film_frame(cid, f); t = g / FPS
    if behaviour == 'breathe': lv = 1 + (0.03 if depth is None else depth) * math.sin(2 * math.pi * t / 6.0)
    elif behaviour == 'flicker':
        lv = 1 + (0.08 if depth is None else depth) * (2 * _hash(g // 2, seed) - 1)
        fl = ev(cid, flashes, handles=12) if isinstance(flashes, str) else flashes
        for fe in fl:
            if 0 <= f - fe < 4: lv += flash_amt * (1 - (f - fe) / 4)
    elif behaviour == 'steady': lv = 1.0
    else: raise ValueError(behaviour)
    if f_die is not None and f >= f_die: lv *= 1 - ease((f - f_die) / 6)
    return lv


def scrl(img, cid, f, x, y, rx, ry=None, colour=(140, 180, 255), amt=0.15, behaviour='breathe', mode='screen', **kw):
    """Screen light on a face / hand / steel: a pool whose strength follows scrl_level. In place, returned."""
    return pool(img, x, y, rx, ry, colour, amt * scrl_level(cid, f, behaviour, **kw), mode)


# ------------------------------------------------------------------ bloom, exposure, grade
_BCACHE = {}
def bloom_layer(img, thr=215, sigma=26, key=None):
    """The blurred bright pass (pixels brighter than thr), computed at 1/4 size and smoothly upsampled. Cache it with
    `key` when the plate does not change between frames."""
    if key is not None and key in _BCACHE: return _BCACHE[key]
    ih, iw = img.shape[:2]
    lum = img @ np.array([0.299, 0.587, 0.114], np.float32)
    bp = img * (np.clip((lum - (thr - 15)) / 30, 0, 1)[..., None])  # soft mask: pixels from about thr up, at full value
    q = 4
    small = np.asarray(Image.fromarray(np.clip(bp, 0, 255).astype(np.uint8)).resize((iw // q, ih // q), Image.BOX), np.float32)
    small = blur(small, sigma / q)
    up = np.asarray(Image.fromarray(np.clip(small, 0, 255).astype(np.uint8)).resize((iw, ih), Image.BICUBIC), np.float32)
    up = blur(up, 1.5)  # remove any trace of the 4x grid
    if key is not None:
        _BCACHE[key] = up
        if len(_BCACHE) > 64: _BCACHE.pop(next(iter(_BCACHE)))
    return up


def bloom(img, amt, thr=215, sigma=26, key=None):
    """Bloom on screen blend at amt (0.05 to 0.20; 0.30 in ADAPT). Returns a new array."""
    if amt <= 0: return img
    B = bloom_layer(img, thr, sigma, key)
    return 255 - (255 - img) * (1 - np.clip(B * amt / 255, 0, 1))


def adapt_out(img, f, f0, stops=0.45, bloom0=0.30, bloom1=0.0, frames=14, key=None):
    """Out into the sun: exposure starts +0.45 stop with bloom 0.30 at f0 and settles (fast ease-out) in 14 f."""
    u = ease_fast((f - f0) / frames) if f >= f0 else 0.0
    e = 2 ** (stops * (1 - u))
    out = np.clip(img * e, 0, 255)
    amt = lerp(bloom0, bloom1, u)
    if amt <= 0: return out
    B = np.clip(bloom_layer(img, key=key) * e, 0, 255)  # layer of the (static) input plate, exposed like the frame: pure in f
    return 255 - (255 - out) * (1 - np.clip(B * amt / 255, 0, 1))


def adapt_in(img, f, f0, start=0.35, frames=36, keep=None):
    """Into the dark: brightness starts at `start` and lifts to 1.0 over 36 f (slow ease). keep (HxW 0..1 matte)
    holds that region at full brightness (the moonlit window readable from the first frame)."""
    u = ease((f - f0) / frames) if f >= f0 else 0.0
    k = lerp(start, 1.0, u)
    if keep is None: return img * k
    m = np.asarray(keep, np.float32)[..., None]
    return img * (k + (1 - k) * m)


def grade(img, sat=1.0, warm=0.0, lift=0.0, gain=1.0):
    """Story grade. sat: 1 = as drawn, 0 = grey. warm: +0.03 = 3 % warmer (R up, B down), negative = cooler.
    lift: raise blacks by that many levels (memory 18). gain: exposure multiplier. Ramp values on the FILM clock."""
    out = img
    if sat != 1.0:
        L = (img @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
        out = L + (img - L) * sat
    if warm:
        out = out * np.array([1 + warm, 1 + 0.25 * warm, 1 - warm], np.float32)
    if gain != 1.0: out = out * gain
    if lift: out = lift + out * (1 - lift / 255.0)
    return out


_VCACHE = {}
def vignette_map(h, w, amt):
    """Multiply map: 1 at the centre, 1 - amt in the corners (smooth, elliptical)."""
    k = (h, w, round(amt, 3))
    if k not in _VCACHE:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r2 = ((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2) / 0.5
        _VCACHE[k] = (1 - amt * r2 ** 1.25)[..., None].astype(np.float32)
        if len(_VCACHE) > 8: _VCACHE.pop(next(iter(_VCACHE)))
    return _VCACHE[k]

def vignette(img, amt):
    return img * vignette_map(img.shape[0], img.shape[1], amt)


def memory(img, amt=1.0, key=None):
    """Memory look (3.10): grey 0.85, blacks lifted, vignette 0.40, edges softened 4 px outside a centre ellipse,
    bloom 0.15. amt 0..1 blends it in (a grade move, not a dissolve)."""
    if amt <= 0: return img
    ih, iw = img.shape[:2]
    g = grade(img, sat=1 - 0.85 * amt, lift=18 * amt)
    yy, xx = np.mgrid[0:ih, 0:iw].astype(np.float32)
    e = np.clip((((xx / iw - 0.5) / 0.42) ** 2 + ((yy / ih - 0.5) / 0.40) ** 2 - 1) / 0.6, 0, 1)[..., None] * amt
    g = g * (1 - e) + blur(g, 4) * e
    g = vignette(g, 0.40 * amt)
    B = grade(bloom_layer(img, key=key), sat=1 - 0.85 * amt)  # layer of the ungraded input: pure in amt
    return 255 - (255 - g) * (1 - np.clip(B * 0.15 * amt / 255, 0, 1))


# ------------------------------------------------------------------ overlay rasteriser
def _soft_layer(shape, draw_fn, blur_px, q=2):
    """Draw a grey layer at 1/q size with PIL (draw_fn(ImageDraw, scale)), blur, upsample smoothly. HxWx1, 0..1."""
    ih, iw = shape[:2]
    lay = Image.new('L', (iw // q, ih // q), 0); draw_fn(ImageDraw.Draw(lay), 1.0 / q)
    a = np.asarray(lay, np.float32) / 255.0
    if blur_px > 0: a = blur(a, blur_px / q)
    up = np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).resize((iw, ih), Image.BICUBIC), np.float32) / 255
    return np.clip(up, 0, 1)[..., None]


def _screen(img, L, colour, amt):
    c = np.asarray(colour, np.float32) / 255.0
    return 255 - (255 - img) * (1 - L * amt * c)

def _multiply(img, L, amt, colour=(0, 0, 0)):
    c = np.asarray(colour, np.float32) / 255.0
    return img * (1 - L * amt * (1 - c))


# ------------------------------------------------------------------ WEDGE (door light)
def wedge(img, hinge, latch, open_u, amt=0.26, colour=(255, 244, 222), blur_px=14, shadow=None, dim=0.0, dim_matte=None):
    """Daylight on the floor from a door. hinge = (gap point, far point) on the hinge side, fixed; latch = (gap point,
    far point) of the FULLY open wedge on the latch side. open_u 0..1 slides the latch side from the hinge side to
    full open (0 = shut: the wedge narrows to nothing). The caller keys open_u to the door's drawn states and its
    sound (ease_fast for an opening sweep, ease for a closing). shadow = (polygon, opacity): her soft shadow inside
    the wedge (move the polygon per frame). dim (0.06) with dim_matte (HxW): soft multiply on the door side once the
    light is gone. Returns a new array."""
    out = img
    if open_u > 0.002:
        g0, p0 = hinge; g1, p1 = latch
        G = (lerp(g0[0], g1[0], open_u), lerp(g0[1], g1[1], open_u)); P = (lerp(p0[0], p1[0], open_u), lerp(p0[1], p1[1], open_u))
        poly = [g0, p0, P, G]
        def draw(d, s): d.polygon([(x * s, y * s) for x, y in poly], fill=255)
        L = _soft_layer(img.shape, draw, blur_px)
        if shadow is not None:
            spoly, sop = shadow
            def dsh(d, s): d.polygon([(x * s, y * s) for x, y in spoly], fill=255)
            S = _soft_layer(img.shape, dsh, blur_px * 1.4)
            L = L * (1 - S * sop)
        out = _screen(out, L, colour, amt)
    if dim > 0 and dim_matte is not None:
        out = out * (1 - dim * np.asarray(dim_matte, np.float32).reshape(img.shape[0], img.shape[1], 1))
    return out


# ------------------------------------------------------------------ SWEEP (window bars over a table)
def sweep(img, matte, angle, period, duty, offset, stretch=1.0, origin=(0.0, 0.0), amt=0.35, blur_px=10, colour=(40, 30, 60)):
    """Window-bar shadow bands as our own layer: parallel bands at `angle` degrees (direction of the band normal),
    spacing `period` px, dark fraction `duty`, slid by `offset` px along the normal and scaled by `stretch` about
    `origin` (12 % longer = 1.12), soft (blur 10), multiply at amt, only where `matte` (HxW, the table top) is.
    The drawing is not touched: only this overlay moves."""
    ih, iw = img.shape[:2]; q = 2
    yy, xx = np.mgrid[0:ih:q, 0:iw:q].astype(np.float32)
    a = math.radians(angle)
    u = ((xx - origin[0]) * math.cos(a) + (yy - origin[1]) * math.sin(a)) / stretch - offset / stretch
    ph = (u / period) % 1.0
    band = (ph < duty).astype(np.float32)
    band = blur(band, blur_px / q)
    B = np.asarray(Image.fromarray(np.clip(band * 255, 0, 255).astype(np.uint8)).resize((iw, ih), Image.BICUBIC), np.float32)[..., None] / 255
    M = np.asarray(matte, np.float32).reshape(ih, iw, 1)
    return _multiply(img, B * M, amt, colour)


# ------------------------------------------------------------------ DAPPLE (leaf shade)
def dapple(img, f, matte, n=14, size=(60, 120), amt=0.08, blur_px=20, drift=8, hz=0.15, seed=1.0, colour=(30, 40, 20)):
    """Soft leaf-shade blobs (multiply 0.06 to 0.10) inside `matte` (the sun patches), each drifting +/- 8 px at
    0.15 Hz on its own phase. Positions hashed inside the matte's box."""
    ih, iw = img.shape[:2]
    M = np.asarray(matte, np.float32).reshape(ih, iw)
    ys, xs = np.nonzero(M > 0.2)
    if len(xs) == 0: return img
    bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max()
    t = f / FPS
    def draw(d, s):
        for i in range(n):
            cx = bx0 + _hash(i, seed) * (bx1 - bx0) + drift * math.sin(2 * math.pi * hz * t + i * 1.7)
            cy = by0 + _hash(i + 50, seed) * (by1 - by0) + drift * math.cos(2 * math.pi * hz * 0.83 * t + i * 2.3)
            r = lerp(size[0], size[1], _hash(i + 99, seed)) / 2; e = 0.6 + 0.4 * _hash(i + 7, seed)
            d.ellipse([(cx - r) * s, (cy - r * e) * s, (cx + r) * s, (cy + r * e) * s], fill=255)
    L = _soft_layer(img.shape, draw, blur_px)
    return _multiply(img, L * M[..., None], amt, colour)


# ------------------------------------------------------------------ HAZE (heat over a road)
def haze(img, f, box, n=4, band_h=30, blur_px=12, amt=0.06, rise=10, colour=(255, 240, 215)):
    """Soft bright bands (30 px high) rising 10 px per second inside box (x0, y0, x1, y1), fading in at the bottom
    and out at the top, screen at amt. An overlay, never a displacement of the drawing."""
    x0, y0, x1, y1 = box; t = f / FPS; hgt = y1 - y0
    def draw(d, s):
        for i in range(n):
            v = ((t * rise + i * hgt / n) % hgt) / hgt          # 0 bottom -> 1 top
            yc = y1 - v * hgt; a = int(255 * math.sin(math.pi * v) ** 1.5)
            for k in range(6):  # each band broken along x so it shimmers as it rises
                xa = x0 + (x1 - x0) * (k / 6 + 0.04 * math.sin(t * 0.7 + i + k))
                xb = xa + (x1 - x0) / 6 * (0.7 + 0.3 * _hash(i * 7 + k, math.floor(t * rise / hgt + i / n)))
                d.ellipse([xa * s, (yc - band_h / 2) * s, xb * s, (yc + band_h / 2) * s], fill=a)
    L = _soft_layer(img.shape, draw, blur_px)
    return _screen(img, L, colour, amt)


# ------------------------------------------------------------------ FAN (a turning ceiling fan, from an angle)
def fan_ellipse(cx, cy, tips):
    """The fan's sweep in perspective from three drawn blade tips (plate px), as (rx, ry, tilt_deg) of an ellipse
    centred on the motor (cx, cy): solves A x^2 + B xy + C y^2 = 1 through the tips."""
    M_ = np.array([[(x - cx) ** 2, (x - cx) * (y - cy), (y - cy) ** 2] for x, y in tips], float)
    A, B, C = np.linalg.solve(M_, np.ones(3))
    th = 0.5 * math.atan2(B, A - C)
    c, s_ = math.cos(th), math.sin(th)
    a1 = A * c * c + B * c * s_ + C * s_ * s_; a2 = A * s_ * s_ - B * c * s_ + C * c * c
    assert a1 > 0 and a2 > 0, 'the three tips do not lie on an ellipse around the motor'
    rx, ry = 1 / math.sqrt(a1), 1 / math.sqrt(a2)
    if rx < ry: rx, ry, th = ry, rx, th + math.pi / 2
    if not (0.08 <= ry / rx <= 0.6 and abs(math.degrees(th) % 180 - (0 if math.degrees(th) % 180 < 90 else 180)) < 25):
        raise ValueError('implausible fan ellipse (rx %.0f, ry %.0f, tilt %.0f deg): drawn blades are not in one plane; '
                         'set rx, ry, tilt by hand to cover the three tips' % (rx, ry, math.degrees(th)))
    return rx, ry, math.degrees(th)


def fan(img, f, cx, cy, rx, ry, ceiling, tps=2.2, tilt=0.0, keep=None, hub=0.16, grow=1.06, disc=0.92, ring=0.22,
        blade=(95, 80, 65), streak=0.40, blur_px=5):
    """Paint-over disc for a turning fan seen at an angle (3.9): an ellipse (the blades' sweep in perspective, centre
    on the motor, radii rx, ry, rotated `tilt` degrees, grown by `grow` so the drawn tips are covered) filled with the
    ceiling colour at `disc`, a translucent blade-grey ring at `ring`, and three darker soft streaks whose position
    runs round the ellipse at `tps` turns per second (1.4 in her room at night). `keep` (HxW matte: rod, canopy,
    motor) stays exactly as drawn; without it the inner `hub` of the radius is kept. The blades are never rotated:
    only our streak layer moves round the ellipse."""
    t = f / FPS; th0 = math.radians(tilt); R = (rx * grow, ry * grow)
    def pt(r, ang):
        x, y = R[0] * r * math.cos(ang), R[1] * r * math.sin(ang)
        return cx + x * math.cos(th0) - y * math.sin(th0), cy + x * math.sin(th0) + y * math.cos(th0)
    def disc_d(d, s): d.polygon([(px * s, py * s) for px, py in (pt(1, 2 * math.pi * k / 96) for k in range(96))], fill=255)
    D = _soft_layer(img.shape, disc_d, 3)
    if keep is not None: Kp = np.asarray(keep, np.float32).reshape(img.shape[0], img.shape[1], 1)
    else:
        def hub_d(d, s): d.polygon([(px * s, py * s) for px, py in (pt(hub, 2 * math.pi * k / 48) for k in range(48))], fill=255)
        Kp = _soft_layer(img.shape, hub_d, 2)
    D = D * (1 - Kp)
    c = np.asarray(ceiling, np.float32); g = np.asarray(blade, np.float32)
    out = img * (1 - D * disc) + c * D * disc
    out = out * (1 - D * ring) + g * D * ring
    def streaks(d, s):
        for k in range(3):
            a0 = 2 * math.pi * (tps * t + k / 3)
            for j in range(12):  # a soft blade-shaped smear from the hub to the rim, trailing a little
                r = hub + (1 - hub) * (j + 0.5) / 12; tr = a0 - 0.20 * j / 12
                px, py = pt(r, tr); w = max(R) * 0.06 * (0.6 + r)
                d.ellipse([(px - w) * s, (py - w * R[1] / R[0]) * s, (px + w) * s, (py + w * R[1] / R[0]) * s], fill=255)
    St = _soft_layer(img.shape, streaks, blur_px) * D
    return out * (1 - St * streak) + g * 0.55 * St * streak


# ------------------------------------------------------------------ STREAK (motion-blurred pass)
_SCACHE = {}
def streak_sprite(path, blur_x=90, scale=1.0, min_hole=1500):
    """The sprite (e.g. S2-AUTO.png) as a PREMULTIPLIED RGBA float array, box-blurred along x by blur_x px.
    If the PNG has no alpha, its flat background is keyed out: every background-coloured area connected to the border,
    plus enclosed ones of at least min_hole px (the grey seen through a cabin); small grey parts (hubs) stay."""
    k = (path, blur_x, scale)
    if k in _SCACHE: return _SCACHE[k]
    im = Image.open(path)
    if im.mode != 'RGBA' or np.asarray(im.getchannel('A')).min() == 255:
        rgb = im.convert('RGB'); a = np.asarray(rgb).astype(np.float32)
        bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
        d = np.abs(a - bg).max(axis=2)
        bgm = d <= 18
        lab, nl = ndimage.label(bgm)
        sizes = ndimage.sum(bgm, lab, range(1, nl + 1))
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        drop = [i + 1 for i in range(nl) if (i + 1) in edge or sizes[i] >= min_hole]  # border-connected or a big enclosed hole
        al = Image.fromarray(((~np.isin(lab, drop)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
        im = rgb.convert('RGBA'); im.putalpha(al)
    else: im = im.convert('RGBA')
    if scale != 1.0: im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    a = np.asarray(im, np.float32) / 255.0
    pm = np.concatenate([a[..., :3] * a[..., 3:4], a[..., 3:4]], axis=2)
    pad = blur_x // 2 + 2
    pm = np.pad(pm, ((0, 0), (pad, pad), (0, 0)))
    if blur_x > 1: pm = ndimage.uniform_filter1d(pm, size=int(blur_x), axis=1, mode='constant')
    _SCACHE[k] = pm
    return pm


def streak(img, f, sprite, f0, f1, x0, x1, y):
    """Composite the premultiplied sprite with its centre moving linearly from x0 (frame f0) to x1 (frame f1) at
    height y (plate px; may run off the plate). Returns (image, coverage), coverage = fraction of the frame the
    sprite covers (for HIDE: swap a pose while coverage is high)."""
    if not (f0 - 1 <= f <= f1 + 1): return img, 0.0
    u = (f - f0) / max(1, f1 - f0)
    cx = lerp(x0, x1, u); sh, sw = sprite.shape[:2]
    ox, oy = int(round(cx - sw / 2)), int(round(y - sh / 2))
    ih, iw = img.shape[:2]
    xa, ya, xb, yb = max(0, ox), max(0, oy), min(iw, ox + sw), min(ih, oy + sh)
    if xb <= xa or yb <= ya: return img, 0.0
    S = sprite[ya - oy:yb - oy, xa - ox:xb - ox]
    out = img.copy()
    out[ya:yb, xa:xb] = S[..., :3] * 255 + out[ya:yb, xa:xb] * (1 - S[..., 3:4])
    return out, float(S[..., 3].sum() / (iw * ih))


# ------------------------------------------------------------------ planes (PLX) and RACK
def load_matte(path, feather=0, size=(PW, PH)):
    """Grey PNG matte (white = front object) -> float HxW 0..1 at plate size; optional extra gaussian feather."""
    m = Image.open(path).convert('L')
    if m.size != size: m = m.resize(size, Image.LANCZOS)
    a = np.asarray(m, np.float32) / 255.0
    return blur(a, feather) if feather else a


def _scale_about(arr, s, ax, ay, resample=Image.BICUBIC):
    """Whole layer scaled by s about (ax, ay) (plate px), same size. arr HxW or HxWxC float."""
    if abs(s - 1) < 1e-6: return arr
    ih, iw = arr.shape[:2]
    coeffs = (1 / s, 0, ax - ax / s, 0, 1 / s, ay - ay / s)  # output (x, y) samples input (x/s + ax - ax/s, ...)
    if arr.ndim == 2:
        return np.asarray(Image.fromarray(arr.astype(np.float32), 'F').transform((iw, ih), Image.AFFINE, coeffs, resample), np.float32)
    return np.stack([np.asarray(Image.fromarray(arr[..., c].astype(np.float32), 'F').transform((iw, ih), Image.AFFINE, coeffs, resample), np.float32)
                     for c in range(arr.shape[2])], axis=2)


def plx_g_travel(matte, s_max, ax, ay):
    """How far (px) the matte's inner edge moves at scale s_max about (ax, ay): the largest distance from the anchor
    of a half-strength matte pixel, times (s_max - 1)."""
    ys, xs = np.nonzero(np.asarray(matte) > 0.5)
    if len(xs) == 0: return 0.0
    return float(np.sqrt((xs - ax) ** 2 + (ys - ay) ** 2).max() * (s_max - 1))


def plx_g(img, matte, s, ax, ay, blur_px=4, feather=28, s_max=None, front=None):
    """PLX-G growing plane: a WHOLE copy of the plate through the matte, blurred (it is out of focus), scaled by s
    (1.00 up to 1.03 to 1.07) about (ax, ay) on the frame edge it touches, over the plate. It only grows, so nothing
    behind it is uncovered. Asserts the inner edge travels at most half the feather at s_max (else a double edge
    shows). front: a precomputed blurred copy (pass blur(img, blur_px) once when img is static)."""
    if s_max is not None:
        tr = plx_g_travel(matte, s_max, ax, ay)
        assert tr <= feather / 2 + 0.5, 'PLX-G inner edge travels %.1f px > half the feather (%d)' % (tr, feather / 2)
    F = blur(img, blur_px) if front is None else front
    Fs = _scale_about(F, s, ax, ay); Ms = np.clip(_scale_about(np.asarray(matte, np.float32), s, ax, ay), 0, 1)[..., None]
    return img * (1 - Ms) + Fs * Ms


def plx_c(clean, img, matte, dx, dy=0.0, blur_px=0):
    """PLX-C sliding plane: the room is `clean` (the plate with the front object removed by one art edit); the front
    object (img through matte, optionally blurred) slides over it by (dx, dy) px (at most 40 px in a shot)."""
    assert abs(dx) <= 40 and abs(dy) <= 40, 'PLX-C slide over 40 px'
    F = blur(img, blur_px) if blur_px else img
    ih, iw = img.shape[:2]
    def sh(a):
        coeffs = (1, 0, -dx, 0, 1, -dy)
        if a.ndim == 2: return np.asarray(Image.fromarray(a.astype(np.float32), 'F').transform((iw, ih), Image.AFFINE, coeffs, Image.BICUBIC), np.float32)
        return np.stack([sh(a[..., c]) for c in range(a.shape[2])], axis=2)
    Fs = sh(F); Ms = np.clip(sh(np.asarray(matte, np.float32)), 0, 1)[..., None]
    return clean * (1 - Ms) + Fs * Ms


class Rack:
    """RACK focus from one matte (front object = 1, everything else = 0) on one plate. Each zone is precomputed at
    the BlurStack levels by normalised convolution (no halo of one zone in the other); the front's matte spreads with
    its own blur (an out-of-focus edge grows soft). at(bf, bb) -> image with the front at blur bf px and the back at
    bb px. A rack = bf 0 -> 6 while bb 6 -> 0 (or the reverse) over 14 to 18 frames on `ease`, one per shot."""

    def __init__(self, img, matte, levels=BlurStack.LEVELS):
        m = np.clip(np.asarray(matte, np.float32), 0, 1)
        self.front = BlurStack(img, m, levels); self.back = BlurStack(img, 1 - m, levels)
        self.mstack = [np.clip(blur(m, s), 0, 1)[..., None] for s in levels]; self.levels = levels

    def _m(self, s):
        lv = self.levels
        if s <= lv[0]: return self.mstack[0]
        if s >= lv[-1]: return self.mstack[-1]
        i = max(k for k in range(len(lv)) if lv[k] <= s); u = (s - lv[i]) / (lv[i + 1] - lv[i])
        return self.mstack[i] * (1 - u) + self.mstack[i + 1] * u

    def at(self, bf, bb):
        M = self._m(bf)
        return self.front.at(bf) * M + self.back.at(bb) * (1 - M)


def rack_curve(f, f0, frames, a0, a1):
    """A blur value easing from a0 to a1 starting at frame f0 over `frames` (14 to 18)."""
    return lerp(a0, a1, ease((f - f0) / frames))
