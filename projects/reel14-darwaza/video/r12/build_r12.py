#!/usr/bin/env python3
"""Reel 14 Darwaza r12 (BUILD-R12-BRIEF.md, 2026-12-08) = r11 (build_r11.py, imported unchanged) + every fix from the
r11 reviews that code and the new drawings can carry (reviews/r11/motion-plan.md, qa-visual.md, blind judges).
Audio sound/r12/reel-r12.wav (mix_r12.py). The full item list with done / not done is video/r12/CHECK.md.

Clock: r11's, with ONE change: the white-out between the hook and scene 2 is 24 frames (0.8 s), not 40: r11 frames
160-199 are played on 24 frames (map12). Everything after is r11 - 16 frames (0.533 s); the audio cuts the same.
All schedules below are in r11 frames (T[0] = the r11 frame on screen); local scene frames are the old builds' own.

What is new (all composited on the PLATE before the camera, so it pushes with the plate; nothing warps a drawing):
- Light layers, one per place on one clock: leaf light (sunny scenes 2/3), the sun patches sliding on the school shoes,
  window dust motes (48 / 55 / the shoes at 68), the hall's light draining to the hook's grey dusk (S5-06), snow
  behind every abroad window (S5-02, S5-03, all of S9), porch lamp breathing + moths (S8 gate, every S10 shot with the
  lamp, the S6 boys), the boys' shadows racing through the light under the door (S7-01).
- Joins: hug > shoes HARD cut on the action (thud leads); shoes > sneakers a LIGHT WIPE (a sun band crosses the
  floor); the legs + trolley ENTER from the top (b2's figure slides in) instead of a one-frame pop; S3 > S4 hard cut on
  the ringtone; S4 > S5 WINDOW FLARE match cut (48 > 55); S5-05 screen off (10 frames) + 0.3 s dark, hard cut to the
  hall; S5-06 light drain then hard cut onto the hook echo (H1c) 3 frames after its bell; the 0.27 s boys-run flash is
  gone (the empty switch holds, push on); S7 > S8 hard cut on the trunk creak; the S8 > S9 cold dip holds 3 solid
  frames; office > gate hard cut on the lane sound.
- Drawings (video/r12/art, art12 + art12b agents) as feathered region patches on the locked hd plates (gain matched).
- Camera (#43): locked on the action shots (door opening, hand off the switch, the bow), slow PULL on the empty hall
  (S5-06), the shoes by the door (S8-03) and the last picture (S10-17); every other shot keeps r11's push.
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r12/build_r12.py <name> [--frames a,b,c]
  (--frames takes r12 frames; --r11 a,b,c takes r11 frames)
"""
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
sys.path.insert(0, str(PRJ / "video/r11"))
_argv = sys.argv; sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("build_r11", PRJ / "video/r11/build_r11.py")
R11 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R11)
sys.argv = _argv
E = R11.E
R10, R9, R8 = R11.R10, R11.R9, R11.R8
HK, S2, S3 = R8.HK, R8.S2, R8.S3
FPS, W, H, CACHE = R8.FPS, R8.W, R8.H, R8.CACHE
PW, PH = R8.PW, R8.PH
ART = HERE / "art"
AUDIO = PRJ / "sound/r12/reel-r12.wav"
T = [0]                                      # the r11 frame on screen (layer clocks)

# ---------------- clock ----------------
WO0, WO_N11, WO_N12 = 160, 40, 24            # the white-out: r11 160-199 on 24 frames
NF12 = E.NF11 - (WO_N11 - WO_N12)            # 4859


def map12(f):
    if f < WO0:
        return f
    if f < WO0 + WO_N12:
        return WO0 + int(round((f - WO0) * WO_N11 / WO_N12))
    return f + WO_N11 - WO_N12


def r11_to_r12(f11):
    if f11 < WO0:
        return f11
    if f11 < WO0 + WO_N11:
        return WO0 + int(round((f11 - WO0) * WO_N12 / WO_N11))
    return f11 - (WO_N11 - WO_N12)


# ---------------- helpers ----------------
def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def have(aid):
    return (ART / f"{aid}.png").exists()


def art_rgb(aid):
    k = "art-" + aid
    if k not in CACHE:
        im = Image.open(ART / f"{aid}.png").convert("RGB")
        if im.size != (PW, PH):
            im = im.resize((PW, PH), Image.LANCZOS)
        CACHE[k] = np.asarray(im, np.float32)
    return CACHE[k]


def artmask(base_arr, aid, key, thr=14.0, grow=14, feather=7.0, minpix=400, box=None, hole=None):
    """(gain-matched art, feathered mask of every real change vs the locked base): only the changed region is pasted,
    every other pixel stays the hd plate's (no softening, ECC < 1 px measured on every drawing)"""
    k = f"am-{key}-{aid}"
    if k not in CACHE:
        B = art_rgb(aid)
        A = base_arr
        d = cv2.GaussianBlur(np.abs(A - B).mean(2), (0, 0), 3)
        m = d > thr

        if box:
            keep = np.zeros_like(m)
            keep[int(box[1] * PH):int(box[3] * PH), int(box[0] * PW):int(box[2] * PW)] = True
            m &= keep
        m = nd.binary_closing(m, iterations=5)
        m = nd.binary_fill_holes(m)
        lab, n = nd.label(m)
        if n:
            sizes = nd.sum(m, lab, range(1, n + 1))
            m = np.isin(lab, 1 + np.where(sizes > minpix)[0])
        m = nd.binary_dilation(m, iterations=grow)
        if hole:                                                  # never over a flapping mouth
            m[int(hole[1] * PH) - 20:int(hole[3] * PH) + 20, int(hole[0] * PW) - 20:int(hole[2] * PW) + 20] = False
        mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), feather)[..., None]
        inside = m
        ring = nd.binary_dilation(inside, iterations=40) & ~inside & (np.abs(A - B).mean(2) < 10)
        g = (A[ring].mean(0) / np.maximum(B[ring].mean(0), 1)).astype(np.float32) if ring.sum() > 500 else np.ones(3, np.float32)
        CACHE[k] = (B * g, mf)
        ys, xs = np.where(inside)
        print(f"  art {aid} on {key}: x {xs.min() if len(xs) else -1}-{xs.max() if len(xs) else -1} "
              f"y {ys.min() if len(ys) else -1}-{ys.max() if len(ys) else -1} gain {np.round(g, 3)}", flush=True)
    return CACHE[k]


def apply_art(base_arr, aid, key, w=1.0, **kw):
    """base with the drawing's changed region pasted at weight w (w < 1: a features dissolve on a locked plate)"""
    if w <= 0 or not have(aid):
        return base_arr
    mb = kw.pop("mask_base", None)
    B, m = artmask(base_arr if mb is None else mb, aid, key, **kw)
    mm = m * w
    return base_arr * (1 - mm) + B * mm


