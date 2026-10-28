"""S1-03 lip-flap mouths: line up each local-model mouth edit (gen0..3, 768 px) with the original face crop
(face.png, 240 px from art/graded/S1-03-v3.png at x 560, y 30) and keep only a soft ellipse round the mouth.
Same idea as scripts/align_mouths.py, for single edits instead of a ChatGPT grid.
Usage: s103_mouths.py <mouth-dir> <seed-tag>   -> mouth0..3.png (RGBA, 240 px) + check.png (4x)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

d = Path(sys.argv[1]); tag = sys.argv[2]
face = Image.open(d / "face.png").convert("RGB")
W = face.size[0]
F = np.asarray(face, np.float32)
MX, MY, RX, RY = 79, 150, 25, 15          # mouth centre and ellipse in face.png pixels
yy, xx = np.mgrid[0:W, 0:W]
dd = ((xx - MX) / RX) ** 2 + ((yy - MY) / RY) ** 2
ref = (dd > 2.2) & (yy > 60) & (yy < 200) & (xx > 20) & (xx < 150)   # eyes, nose, cheeks, jaw: must not move
gray = lambda a: a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11


def place(img, s, dx, dy):
    w = round(W * s)
    c = Image.new("RGB", (W, W))
    c.paste(img.resize((w, w), Image.LANCZOS), (round((W - w) / 2 + dx), round((W - w) / 2 + dy)))
    return np.asarray(c, np.float32)


g0 = gray(F)
sheet = Image.new("RGB", (W * 5, W))
sheet.paste(face, (0, 0))
for i in range(4):
    gen = Image.open(d / f"gen{i}-{tag}.png").convert("RGB")
    best = None
    for s in np.arange(0.96, 1.041, 0.005):
        for dx in np.arange(-4, 4.1, 1):
            for dy in np.arange(-4, 4.1, 1):
                e = np.abs(gray(place(gen, s, dx, dy))[ref] - g0[ref]).mean()
                if best is None or e < best[0]:
                    best = (e, s, dx, dy)
    e, s, dx, dy = best
    A = place(gen, s, dx, dy)
    ring = (dd > 1.0) & (dd < 2.0)
    A = A + (F[ring].mean(0) - A[ring].mean(0))          # match skin tone
    alpha = np.clip((1.0 - dd) / 0.4, 0, 1)
    Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha * 255]).astype(np.uint8), "RGBA").save(d / f"mouth{i}.png")
    c = face.convert("RGBA"); c.alpha_composite(Image.open(d / f"mouth{i}.png"))
    sheet.paste(c.convert("RGB"), (W * (i + 1), 0))
    print(f"mouth{i}: scale {s:.3f} shift {dx:.0f},{dy:.0f} err {e:.2f}")
sheet.crop((0, 90, W * 5, 210)).resize((W * 5 * 2, 240), Image.LANCZOS).save(d / "check.png")
