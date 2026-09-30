"""Line up each ChatGPT mouth panel with the original face crop, then cut a feathered mouth patch.

Usage: python align_mouths.py <face-crop.png> <out-dir> <m0.png> <m1.png> ...
For each panel: search scale and shift that best match the original around the nose and cheeks
(not the mouth, which differs), resample onto the crop grid, shift its colours to the original's
skin in a ring around the mouth, and save mouthN.png (RGBA, same size as the crop, soft ellipse).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

face_p, out_dir, panels = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
face = Image.open(face_p).convert("RGB")
W, H = face.size
F = np.asarray(face, np.float32)

CX, CY, RX, RY = 262, 425, 100, 68           # mouth ellipse in crop pixels (Beta, p21)
REF = (110, 250, 420, 395)                    # eyes, nose and cheeks: same in every panel
yy, xx = np.mgrid[0:H, 0:W]
d = ((xx - CX) / RX) ** 2 + ((yy - CY) / RY) ** 2


def gray(a):
    return a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11


def place(img, s, dx, dy):
    """Scale the panel to crop size times s, centred, then shift by dx, dy."""
    w = round(W * s)
    im = img.resize((w, w), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H))
    canvas.paste(im, (round((W - w) / 2 + dx), round((H - w) / 2 + dy)))
    return np.asarray(canvas, np.float32)


x0, y0, x1, y1 = REF
g0 = gray(F)[y0:y1, x0:x1]
for i, p in enumerate(panels):
    img = Image.open(p).convert("RGB")
    best = None
    for s in np.arange(0.92, 1.09, 0.01):          # coarse search
        for dx in range(-40, 41, 4):
            for dy in range(-40, 41, 4):
                e = np.abs(gray(place(img, s, dx, dy))[y0:y1, x0:x1] - g0).mean()
                if best is None or e < best[0]:
                    best = (e, s, dx, dy)
    _, s0, dx0, dy0 = best
    for s in np.arange(s0 - 0.01, s0 + 0.011, 0.0025):   # fine search
        for dx in range(dx0 - 4, dx0 + 5):
            for dy in range(dy0 - 4, dy0 + 5):
                e = np.abs(gray(place(img, s, dx, dy))[y0:y1, x0:x1] - g0).mean()
                if e < best[0]:
                    best = (e, s, dx, dy)
    e, s, dx, dy = best
    A = place(img, s, dx, dy)
    ring = (d > 1.0) & (d < 1.8)                   # skin just outside the patch
    A = A + (F[ring].mean(0) - A[ring].mean(0))    # match skin tone
    alpha = np.clip((1.0 - d) / 0.35, 0, 1)        # soft edge, about the outer third of the ellipse
    rgba = np.dstack([np.clip(A, 0, 255), alpha * 255]).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(out_dir / f"mouth{i}.png")
    print(f"mouth{i}: scale {s:.4f} shift {dx},{dy} err {e:.2f}")