def seq_weight(k, events):
    """events: [(k_on, n_in, k_off, n_out)] -> weight 0..1 of the alternate drawing at local k"""
    w = 0.0
    for on, nin, off, nout in events:
        if k < on or k >= off + nout:
            continue
        if k < on + nin:
            w = max(w, (k - on + 1) / (nin + 1))
        elif k < off:
            w = 1.0
        else:
            w = max(w, 1 - (k - off + 1) / (nout + 1))
    return w


# ---------------- layer 1: leaf light (sunny scenes 2 and 3) ----------------
_TEX = {}


def tex(seed, shape=(900, 560), sig=9.0):
    if seed not in _TEX:
        r = np.random.default_rng(seed).standard_normal(shape).astype(np.float32)
        r = cv2.GaussianBlur(r, (0, 0), sig)
        _TEX[seed] = (r - r.min()) / (r.max() - r.min())
    return _TEX[seed]


def crop(tx, ox, oy, h, w):
    M = np.float32([[1, 0, -ox], [0, 1, -oy]])
    return cv2.warpAffine(tx, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def sunmask(arr, s=6):
    sm = arr[::s, ::s]
    L = sm.mean(2)
    m = np.clip((L - 150) / 55, 0, 1) * np.clip((sm[..., 0] - sm[..., 2] + 5) / 45, 0, 1)
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5)


def leaf(arr, t, s=0.085):
    """a dapple field drifting slowly with a sway (a breeze in the tree outside), only on the sunlit floor and walls:
    darker and warmer in turn, 8 % at most"""
    m = sunmask(arr)
    h, w = m.shape
    ox = 60 + 0.035 * t + 1.6 * math.sin(t / 23.0) + 0.7 * math.sin(t / 9.1)
    oy = 40 + 0.012 * t + 1.1 * math.sin(t / 31.0 + 1.0)
    f1 = crop(tex(11), ox, oy, h, w)
    f2 = crop(tex(12, sig=5.0), ox * 1.3 + 2.0 * math.sin(t / 17.0), oy * 0.8, h, w)
    field = 0.65 * f1 + 0.35 * f2
    d = np.clip((field - 0.47) / 0.10, 0, 1)
    mod = (d - 0.5) * m
    up = cv2.resize(mod, (arr.shape[1], arr.shape[0]), interpolation=cv2.INTER_LINEAR)[..., None]
    return arr * (1 + s * 2 * up) + s * 70 * np.clip(up, 0, None) * np.array([1.0, 0.8, 0.45], np.float32)


def sunslide(arr, t, t0, t1, dx_max=70.0):
    """the sun patches on the floor slide and stretch across the hold (an afternoon passing)"""
    m = sunmask(arr, 4)
    u = ease((t - t0) / max(t1 - t0, 1))
    dx = dx_max * u / 4
    M = np.float32([[1 + 0.06 * u, 0, dx], [0, 1, 0.25 * dx]])
    m2 = cv2.warpAffine(m, M, (m.shape[1], m.shape[0]), borderMode=cv2.BORDER_REPLICATE)
    d = cv2.resize(m2 - m, (arr.shape[1], arr.shape[0]), interpolation=cv2.INTER_LINEAR)[..., None]
    return arr * (1 + 0.20 * d)


# ---------------- layer 2: dust motes in a light shaft ----------------
def motes(arr, t, key, box, n=22, alpha=0.45, fall=0.0, col=(255, 236, 196), size=(1.6, 3.6), fade=1.0):
    if fade <= 0:
        return arr
    k = "motes-" + key
    if k not in CACHE:
        rng = np.random.default_rng(abs(hash(key)) % 2 ** 31)
        CACHE[k] = dict(x=rng.uniform(0, 1, n), y=rng.uniform(0, 1, n), r=rng.uniform(*size, n),
                        a=rng.uniform(0.4, 1.0, n), vx=rng.uniform(-0.12, 0.18, n), vy=rng.uniform(-0.10, 0.06, n) + fall,
                        ph=rng.uniform(0, 6.28, n), per=rng.uniform(40, 110, n))
    P = CACHE[k]
    x0, y0, x1, y1 = int(box[0] * PW), int(box[1] * PH), int(box[2] * PW), int(box[3] * PH)
    bw, bh = x1 - x0, y1 - y0
    lay = Image.new("L", (bw, bh), 0)
    dr = ImageDraw.Draw(lay)
    xs = (P["x"] * bw + P["vx"] * t + 9 * np.sin(6.283 * t / P["per"] + P["ph"])) % bw
    ys = (P["y"] * bh + P["vy"] * t + 6 * np.cos(6.283 * t / (P["per"] * 1.3) + P["ph"])) % bh
    tw = 0.55 + 0.45 * np.sin(6.283 * t / (P["per"] * 0.7) + P["ph"] * 2)
    edge = np.minimum.reduce([xs / 40, (bw - xs) / 40, ys / 40, (bh - ys) / 40, np.ones_like(xs)])
    for x, y, r, a, w_, e in zip(xs, ys, P["r"], P["a"], tw, np.clip(edge, 0, 1)):
        dr.ellipse((x - r, y - r, x + r, y + r), fill=int(255 * a * w_ * e))
    lay = lay.filter(ImageFilter.GaussianBlur(1.1))
    m = np.asarray(lay, np.float32)[..., None] / 255.0 * alpha * fade
    out = arr.copy()
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + np.array(col, np.float32) * m
    return out


# ---------------- layer 3: snow behind the glass (abroad) ----------------
SNOWBOX = {"s5-2": [(0.0, 0.02, 0.62, 0.30)], "s5-3": [(0.0, 0.0, 0.66, 0.25)],
           "s9-1": [(0.0, 0.03, 0.23, 0.78), (0.86, 0.03, 1.0, 0.60)],
           "s9-3": [(0.0, 0.03, 0.23, 0.78), (0.86, 0.03, 1.0, 0.60)],
           "s9-4": [(0.0, 0.0, 0.25, 0.70)], "s9-5": [(0.0, 0.03, 0.20, 0.85), (0.85, 0.05, 1.0, 0.55)]}


def glassmask(arr, tag):
    s = 4
    sm = arr[::s, ::s]
    r, g, b = sm[..., 0], sm[..., 1], sm[..., 2]
    L = sm.mean(2)
    if tag.startswith("s5"):
        m = (b > r + 35) & (L < 150) & (L > 30)
    else:
        m = (b > r + 6) & (L > 160)
    keep = np.zeros_like(m)
    hh, ww = m.shape
    for x0, y0, x1, y1 in SNOWBOX[tag]:
        keep[int(y0 * hh):int(y1 * hh), int(x0 * ww):int(x1 * ww)] = True
    m = nd.binary_opening(m & keep, iterations=2)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
    return cv2.resize(m, (PW, PH), interpolation=cv2.INTER_LINEAR)


SNOWP = {}


