#!/usr/bin/env python3
"""s5 checks: step 0 (plain render vs r14l), every-frame sheets at 360 px, the mouth strip, before-after.png.
Usage: check_s5.py <r14l frames dir> <new dir> <plain dir> <out dir>"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

old, new, plain, out = (Path(a) for a in sys.argv[1:5])
out.mkdir(parents=True, exist_ok=True)
FR = range(1138, 1364)
ld = lambda d, f: Image.open(d / f"f{f:04d}.png").convert("RGB")

# step 0
rows, worst = [], (0, 0)
for f in FR:
    a, b = np.asarray(ld(old, f), np.float32), np.asarray(ld(plain, f), np.float32)
    d = np.abs(a - b).mean(2)
    m, p99 = float(d.mean()), float(np.percentile(d, 99.9))
    rows.append((f, m, p99))
    worst = max(worst, (m, f))
ms = [r[1] for r in rows]
with open(out / "step0.txt", "w") as fh:
    fh.write(f"plain (chain + match grade) vs r14l, frames 1138-1363: mean abs diff mean {np.mean(ms):.2f}, "
             f"max {worst[0]:.2f} at {worst[1]}, p99.9 max {max(r[2] for r in rows):.1f}\n")
    for f, m, p in rows:
        fh.write(f"{f} {m:.2f} {p:.1f}\n")
print(open(out / "step0.txt").readline())

# every frame at 360 px (sheets of 30) + full-size face/hand crops are looked at separately
W, H = 360, 640
for s0 in range(1138, 1364, 30):
    fs = list(range(s0, min(s0 + 30, 1364)))
    sh = Image.new("RGB", (10 * W, 3 * (H + 16)), "white")
    d = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        x, y = (i % 10) * W, (i // 10) * (H + 16)
        sh.paste(ld(new, f).resize((W, H)), (x, y + 16))
        d.text((x + 3, y + 2), str(f), fill="black")
    sh.save(out / f"every-{s0}.png")

# mouth strip (close shot, every frame, full size crop)
fs = list(range(1236, 1352))
cw, ch = 240, 180
sh = Image.new("RGB", (20 * cw, ((len(fs) + 19) // 20) * (ch + 14)), "white")
d = ImageDraw.Draw(sh)
for i, f in enumerate(fs):
    x, y = (i % 20) * cw, (i // 20) * (ch + 14)
    sh.paste(ld(new, f).crop((280, 640, 520, 820)), (x, y + 14))
    d.text((x + 3, y + 1), str(f), fill="black")
sh.save(out / "mouths.png")

# before-after: changed ranges, every 4th frame, before top / after bottom (half size), then full-size crops
fs = list(range(1138, 1364, 6))
w2, h2 = 180, 320
ba = Image.new("RGB", (len(fs) * w2 // 2 + 10, 4 * (h2 + 16)), "white")
d = ImageDraw.Draw(ba)
half = (len(fs) + 1) // 2
for i, f in enumerate(fs):
    r = 0 if i < half else 2
    x = (i % half) * w2
    ba.paste(ld(old, f).resize((w2, h2)), (x, r * (h2 + 16) + 16))
    ba.paste(ld(new, f).resize((w2, h2)), (x, (r + 1) * (h2 + 16) + 16))
    d.text((x + 3, r * (h2 + 16) + 2), f"{f} before", fill="black")
    d.text((x + 3, (r + 1) * (h2 + 16) + 2), f"{f} after", fill="black")
crops = [(1345, (340, 420, 900, 1320)), (1347, (340, 420, 900, 1320)), (1349, (340, 420, 900, 1320)),
         (1351, (340, 420, 900, 1320)), (1253, (200, 430, 640, 870)), (1265, (200, 430, 640, 870)),
         (1289, (200, 430, 640, 870)), (1355, (200, 430, 640, 870)), (1160, (320, 470, 620, 770)),
         (1215, (320, 470, 620, 770)), (1190, (0, 1180, 420, 1600)), (1210, (840, 260, 1080, 780)),
         (1219, (840, 260, 1080, 780)), (1236, (830, 230, 1080, 830)), (1336, (830, 230, 1080, 830)),
         (1350, (830, 230, 1080, 830))]
cs = [(f, ld(new, f).crop(b)) for f, b in crops]
cs = [(f, c.resize((int(c.size[0] * 600 / c.size[1]), 600))) for f, c in cs]
tw = sum(c.size[0] + 6 for _, c in cs)
rowsplit, acc, line = [], [], 0
for f, c in cs:
    if line + c.size[0] > ba.size[0] and acc:
        rowsplit.append(acc); acc, line = [], 0
    acc.append((f, c)); line += c.size[0] + 6
rowsplit.append(acc)
full = Image.new("RGB", (max(ba.size[0], 10), ba.size[1] + len(rowsplit) * 620), "white")
full.paste(ba, (0, 0))
d = ImageDraw.Draw(full)
y = ba.size[1]
for r in rowsplit:
    x = 0
    for f, c in r:
        full.paste(c, (x, y + 18)); d.text((x + 3, y + 3), f"{f} full size", fill="black"); x += c.size[0] + 6
    y += 620
full.save(out / "before-after.png")
print("sheets in", out)
