#!/usr/bin/env python3
"""r14n nearly: encode the replacement clips (ffv1 level 3, bgr0 lossless RGB, 1080x1920, 30 fps, r14m frame keyed),
verify every decoded frame is bit-identical to its PNG, write before-after.png (before top, after bottom per range;
then full-size crops of every changed face, mouth and hand). Usage: build_clips.py (from the package folder)"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

PK = Path(__file__).resolve().parents[1]
OUT, M = PK / "work/out", PK / "work/m"
RANGES = [("cab", 606, 655), ("air", 919, 927), ("flare", 1095, 1110), ("m55", 1507, 1512), ("trunk", 1945, 1966)]
W, H = 1080, 1920
for name, a, b in RANGES:
    clip = PK / f"nearly-{name}-r14m-{a}-{b}.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-start_number", str(a), "-i", str(OUT / "f%04d.png"),
                    "-frames:v", str(b - a), "-c:v", "ffv1", "-level", "3", "-pix_fmt", "bgr0", "-r", "30", str(clip)], check=True)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    bad = sum(not np.array_equal(np.frombuffer(raw[i * W * H * 3:(i + 1) * W * H * 3], np.uint8).reshape(H, W, 3),
                                 np.asarray(Image.open(OUT / f"f{a + i:04d}.png").convert("RGB"))) for i in range(n))
    print(f"{clip.name}: {n} frames (want {b - a}), not bit-identical to PNG: {bad}")


def tile(src, f, w, crop=None):
    im = Image.open(src / f"f{f:04d}.png").convert("RGB")
    if crop:
        im = im.crop(crop)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    ImageDraw.Draw(im).text((4, 4), str(f), fill=(255, 0, 0))
    return im


rows = []
STEP = {"cab": 3, "air": 1, "flare": 1, "m55": 1, "trunk": 1}
for name, a, b in RANGES:
    fr = list(range(a - 1, b + 1, 1))[::STEP[name]] if STEP[name] > 1 else list(range(a - 1, b + 1))
    fr = fr[:22]
    for src in (M, OUT):
        row = [tile(src if a <= f < b else M, f, 110) for f in fr]
        rows.append((f"{name} {'before (r14m)' if src == M else 'after'}", row))
CROPS = [("cab mouth", OUT, [608, 614, 617, 624, 631, 635, 637, 640], (480, 700, 800, 940)),
         ("cab hand", OUT, [606, 609, 611, 613, 616, 619], (0, 350, 480, 1050)),
         ("air head", OUT, [918, 919, 921, 923, 925, 927], (80, 330, 500, 830)),
         ("m55 hand+face", OUT, [1506, 1507, 1509, 1511, 1512], (250, 300, 1080, 1400))]
crow = []
for label, src, frs, box in CROPS:
    crow.append((label + " (full size)", [tile(src, f, box[2] - box[0], box) for f in frs]))
Wt = max(sum(t.width for t in r) for _, r in rows + crow)
Ht = sum(max(t.height for t in r) + 18 for _, r in rows + crow)
S = Image.new("RGB", (Wt, Ht), "white")
y = 0
d = ImageDraw.Draw(S)
for label, r in rows + crow:
    d.text((4, y + 3), label, fill=(0, 0, 0))
    y += 18
    x = 0
    for t in r:
        S.paste(t, (x, y))
        x += t.width
    y += max(t.height for t in r)
S.save(PK / "before-after.png", optimize=True)
print("before-after.png", S.size)