def snow_glass(arr, t, tag):
    """one depth only, small, 60 % alpha, drifting down with a sway: behind the glass only"""
    if tag not in SNOWP:
        rng = np.random.default_rng(7)
        n = 520
        SNOWP[tag] = dict(x=rng.uniform(0, PW, n), y=rng.uniform(0, PH, n), r=rng.uniform(2.0, 3.8, n),
                          a=rng.uniform(0.55, 0.95, n), vy=rng.uniform(1.3, 2.4, n), vx=rng.uniform(0.2, 0.7, n),
                          amp=rng.uniform(3, 9, n), per=rng.uniform(40, 90, n), ph=rng.uniform(0, 6.28, n))
    P = SNOWP[tag]
    m = glassmask(arr, tag)
    lay = Image.new("L", (PW, PH), 0)
    dr = ImageDraw.Draw(lay)
    xs = (P["x"] + P["vx"] * t + P["amp"] * np.sin(6.283 * t / P["per"] + P["ph"])) % PW
    ys = (P["y"] + P["vy"] * t) % PH
    for x, y, r, a in zip(xs, ys, P["r"], P["a"]):
        if m[int(y) % PH, int(x) % PW] > 0.05:
            dr.ellipse((x - r, y - r, x + r, y + r), fill=int(255 * a))
    lay = lay.filter(ImageFilter.GaussianBlur(0.9))
    a = np.asarray(lay, np.float32)[..., None] / 255.0 * 0.62 * m[..., None]
    halo = cv2.GaussianBlur(a[..., 0], (0, 0), 2.2)[..., None] * 0.35
    out = arr * (1 - halo * 0.18)                               # a faint grey rim so a flake reads on a pale sky
    return out * (1 - a) + np.array([246, 248, 252], np.float32) * a


# ---------------- layer 4: the porch lamp (breathing light + moths) ----------------
LAMP = {"s8-4": (229, 326, 1.0), "s8-4b": (229, 326, 1.0), "s8-7": (229, 326, 1.0), "s10-1": (409, 422, 0.8),
        "s10-3": (633, 329, 1.2), "s10-7": (925, 266, 1.2), "s10-8": (1271, 159, 1.6), "s10-9": (1256, 143, 1.6),
        "s10-10": (1271, 160, 1.6), "s10-11": (500, 25, 0.8), "s10-12": (1256, 142, 1.6), "s10-14": (570, 40, 0.8),
        "s10-15": (715, 90, 0.9), "s10-16": (667, 263, 1.3), "s10-17": (565, 40, 0.8)}
MOTHS = [dict(rx=95, ry=55, per=58, ph=0.0, j=0.35), dict(rx=135, ry=80, per=83, ph=2.1, j=0.5),
         dict(rx=70, ry=48, per=44, ph=4.0, j=0.25), dict(rx=160, ry=95, per=101, ph=5.2, j=0.6)]


def breath(t):
    return 0.55 * math.sin(6.283 * t / 41) + 0.3 * math.sin(6.283 * t / 17 + 1.0) + 0.15 * math.sin(6.283 * t / 7.3 + 2)


def lamp(arr, t, tag, glob=1.0):
    cx, cy, s = LAMP[tag]
    R = int(420 * s)
    x0, y0, x1, y1 = max(cx - R, 0), max(cy - R, 0), min(cx + R, PW), min(cy + R, PH)
    out = arr * (1 + 0.006 * breath(t) * glob)                # the light on faces and walls, 0.6 %
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * (170 * s) ** 2))[..., None]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 + 0.028 * breath(t) * g)
    # moths: small dark bodies, pale flapping wings, a faint soft shadow thrown away from the lamp
    bw, bh = x1 - x0, y1 - y0
    body = Image.new("L", (bw, bh), 0); wing = Image.new("L", (bw, bh), 0); sh = Image.new("L", (bw, bh), 0)
    db_, dw_, ds_ = ImageDraw.Draw(body), ImageDraw.Draw(wing), ImageDraw.Draw(sh)
    for i, M in enumerate(MOTHS[:4 if s >= 1.0 else 3]):
        a = 6.283 * t / M["per"] + M["ph"] + M["j"] * math.sin(t / (7.0 + i))
        mx = cx + s * M["rx"] * math.cos(a) * (1 + 0.15 * math.sin(t / 11.0 + i)) - x0
        my = cy + s * M["ry"] * math.sin(a) + s * 25 - y0
        r = 3.2 * s
        fl = abs(math.sin(t * 1.9 + i * 1.3))
        db_.ellipse((mx - r * 1.3, my - r * 0.7, mx + r * 1.3, my + r * 0.7), fill=230)
        dw_.ellipse((mx - r * (1.2 + 1.6 * fl), my - r * 1.6, mx + r * (1.2 + 1.6 * fl), my + r * 0.4), fill=150)
        sx, sy = mx + (mx + x0 - cx) * 0.9, my + (my + y0 - cy) * 0.9 + 20 * s
        ds_.ellipse((sx - r * 3, sy - r * 2, sx + r * 3, sy + r * 2), fill=255)
    bm = np.asarray(body.filter(ImageFilter.GaussianBlur(0.8)), np.float32)[..., None] / 255
    wm = np.asarray(wing.filter(ImageFilter.GaussianBlur(1.0)), np.float32)[..., None] / 255
    smk = np.asarray(sh.filter(ImageFilter.GaussianBlur(7 * s)), np.float32)[..., None] / 255
    reg = out[y0:y1, x0:x1]
    reg = reg * (1 - 0.13 * smk)
    reg = reg * (1 - 0.55 * wm) + np.array([236, 214, 170], np.float32) * 0.55 * wm
    reg = reg * (1 - 0.85 * bm) + np.array([70, 52, 38], np.float32) * 0.85 * bm
    out[y0:y1, x0:x1] = reg
    return out


def lamp_screen(img, t, cx, cy, s):
    """the same moths on a pre-rendered screen frame (the S6 boys at the door, v7c as built)"""
    sc = W / PW
    old = LAMP.get("_scr")
    LAMP["_scr"] = (int(cx / sc), int(cy / sc), s)
    big = cv2.resize(img, (PW, PH), interpolation=cv2.INTER_CUBIC)
    big2 = lamp(big, t, "_scr", glob=1.0)
    LAMP["_scr"] = old
    d = cv2.resize(big2 - big, (W, H), interpolation=cv2.INTER_AREA)
    return img + d


# ---------------- layer 5: the hall's light drains to the hook's dusk grey (S5-06) ----------------
DRAIN = dict(a=1948, b=2037)                    # r11 frames: the hard cut in, the cut onto the hook echo


def drain_target():
    if "drain-tgt" not in CACHE:
        R8.CUR[0] = 0
        img = np.asarray(R9.hookf(15, R9.D66 - 15 - 13), np.float32)
        CACHE["drain-tgt"] = (img.reshape(-1, 3).mean(0), img.reshape(-1, 3).std(0))
    return CACHE["drain-tgt"]


def drain(arr, t):
    u = ease((t - DRAIN["a"] - 10) / (DRAIN["b"] - DRAIN["a"] - 14))
    if u <= 0:
        return arr
    mu_t, sd_t = drain_target()
    k = "drain-src"
    if k not in CACHE:
        CACHE[k] = (arr.reshape(-1, 3).mean(0), arr.reshape(-1, 3).std(0))
    mu_s, sd_s = CACHE[k]
    tgt = (arr - mu_s) / sd_s * sd_t + mu_t
    return arr * (1 - u) + tgt * u


