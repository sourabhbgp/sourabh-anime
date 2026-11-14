#!/usr/bin/env python3
"""Mouth patches for a small face whose sheet skin does not match the plate: fill the plate's own mouth with its
surrounding skin (masked blur), then lay ONLY the sheet's mouth lines (pixels clearly darker or redder than the cell's
skin) on top, placed by measured centres and eye-spacing scale. m0 = the plate's own closed mouth (no patch).
Usage: mouthfill_b.py CUT PLATE SHEET px py mx my scale rx ry"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FB = os.path.join(FILM, 'frames', 'B-s3-s5')
cid, plate, sheet = sys.argv[1:4]; px, py, mx, my = map(float, sys.argv[4:8]); s, rx, ry = map(float, sys.argv[8:11])
P = np.asarray(Image.open(os.path.join(FB, plate + '.png')).convert('RGB'), np.float32); H, W = P.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]; dd = ((xx - px) / rx) ** 2 + ((yy - py) / ry) ** 2
hole = (dd <= 1.0).astype(np.float32)
def blur(a, r):
    return np.asarray(Image.fromarray(a.astype(np.float32), 'F').resize((W // 2, H // 2), Image.BOX).resize((W, H), Image.BICUBIC), np.float32) if r == 0 else a
# masked normalized fill from the skin ring around the mouth (iterate small blurs)
fill = P.copy(); known = 1 - hole
for it in range(40):
    num = np.dstack([np.asarray(Image.fromarray((fill[..., c] * known).astype(np.float32), 'F').filter(ImageFilter.BoxBlur(2)) if False else
                                ndimage_blur((fill[..., c] * known)), np.float32) for c in range(3)]) if False else None
    break
from scipy import ndimage
k = max(3.0, rx / 2)
num = np.dstack([ndimage.gaussian_filter(P[..., c] * (1 - hole), k) for c in range(3)]); den = ndimage.gaussian_filter(1 - hole, k)[..., None] + 1e-4
skin = num / den
base = P * (1 - hole[..., None]) + skin * hole[..., None]
sh = Image.open(os.path.join(FB, sheet + '.png')).convert('RGB'); cw, ch = sh.width // 3, sh.height // 2
d = os.path.join(FILM, 'video', 'cuts', cid, 'mouths'); os.makedirs(d, exist_ok=True)
soft = np.clip((1.25 - dd) / 0.4, 0, 1)
for k_ in range(4):
    out = os.path.join(d, 'm%d.png' % k_)
    if k_ == 0:
        Image.fromarray(np.zeros((H, W, 4), np.uint8), 'RGBA').save(out); continue   # closed: the plate's own mouth
    c = sh.crop(((k_ % 3) * cw, (k_ // 3) * ch, (k_ % 3 + 1) * cw, (k_ // 3 + 1) * ch))
    c = np.asarray(c.resize((round(cw * s), round(ch * s)), Image.LANCZOS), np.float32)
    A = np.zeros_like(P); ox, oy = round(px - mx * s), round(py - my * s)
    x0, y0 = max(ox, 0), max(oy, 0); x1, y1 = min(ox + c.shape[1], W), min(oy + c.shape[0], H)
    A[y0:y1, x0:x1] = c[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    ring = (dd > 1.2) & (dd < 2.2); cs = np.median(A[ring], 0)
    lines = np.clip((np.abs(A - cs).max(-1) - 25) / 40, 0, 1) * (dd < 1.3)        # mouth lines / interior only
    lines = np.asarray(Image.fromarray((lines * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    rgb = base * (1 - lines[..., None]) + A * lines[..., None]
    alpha = np.maximum(hole * soft, lines) * (dd < 1.6)
    Image.fromarray(np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8), 'RGBA').save(out)
print(cid, 'mouth fill ok')
