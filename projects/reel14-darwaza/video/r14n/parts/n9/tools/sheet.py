#!/usr/bin/env python3
"""sheet.py <dir> <a> <b> <step> <out> [cols] [width]: contact sheet of f<n>.jpg|png with frame labels"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
d, a, b, st, out = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 10
W = int(sys.argv[7]) if len(sys.argv) > 7 else 160
fs = []
for n in range(a, b, st):
    p = next((d / f"f{n:04d}{e}" for e in (".jpg", ".png") if (d / f"f{n:04d}{e}").exists()), None)
    if p: fs.append((n, p))
H = int(W * 16 / 9)
rows = (len(fs) + cols - 1) // cols
S = Image.new("RGB", (cols * W, rows * (H + 14)), "white")
dr = ImageDraw.Draw(S)
for i, (n, p) in enumerate(fs):
    im = Image.open(p).convert("RGB").resize((W, H))
    x, y = (i % cols) * W, (i // cols) * (H + 14)
    S.paste(im, (x, y + 14)); dr.text((x + 2, y + 1), str(n), fill="black")
S.save(out, quality=88)
print(out, len(fs))
