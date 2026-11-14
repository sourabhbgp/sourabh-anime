#!/usr/bin/env python3
"""Our phone screen, always INSIDE the drawn phone: find the blank screen in the drawing (bright, flat, the largest
connected region inside a search box), fit its four corners, render our lock screen (blurred class 2 photo, 12:10, the
three wishes cards sliding up softly) as a portrait image and corner-pin it into that quad (perspective transform),
clipped to the screen mask. Nothing outside the screen changes."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
import render_b as R

SW, SH = 720, 1560  # portrait screen render (9:19.5)

def find_screen(img, box, thr=185, flat=22):
    """img float RGB plate; box = (x0, y0, x1, y1) search area. Returns (mask HxW float 0..1, quad TL, TR, BR, BL)."""
    x0, y0, x1, y1 = box; reg = img[y0:y1, x0:x1]
    lum = reg.mean(-1); sd = ndimage.generic_filter(lum, np.std, size=5) if False else np.abs(lum - ndimage.uniform_filter(lum, 7))
    m = (lum > thr) & (sd < flat) & (reg.max(-1) - reg.min(-1) < 70)
    m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m)
    if n == 0: raise RuntimeError('no screen found in %s' % (box,))
    sizes = ndimage.sum(m, lab, range(1, n + 1)); k = int(np.argmax(sizes)) + 1
    m = ndimage.binary_fill_holes(lab == k)
    ys, xs = np.nonzero(m); xs = xs + x0; ys = ys + y0
    s, d = xs + ys, xs - ys
    TL = (xs[s.argmin()], ys[s.argmin()]); BR = (xs[s.argmax()], ys[s.argmax()])
    TR = (xs[d.argmax()], ys[d.argmax()]); BL = (xs[d.argmin()], ys[d.argmin()])
    full = np.zeros(img.shape[:2], np.float32); full[y0:y1, x0:x1] = m
    full = np.asarray(Image.fromarray((full * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    return full, (TL, TR, BR, BL)

def _coeffs(dst, src):
    """PIL PERSPECTIVE coefficients mapping output (dst quad) pixels to input (src quad) pixels."""
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(A, float), np.array(b, float)).tolist()

_wall = {}
def wallpaper():
    if 'w' not in _wall:
        # QA fix 10: PLAIN wallpaper (no class 2 photo before S6, so the S6 photo is a first sight): a soft warm gradient
        y = np.linspace(0, 1, SH)[:, None, None]; top = np.array([88, 60, 92], np.float32); bot = np.array([196, 120, 92], np.float32)
        a = np.broadcast_to(top * (1 - y) + bot * y, (SH, SW, 3))
        _wall['w'] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return _wall['w']

CARDS = [('Neha', 'Happy birthday Mummy!'), ('Kamala', 'Janamdin mubarak ho didi'), ('Lakshmi ji', 'Happy birthday bhabhi ji')]
def lock_screen(f, t0=6, gap=18, dur=16, off=None):
    """portrait lock screen at frame f: cards slide up softly (sine ease, no bounce). off = frame the screen goes black."""
    if off is not None and f >= off: return Image.new('RGB', (SW, SH), (6, 6, 8))
    im = wallpaper().copy(); d = ImageDraw.Draw(im, 'RGBA')
    d.text((SW / 2, 260), '12:10', fill=(255, 255, 255, 245), font=R.font(170, True), anchor='mm')
    d.text((SW / 2, 370), 'Sunday, 15 November', fill=(255, 255, 255, 225), font=R.font(40), anchor='mm')
    for i, (who, txt) in enumerate(CARDS):
        u = R.clamp((f - (t0 + i * gap)) / dur); e = 0.5 - 0.5 * math.cos(math.pi * u)
        if u <= 0: continue
        y = 560 + i * 200 + (1 - e) * 140; x0, cw, ch = 40, SW - 80, 176; al = int(240 * e)
        d.rounded_rectangle([x0, y, x0 + cw, y + ch], radius=34, fill=(250, 246, 242, al))
        d.rounded_rectangle([x0 + 24, y + 40, x0 + 104, y + 120], radius=20, fill=(150, 150, 158, al))  # plain message icon, no logo
        d.rounded_rectangle([x0 + 42, y + 62, x0 + 86, y + 92], radius=8, fill=(250, 250, 250, al))
        d.text((x0 + 128, y + 34), who, fill=(30, 30, 30, al), font=R.font(42, True))
        d.text((x0 + 128, y + 96), txt, fill=(60, 60, 60, al), font=R.font(36))
        d.text((x0 + cw - 24, y + 34), 'now', fill=(120, 120, 120, al), font=R.font(30), anchor='ra')
    return im

def pin(img, screen_im, mask, quad, glow=0.0):
    """corner-pin screen_im (portrait) onto quad (TL, TR, BR, BL) in plate px, clipped by mask; glow brightens the screen."""
    H, W = img.shape[:2]
    P = 160  # edge-extended margin: mask pixels just outside the fitted quad still get screen content, never black
    big = Image.fromarray(np.pad(np.asarray(screen_im), ((P, P), (P, P), (0, 0)), mode='edge'))
    src = [(P, P), (SW + P, P), (SW + P, SH + P), (P, SH + P)]
    warped = big.transform((W, H), Image.PERSPECTIVE, _coeffs(quad, src), Image.BICUBIC)
    a = np.asarray(warped, np.float32) * (1 + glow); m = mask[..., None]
    return img * (1 - m) + np.clip(a, 0, 255) * m

def debug(plate, box, out):
    img = np.asarray(Image.open(plate).convert('RGB'), np.float32)
    m, q = find_screen(img, box); print('quad', q, 'area', int(m.sum()))
    res = pin(img, lock_screen(80), m, q)
    Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)).save(out)