# ---------------- layer 6: the boys' shadows under the door (S7-01) ----------------
SH7 = dict(t0=2234, n=20, flick=2282)


def doorstrip(p):
    if "strip7" not in CACHE:
        hh, ww = p.shape[:2]
        reg = np.zeros((hh, ww), bool)
        reg[int(0.45 * hh):int(0.60 * hh), :int(0.28 * ww)] = True       # the line under the door + its floor glow
        m = reg & (p[..., 0] > 150) & (p[..., 0] - p[..., 2] > 60)
        m = nd.binary_opening(m, iterations=2)
        ys, xs = np.where(m)
        CACHE["strip7"] = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)[..., None],
                           (xs.min(), xs.max()) if len(xs) else (0, 1))
        print(f"  S7 door strip: x {CACHE['strip7'][1]} px {int(m.sum())}", flush=True)
    return CACHE["strip7"]


def doorshadows(p, t):
    m, (xa, xb) = doorstrip(p)
    hh, ww = p.shape[:2]
    dark = np.zeros(ww, np.float32)
    xs = np.arange(ww, dtype=np.float32)
    for i, (lag, wdt, dpt) in enumerate(((0, 38, 0.8), (4, 30, 0.7), (9, 26, 0.75))):   # three boys, one direction
        u = (t - SH7["t0"] - lag) / (SH7["n"] - 6)
        if 0 <= u <= 1:
            c = xa - 60 + (xb - xa + 120) * u
            dark = np.maximum(dark, dpt * np.exp(-((xs - c) / wdt) ** 2))
    if SH7["flick"] <= t < SH7["flick"] + 4:
        dark = np.maximum(dark, 0.25 * (1 - abs(t - SH7["flick"] - 1.5) / 2.5))
    if dark.max() <= 0:
        return p
    return p * (1 - m * dark[None, :, None])


# ---------------- which layers on which shot ----------------
LEAF = {"s2", "01a", "02f", "02bc", "03a", "03ccu", "03b", "04fg", "04c", "05a", "05cu"}
MOTES = {"s4-3": dict(box=(0.45, 0.02, 1.0, 0.46), n=24),
         "s5-1": dict(box=(0.45, 0.02, 1.0, 0.40), n=16),
         "s5-6": dict(box=(0.45, 0.18, 0.98, 0.72), n=22),
         "s8-2": dict(box=(0.22, 0.38, 0.74, 0.80), n=16, alpha=0.32, fall=0.22, col=(236, 214, 176))}


def layers(tag, arr):
    t = T[0]
    if tag in LEAF:
        arr = leaf(arr, t)
    if tag in SNOWBOX:
        arr = snow_glass(arr, t, tag)
    if tag in LAMP:
        arr = lamp(arr, t, tag)
    if tag == "s10-13":                                         # the switch wall, lit by the porch lamp off frame
        arr = arr * (1 + 0.012 * breath(t))
    if tag in MOTES:
        kw = dict(MOTES[tag])
        if tag == "s5-6":
            kw["fade"] = 1 - ease((t - DRAIN["a"]) / ((DRAIN["b"] - DRAIN["a"]) * 0.6))
        if tag == "s8-2":
            kw["fade"] = 0.6 + 0.4 * ease((t - 2490) / 10)         # more dust once her thumb wipes the toe
        arr = motes(arr, t, tag, **kw)
    if tag == "s5-6":
        arr = drain(arr, t)
    return arr


# ---------------- camera (#43): locked on action, slow pulls on the empty frames ----------------
CAM = json.load(open(PRJ / "video/r11/darwaza-r11-cam.json"))
ZR = {}
for v in CAM.values():
    for tg, z in v:
        lo, hi = ZR.get(tg, (9, 0))
        ZR[tg] = (min(lo, z), max(hi, z))
PULL = {"s5-6", "s8-3", "s10-17"}
LOCK = {"s10-6", "s10-13", "s10-14"}


def camz(tag, z):
    if tag in PULL and tag in ZR:
        lo, hi = ZR[tag]
        return lo + hi - z
    if tag in LOCK:
        return 1.02
    return z


_vsh = R8.view                                   # r11's view_sh (its push shifts inside cut shots)


def view12(arr, z, anchor, tag):
    return _vsh(layers(tag, arr), camz(tag, z), anchor, tag)


R8.view = view12
R9.view = view12
R10.view = view12
_s2view = S2.view


def s2view12(arr, z, fx, fy):
    return _s2view(np.clip(layers("s2", arr), 0, 255), z, fx, fy)    # S2.view casts without a clip


S2.view = s2view12
_v7w = R9.view7w


def view7w12(p, z):
    return _v7w(doorshadows(p, T[0]), z)


R9.view7w = view7w12

# ---------------- scene 2: grin features dissolve (QA #3), the squeeze (#8) ----------------
S2.SEQ["S2"] = [("S2-02a", 35, 0), ("S2-02b", 123, 8)]          # 8-frame dissolve: the head is registered
_s2load = S2.load


def s2load12(name):
    if name == "S2-02d-sq":
        if not have(name):
            return _s2load("S2-02d")
        k = "p-" + name
        if k not in CACHE:
            CACHE[k] = apply_art(_s2load("S2-02d"), name, "S2-02d", minpix=1500)
        return CACHE[k]
    return _s2load(name)


S2.load = s2load12
SQ_K = 224                                                       # scene 2 local (r11 378 = 12.6 s): the squeeze
S2.SEQ["S4"] = [("S2-02c", 180, 0), ("S2-02d", 198, 0), ("S2-02d-sq", SQ_K, 4)]

# ---------------- the jump: shoes (sun patches slide) > LIGHT WIPE > sneakers > legs ENTER (b2 slides in) ----------------
WIPE_N = 14


def sunband(x, y, c, wdt):
    return np.exp(-((x + 0.35 * y - c) / wdt) ** 2)


def jump12(f):
    J0, JF, JB2, JB3, JB4 = R8.J0, R8.JF, R8.JB2, R8.JB3, R8.JB4
    if f < JF:
        p = sunslide(R8.load("S2-04b"), T[0], 412, 477)
    elif f < JF + WIPE_N:
        u = (f - JF + 1) / (WIPE_N + 1)
        A = sunslide(R8.load("S2-04b"), T[0], 412, 477)
        B = R8.load("S2S3-b1")
        k = "wipe-grid"
        if k not in CACHE:
            yy, xx = np.mgrid[0:PH:4, 0:PW:4].astype(np.float32)
            CACHE[k] = (xx, yy)
        xx, yy = CACHE[k]
        c = -500 + (PW + 0.35 * PH + 1000) * ease(u)
        new = np.clip((c - (xx + 0.35 * yy)) / 160 + 0.5, 0, 1)
        band = sunband(xx, yy, c, 260)
        new = cv2.resize(new, (PW, PH))[..., None]
        band = cv2.resize(band, (PW, PH))[..., None]
        p = A * (1 - new) + B * new
        p = p + band * 120 * np.array([1.0, 0.86, 0.6], np.float32)
        p = p * (1 + 0.12 * band)
    elif f < JB2 - 9:
        p = R8.load("S2S3-b1")
    elif f < JB3:
        p = legs_enter(min(1.0, (f - (JB2 - 9) + 1) / 9))
    elif f < JB4:
        p = R8.load("S2S3-b3r")
    else:
        p = R8.load("S2S3-b4")
    return R8.view(p, 1.0 + R8.zrate(R8.J1 - J0 + 1) * (f - J0), (0.47, 0.58), "jump")


