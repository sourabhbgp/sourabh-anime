#!/usr/bin/env python3
"""Phone-size check: each drawing at full size (face crop) and the whole frame at 1/4 (1080 -> ~270 wide), crop
scaled back up 3x nearest so the eye sees what a phone shows. python phone.py out.png shot img1 img2 ..."""
import sys
from pathlib import Path
from PIL import Image
S3 = Path(__file__).resolve().parents[2]
out, sid, names = sys.argv[1], sys.argv[2], sys.argv[3:]
BOX = {"04": (220, 800, 620, 1120), "05": (100, 680, 420, 960), "06": (150, 650, 450, 950)}[sid]
tiles = []
for n in names:
    p = Path(n) if "/" in n else S3 / "shots" / sid / n
    im = Image.open(p).convert("RGB")
    full = im.crop(BOX); full = full.resize((full.width * 360 // full.height, 360), Image.LANCZOS)
    q = im.resize((im.width // 4, im.height // 4), Image.LANCZOS).crop(tuple(v // 4 for v in BOX))
    q = q.resize((q.width * 3, q.height * 3), Image.NEAREST)
    t = Image.new("RGB", (max(full.width, q.width), 360 + 4 + q.height), "red")
    t.paste(full, (0, 0)); t.paste(q, (0, 364)); tiles.append(t)
W = sum(t.width + 4 for t in tiles); Hh = max(t.height for t in tiles)
c = Image.new("RGB", (W, Hh), "red"); x = 0
for t in tiles:
    c.paste(t, (x, 0)); x += t.width + 4
c.save(out)