def legs_enter(u):
    """b2's figure (his legs + the trolley: every pixel that differs from b1) slides down in from the top edge"""
    k = "legsm"
    if k not in CACHE:
        A, B = R8.load("S2S3-b1"), R8.load("S2S3-b2")
        d = cv2.GaussianBlur(np.abs(A - B).mean(2), (0, 0), 3) > 16
        d = nd.binary_fill_holes(nd.binary_closing(d, iterations=6))
        d = nd.binary_dilation(d, iterations=6)
        CACHE[k] = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 3)[..., None]
    m = CACHE[k]
    A, B = R8.load("S2S3-b1"), R8.load("S2S3-b2")
    e = 1 - (1 - u) ** 3
    dy = -(1 - e) * 0.55 * PH
    M = np.float32([[1, 0, 0], [0, 1, dy]])
    Bs = cv2.warpAffine(B, M, (PW, PH), borderMode=cv2.BORDER_REPLICATE)
    ms = cv2.warpAffine(m[..., 0], M, (PW, PH))[..., None]
    return A * (1 - ms) + Bs * ms


R8.jump = jump12

# ---------------- scene 3 ----------------
_plate3 = R8.plate3
FR = R8.FR


def cu_art(aid, base):
    k = "cuart-" + aid
    if k not in CACHE:
        raw = apply_art(R8.load(base) if base != "S3-05bc" else s305bc_raw(), aid, base)
        CACHE[k] = (255.0 * (raw / 255.0) ** (1.0 / R8.CU_GAMMA)).astype(np.float32)
    return CACHE[k]


def s305bc_raw():
    k = "raw-S3-05bc"
    if k not in CACHE:
        CACHE[k] = apply_art(R8.load("S3-05b-cu"), "S3-05bc", "S3-05b-cu")
    return CACHE[k]


def plate3_12(name, k):
    if name == "02f" and have("S3-02f-br"):                     # one breath: up, hold, down (4-frame dissolves)
        a = FR["s02f"]
        w = seq_weight(k, [(a + 14, 4, a + 34, 5)])
        return apply_art(R8.load("S3-02f"), "S3-02f-br", "S3-02f", w)
    if name == "02bc":                                            # the hand onto her slipper: 3 frames in, 3 out
        t0 = FR["touch"]
        w = seq_weight(k, [(t0 - 2, 3, t0 + R8.TOUCH_N - 1, 3)])
        if w <= 0:
            return R8.load("S3-02b")
        return R8.load("S3-02b") * (1 - w * R8.regionmask("S3-02b", "S3-02c", (0.40, 0.0, 1.0, 0.68))) + \
            R8.load("S3-02c") * R8.lgain_global("S3-02b", "S3-02c") * w * R8.regionmask("S3-02b", "S3-02c", (0.40, 0.0, 1.0, 0.68))
    if name == "03ccu" and have("S3-03c-cu-bl"):                 # one blink at the change (her eyes move to him)
        a = FR["cab_door"]
        w = seq_weight(k, [(a + 30, 0, a + 33, 0)])
        base = R8.cu("S3-03c-cu")
        return base if w <= 0 else base * (1 - w) + cu_art("S3-03c-cu-bl", "S3-03c-cu") * w
    if name == "05cu" and have("S3-05bc"):
        x = R8.X05C
        b, bc, c = R8.cu("S3-05b-cu"), cu_art("S3-05bc", "S3-05b-cu"), R8.cu("S3-05c-cu")
        if k < x + 4:
            return b
        if k < x + 12:                                           # 05b > 05bc: a features dissolve (locked head)
            u = (k - x - 3) / 9
            return b * (1 - u) + bc * u
        if k < x + 30:
            wbl = seq_weight(k, [(x + 18, 0, x + 21, 0)]) if have("S3-05bc-bl") else 0
            if wbl > 0:
                return bc * (1 - wbl) + cu_art("S3-05bc-bl", "S3-05bc") * wbl
            return bc
        if k < x + 40:                                           # 05bc > 05c
            u = (k - x - 29) / 11
            return bc * (1 - u) + c * u
        cat = FR["out"] - 52                                     # the lower lid fills late in the hold (05c-catch)
        if k >= cat:
            u = min(1.0, (k - cat + 1) / 15)
            return c * (1 - u) + R8.cu("S3-05c-catch-cu") * u
        return c
    return _plate3(name, k)


R8.plate3 = plate3_12

# ---------------- scene 4: the hand to her chest on threes (QA #13) ----------------
_plate4_3 = R8.plate4_3


def plate4_3_12(k):
    h0 = R8.HAND0
    if h0 <= k < h0 + 9:
        return R8.load(("S4-03c-h1", "S4-03c-h2", "S4-03c-h3")[(k - h0) // 3])
    if T[0] >= FLARE0 - 6 and LOWER:                             # art12b #14: the hand down to her lap on twos
        return apply_art(R8.load("S4-03b"), LOWER[min((T[0] - (FLARE0 - 6)) // 2, len(LOWER) - 1)], "S4-03b-lo",
                         mask_base=_load0_4("S4-03b"))
    if h0 + 9 <= k < h0 + 9 + 12:
        u = R8.dw(k, h0 + 9, 12)
        return R8.load("S4-03c-h3") * (1 - u) + R8.load("S4-03a") * u
    return _plate4_3(k)


R8.plate4_3 = plate4_3_12
FLARE0 = 1463                                                   # r11: the flare starts (its peak and the cut 1475)
_load0_4 = R8.load
# art12b #14: her hand lowered before the age flare (S4-03b-d1..d3 if drawn): on twos, then held into the flare
LOWER = [a for a in ("S4-03b-d1", "S4-03b-d2", "S4-03b-d3") if have(a)]

# ---------------- scene 5 ----------------
_plate5 = R9.plate5
R9.SCREEN_OFF = 499


def plate5_12(name, k):
    if name == "s5-3":                                          # the phone down: 3-frame dissolves ear > chest > lap
        if R9.ARM_I - 2 <= k < R9.ARM_I + 1:
            u = (k - R9.ARM_I + 3) / 4
            return _plate5(name, R9.ARM_I - 3) * (1 - u) + R8.load("S5-03i") * u
        if R9.ARM_C - 1 <= k < R9.ARM_C + 2:
            u = (k - R9.ARM_C + 2) / 4
            return R8.load("S5-03i") * (1 - u) + R8.load("S5-03c") * u
    if name == "s5-4" and R9.ANS_C - 2 <= k < R9.ANS_C + 2:     # her phone down: 4 frames
        u = (k - R9.ANS_C + 3) / 5
        return _plate5(name, R9.ANS_C - 3) * (1 - u) + R8.load("S5-04c") * u
    if name == "s5-5":                                          # the screen goes dark over 10 frames
        u = min(1.0, max(0.0, (k - R9.SCREEN_OFF + 1) / 10))
        p = R8.load("S5-05")
        if u <= 0:
            return p
        m = R9.screenmask() * u
        off = np.array([16, 16, 19], np.float32) + 0.12 * p
        glow = cv2.GaussianBlur(R9.screenmask()[..., 0], (0, 0), 30)[..., None] * (1 - u) * 0.0
        return p * (1 - m) + off * m + glow
    if name == "s5-2" and colleague_art():
        return colleague(k)
    return _plate5(name, k)


def colleague_art():
    return [a for a in ("S5-02c-w1", "S5-02c-w2", "S5-02c-w3") if have(a)]


def colleague(k):
    """art12b #15: the colleague walks in from the right edge (3 drawings on twos) ending on S5-02c"""
    seq = colleague_art()
    c0 = R9.SW_2C - 3 * len(seq)
    if k < c0:
        return _plate5("s5-2", min(k, R9.SW_2C - 1))
    if k < R9.SW_2C:
        aid = seq[(k - c0) // 3]
        return apply_art(R8.load("S5-02b"), aid, "S5-02b")
    return R8.load("S5-02c")


R9.plate5 = plate5_12

# ---------------- scene 8 / 9 / 10 plates ----------------
_plate8, _plate9, _plate10 = R10.plate8, R10.plate9, R10.plate10


def plate8_12(nm, k):
    if nm == "s8-2" and have("S8-02-th"):                       # her thumb wipes the dust off the toe and back
        w = seq_weight(k, [(70, 4, 86, 4), (96, 4, 108, 4)])
        return apply_art(R8.load("S8-02"), "S8-02-th", "S8-02", w)
    if nm == "s8-3":                                            # her hands lift away from the shoes (A14 had cut it)
        if k < 172:
            return R8.load("S8-03a")
        if k < 178:
            return R8.load("S8-03i")
        return R8.load("S8-03b")
    return _plate8(nm, k)


# S9-03: the S9-01 walk cycle scaled to the S9-03 setup, then 03a > 03b (slowing) > 03c (stopped)
def figmask(img):
    """the walking man on the corridor plate: dark sweater/hair/trousers + skin + yellow collar, one solid shape"""
    sm = cv2.resize(img, (PW // 2, PH // 2), interpolation=cv2.INTER_AREA)
    L = sm.mean(2)
    green = sm[..., 1] > sm[..., 0] + 8
    m = ((L < 75) | ((sm[..., 0] - sm[..., 2] > 40) & (L > 90))) & ~nd.binary_dilation(green, iterations=3)
    m = nd.binary_opening(m, iterations=2)
    m = nd.binary_closing(m, iterations=10) & ~green
    m = nd.binary_fill_holes(m)
    lab, n = nd.label(m)
    m = lab == 1 + int(np.argmax(nd.sum(m, lab, range(1, n + 1))))
    m = nd.binary_fill_holes(nd.binary_closing(m, iterations=14))
    m = nd.binary_dilation(m, iterations=3)                         # keep the drawn outline
    return cv2.resize(m.astype(np.float32), (PW, PH), interpolation=cv2.INTER_LINEAR)


def walk_xf():
    """the S9-01 figure mapped onto the S9-03a figure (same corridor plate, the man a step closer): a similarity
    fitted on the two silhouettes' head tops, shoulders and widths (bounding geometry of the upper body)"""
    if "xf9" not in CACHE:
        # hand fit (head top, head centre, shoulder width measured on the two plates; SIFT locks onto the shared
        # corridor): S9-03a's man is 1.27x S9-01a's
        sc = 1.27
        CACHE["xf9"] = np.float32([[sc, 0, 720 - sc * 740], [0, sc, 300 - sc * 380]])
    return CACHE["xf9"]


def bg03():
    if "bg03" not in CACHE:
        A = R8.load("S9-03a").astype(np.uint8)
        m = (nd.binary_dilation(figmask(A.astype(np.float32)) > 0.3, iterations=10)).astype(np.uint8) * 255
        s = 0.5
        sm = cv2.inpaint(cv2.resize(A, None, fx=s, fy=s), cv2.resize(m, None, fx=s, fy=s), 9, cv2.INPAINT_TELEA)
        up = cv2.resize(sm, (PW, PH), interpolation=cv2.INTER_CUBIC).astype(np.float32)
        mf = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 4)[..., None]
        CACHE["bg03"] = A * (1 - mf) + up * mf
    return CACHE["bg03"]


def walk03(nm):
    k = "w03-" + nm
    if k not in CACHE:
        M = walk_xf()
        fig = cv2.warpAffine(R8.load(nm), M, (PW, PH), flags=cv2.INTER_CUBIC)
        m = cv2.warpAffine(figmask(R8.load(nm)), M, (PW, PH))
        m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
        CACHE[k] = bg03() * (1 - m) + fig * m
    return CACHE[k]


W9_END, A9_END, B9_END = 264, 274, 329                         # scene 9 local: cycle, 03a, 03b, then 03c


def plate9_12(nm, k):
    if nm == "s9-3":
        if k < W9_END:
            return walk03(R10.WALK9[(k // 7) % 4])
        if k < A9_END:
            return R8.load("S9-03a")
        if k < B9_END:
            return R8.load("S9-03b")
        return R8.load("S9-03c")
    return _plate9(nm, k)


def sob_times(a, b):
    """onsets of his sobs (r11 s) from the r11 voice stem, a..b"""
    k = f"sobs-{a}-{b}"
    if k not in CACHE:
        sr = 48000
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i",
                              str(PRJ / "sound/r11/stems/voice.wav"), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        x = np.abs(np.frombuffer(raw, np.float32))
        hop = 480
        e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
        edb = 20 * np.log10(e + 1e-9)
        thr = max(edb.max() - 14, -45)
        on, last = [], -99
        for i in range(1, len(edb)):
            if edb[i] > thr and edb[i - 1] <= thr and i - last > 25:
                on.append(a + i * hop / sr); last = i
        CACHE[k] = on
        print(f"  sobs {a}-{b}: {np.round(on, 2)}", flush=True)
    return CACHE[k]


def sob_events(k0_reel11, a, b, hold=7):
    """local-frame events for sob drawings: in 2 frames on each sob onset, hold, out 3"""
    ev = []
    for s in sob_times(a, b):
        kk = int(round(s * FPS)) - k0_reel11
        ev.append((kk, 2, kk + hold, 3))
    return ev


F10_11 = E.r10_to_r11_frame(R10.F_S10)                        # r11 frame of scene 10 local 0 (on the r10 clock)


def k10_to_r11(k):
    return E.r10_to_r11_frame(R10.F_S10 + k)


def plate10_12(nm, k):
    s = R10.SW10
    if nm == "s10-3" and have("S10-03-bl"):
        w = seq_weight(k, [(166, 0, 169, 0)])
        return apply_art(R8.load("S10-03"), "S10-03-bl", "S10-03", w)
    if nm == "s10-14":
        base = R8.load("S10-14a" if k < s["b14"] else "S10-14b")
        if k < s["b14"]:
            return base
        off = k10_to_r11(k) - k
        w = seq_weight(k, [(e0 - off, n1, e1 - off, n2) for e0, n1, e1, n2 in
                           [(a + 0, b_, c, d) for a, b_, c, d in sob_events(0, 147.0, 150.1)]])
        out = apply_art(base, "S10-14b-sob", "S10-14b", w)
        wh = min(1.0, max(0.0, (k - (s["b14"] + 45)) / 8))         # her hands lift halfway, 1.5 s into the bow
        return apply_art(out, "S10-14b-hands", "S10-14b-h", wh, mask_base=base)
    if nm == "s10-15" and have("S10-15-w1"):
        base = _plate10(nm, k)                                    # her mouth flap
        off = k10_to_r11(k) - k
        t11 = k + off
        L = 4520                                                  # "Ghar jaiye, Beta" (r11 150.67 s)
        w1 = seq_weight(t11, [(L + 8, 4, L + 22, 4), (L + 52, 4, L + 66, 4)])
        w2 = seq_weight(t11, [(L + 22, 4, L + 40, 5), (L + 66, 4, L + 84, 5)])
        plate = R8.load("S10-15")
        out = apply_art(base, "S10-15-w1", "S10-15", w1, mask_base=plate, hole=R10.MBOX["S10-15"])
        return apply_art(out, "S10-15-w2", "S10-15", w2, mask_base=plate, hole=R10.MBOX["S10-15"])
    if nm == "s10-17" and have("S10-17-sob"):
        off = k10_to_r11(k) - k
        ev = [(e0 - off, n1, e1 - off, n2) for e0, n1, e1, n2 in sob_events(0, 157.4, 162.4)][-2:]
        w = seq_weight(k, ev)
        return apply_art(R8.load("S10-17"), "S10-17-sob", "S10-17", w)
    return _plate10(nm, k)


R10.plate8, R10.plate9, R10.plate10 = plate8_12, plate9_12, plate10_12

# ---------------- art12b: plates replaced at the loader (bump ledger, braid, the closed door) ----------------
_load0 = R8.load
SWAP = {"S4-03a": "S4-03a-br", "S4-03b": "S4-03b-br", "S9-02a": "S9-02a-bp", "S9-02b": "S9-02b-bp",
        "S10-03": "S10-03-dc"}
for _n in ("S7-H0", "S7-Hi", "S7-H1", "S7-H1-m", "S7-H2", "S7-H2-a", "S7-H2-o", "S7-H3", "S7-H2-cu", "S7-H2-cu-a",
           "S7-H2-cu-o", "S7-H3-cu"):
    SWAP[_n] = _n + "-bp"
SWAP = {a: b for a, b in SWAP.items() if have(b)}


def load12(name):
    if name in SWAP:
        k = "sw-" + name
        if k not in CACHE:
            CACHE[k] = apply_art(_load0(name), SWAP[name], name, minpix=150, grow=10)
        return CACHE[k]
    return _load0(name)


R8.load = load12
R9.load = load12
R10.load = load12
S3.load = load12


def whole(aid):
    """a rebuilt plate (art12b #31: the door from inside, our porch): the drawing itself"""
    return art_rgb(aid)


if have("S10-06b-n"):
    LAMP["s10-6"] = (705, 401, 1.0)                             # the rebuilt door from inside: its ceiling lamp
if have("S10-07-n"):                                            # the rebuilt porch: find its ceiling lamp again
    _a = whole("S10-07-n"); _L = _a.mean(2)
    _top = np.zeros_like(_L); _top[:int(0.45 * PH)] = 1
    _s = nd.gaussian_filter(((_L > 235) & (_a[..., 2] < _a[..., 0] - 20)).astype(float), 25) * _top
    _y, _x = np.unravel_index(np.argmax(_s), _s.shape)
    if _s.max() > 0.05:
        LAMP["s10-7"] = (int(_x), int(_y), 1.2)
    print(f"  S10-07-n lamp {_x},{_y} ({_s.max():.2f})", flush=True)

_plate10b = R10.plate10


def onplate(base_name, aid, key=None, w=1.0, **kw):
    return apply_art(_load0(base_name), aid, key or base_name, w, **kw)


def plate10_12b(nm, k):
    s = R10.SW10
    if nm == "s10-3" and have("S10-03-bl"):                     # the blink on the shut-door plate (mask: eyes only)
        w = seq_weight(k, [(166, 0, 169, 0)])
        return apply_art(load12("S10-03"), "S10-03-bl", "S10-03-blk", w, mask_base=_load0("S10-03"))
    if nm == "s10-6" and have("S10-06b-n"):                     # door from inside rebuilt + the opening drawn
        b6 = s["b06"] + 6                                       # she stands 9 frames at the open door (was 3)
        if k < b6 - 6:
            return whole("S10-06a-n")
        if k < b6:
            return whole(("S10-06-i1", "S10-06-i2", "S10-06-i3")[(k - (b6 - 6)) // 2])
        c6 = s["c06"]
        if k < c6 - 1:
            return whole("S10-06b-n")
        if k < c6 + 1:                                          # her head lifts: a 2-frame blend (a longer one ghosts
            u = (k - (c6 - 1) + 1) / 3                          # a second bun: the head moves too far to dissolve)
            return whole("S10-06b-n") * (1 - u) + whole("S10-06c-n") * u
        return whole("S10-06c-n")
    if nm == "s10-7" and have("S10-07-n"):
        return whole("S10-07-n")
    if nm == "s10-12" and have("S10-12a-f1"):                   # the finger drops (3 drawings), then the shy face
        b = s["b12"]
        a12 = R10.m10("S10-12a", R10.LIP10M, k)
        if k < b - 6:
            return a12
        if k < b:
            return apply_art(a12, ("S10-12a-f1", "S10-12a-f2", "S10-12a-f3")[(k - (b - 6)) // 2], "S10-12a",
                             mask_base=_load0("S10-12a"))
        f3 = apply_art(a12, "S10-12a-f3", "S10-12a", mask_base=_load0("S10-12a"))
        nbase = onplate("S10-12a", "S10-12b-n")
        stt = R8.st(R10.LIP10M, k)
        if stt >= 1:                                            # her mouth keeps flapping (12a's mouths, locked head)
            mid = "S10-12a-a" if stt >= 2 else "S10-12a-o"
            if (ART / ".." / "..").exists():
                mm = R10.mmask("S10-12a", mid)
                nbase = nbase * (1 - mm) + _load0(mid) * mm
        u = min(1.0, (k - b + 1) / 10)
        return f3 * (1 - u) + nbase * u
    if nm == "s10-13" and have("S10-13-s1"):                    # the hand slides off the switch: 5 drawings on twos
        b = s["b13"]
        if k < b:
            return _load0("S10-13a")
        j = (k - b) // 2
        if j < 5:
            return onplate("S10-13a", f"S10-13-s{j + 1}")
        return onplate("S10-13a", "S10-13-clean")
    if nm == "s10-14" and have("S10-14-b1"):                    # the bow (4 drawings) and her hand (3), on twos
        b = s["b14"]
        if k < b - 8:
            return _load0("S10-14a")
        if k < b:
            return onplate("S10-14a", f"S10-14-b{(k - (b - 8)) // 2 + 1}")
        h = k - (b + 7)
        cur = onplate("S10-14a", "S10-14-b4") if h < 0 else onplate("S10-14a", f"S10-14-h{min(h // 2, 2) + 1}")
        off = k10_to_r11(k) - k
        ev = [(e0 - off, n1, e1 - off, n2) for e0, n1, e1, n2 in sob_events(0, 147.0, 150.1)]
        w = seq_weight(k, ev)
        return apply_art(cur, "S10-14b-sob", "S10-14b-sob", w, mask_base=_load0("S10-14b"),
                         box=(0.45, 0.45, 0.92, 0.82))
    return _plate10b(nm, k)


R10.plate10 = plate10_12b

# ---------------- joins on the r10 clock (inside R10.frame) ----------------
_r10frame = R10.frame


def r10frame12(f):
    if R10.F_S9 <= f < R10.F_S9 + R10.D89:                       # cold dip: 13 out, 3 solid, 14 in
        k = f - R10.F_S9
        R8.CUR[0] = f
        if k < 13:
            w = (k + 1) / 14
            return R10.scene8(R10.S8_N + k) * (1 - w) + R10.COLD * w
        if k < 16:
            return R10.COLD + np.zeros((H, W, 3), np.float32)
        w = (k - 15) / 15
        return R10.COLD * (1 - w) + R10.scene9(k) * w
    if R10.F_S10 <= f < R10.F_S10 + R10.D910:                    # office > gate: a hard cut on the lane sound
        k = f - R10.F_S10
        R8.CUR[0] = f
        return R10.scene9(R10.S9_N + k) if k < 10 else R10.scene10(k)
    return _r10frame(f)


R10.frame = r10frame12

# ---------------- the reel ----------------
CUT34, FLARE, CUT55, CUTH, RUN0, CUT78 = 1251, 1475, 1948, 2037, 2219, 2472


def flare(img, a):
    """the morning sun in the window behind her blooms warm white (the years pass in its light)"""
    if a <= 0:
        return img
    if "flw" not in CACHE:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        g = np.exp(-(((xx - 0.78 * W) / (0.42 * W)) ** 2 + ((yy - 0.14 * H) / (0.30 * H)) ** 2))
        CACHE["flw"] = (0.45 + 0.55 * g)[..., None]
    w = CACHE["flw"] * a
    return img * (1 - w) + np.array([255, 247, 228], np.float32) * w


def frame12(f12):
    f = map12(f12)
    T[0] = f
    g = E.pic_map(f)
    R11.zshift(g)
    R8.CUR[0] = g
    if 402 <= f < 412:                                           # hug > shoes: a hard cut on the action
        return R11.scene2_a2(g)
    if 412 <= f <= 422:
        return R8.jump(g)
    if 1245 <= f <= 1256:                                        # S3 > S4: a hard cut on the ringtone
        return R11.s3_out(g) if f < CUT34 else R11.s4_in(g)
    if FLARE - 12 <= f < FLARE + 18:                             # S4 > S5: the window flare match cut
        if f < FLARE:
            a = ease((f - (FLARE - 12) + 1) / 12) ** 1.6 * 0.92
            k4 = g - R8.F_S4
            if LOWER:                                            # her hand down before the flare (art12b #14)
                pass
            return flare(R8.shot4(3, k4), a)
        a = 0.92 * (1 - ease((f - FLARE) / 18)) ** 1.3
        return flare(R9.scene5(g - R9.F_S5), a)
    if 1936 <= f < 1960:                                         # S5-05 > S5-06: screen dark, 0.3 s, hard cut
        k = g - R9.F_S5
        return R9.shot5(4, k) if f < CUT55 else R9.shot5(5, k)
    if 2026 <= f < 2050:                                         # S5-06 drains to dusk, hard cut onto the echo's H1c
        if f < CUTH:
            return R9.shot5(5, g - R9.F_S5)
        return np.asarray(R9.hookf(15, R9.D66 - 15 - (2050 - f)), np.float32)
    if 2122 <= f < 2198:                  # S6 boys at the door (v7c): the lamp's moths
        img = R11.frame11(f)
        return lamp_screen(img, f, *LAMP_V7C)
    if RUN0 <= f < 2228:                                         # the 0.27 s run flash: the empty switch holds
        k = "hold-2218"
        if k not in CACHE:
            CACHE[k] = R11.frame11(2218)
        z = 1 + 0.0009 * (f - 2218)
        M = np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]])
        return cv2.warpAffine(CACHE[k], M, (W, H), flags=cv2.INTER_CUBIC)
    if 2466 <= f <= 2477:                                        # S7 > S8: a hard cut on the trunk creak
        return R11.s7_out(g) if f < CUT78 else R11.s8_in(g)
    return R11.frame11(f)


LAMP_V7C = (0.335 * W, 0.062 * H, 0.9)                            # the porch lamp above the boys (screen px)


def out(f12):
    a = frame12(f12)
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r12-test"
    (HERE / "work").mkdir(exist_ok=True)
    if "--frames" in args or "--r11" in args:
        r11 = "--r11" in args
        fs = [int(x) for x in args[args.index("--r11" if r11 else "--frames") + 1].split(",")]
        for f in fs:
            f12 = r11_to_r12(f) if r11 else f
            out(f12).save(HERE / "work" / f"{name}-{'r11-' if r11 else ''}f{f:04d}.png")
        return
    vonly = "--video-only" in args
    dst = HERE / (f"{name}-video.mp4" if vonly else f"{name}.mp4")
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF12}  audio {'none' if vonly else AUDIO.name}", flush=True)
    aud = [] if vonly else ["-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-"] + aud + ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                             "-t", f"{NF12 / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    marks = [r11_to_r12(E.r10_to_r11_frame(x)) for x in (R10.F_S8, R10.F_S9, R10.F_S10)]
    log = {}
    for f in range(NF12):
        R8.LOG.clear()
        ff.stdin.write(out(f).tobytes())
        log[f] = [x for v in R8.LOG.values() for x in v]
        if f % 100 == 0:
            print(" ", f, flush=True)
        if f in marks:                                         # one scene at a time in memory (16 GB Mac)
            old = ("S2", "S3", "S4", "S5", "S6") + (("S8", "S9", "w03") if f == marks[-1] else ())
            for kk in [kk for kk in CACHE if isinstance(kk, str) and any(o in kk[:12] for o in old)]:
                del CACHE[kk]
    ff.stdin.close()
    ff.wait()
    json.dump({str(k): v for k, v in sorted(log.items())}, open(HERE / f"{name}-cam.json", "w"))
    print(dst)


if __name__ == "__main__":
    main()
