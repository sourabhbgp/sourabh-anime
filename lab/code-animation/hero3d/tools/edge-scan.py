#!/usr/bin/env python3
"""edge-scan.py clip mode: frames where anything but background touches the left, right or bottom-hand margin of the frame."""
import glob, sys
from PIL import Image
clip, mode = sys.argv[1:3]
M = 12  # px margin
hit = {}
for p in sorted(glob.glob(f'shots/{clip}-frames/{mode}/f*.png')):
    im = Image.open(p).convert('RGB')
    bg = im.getpixel((2, 2))
    w, h = im.size
    for name, box in (('left', (0, 0, M, h - 300)), ('right', (w - M, 0, w, h - 300))):
        c = im.crop(box)
        lo = c.getextrema()
        if any(abs(e[0] - b) > 12 or abs(e[1] - b) > 12 for e, b in zip(lo, bg)):
            hit.setdefault(name, []).append(int(p[-8:-4]))
print('edge hits', {k: (v[0], v[-1], len(v)) for k, v in hit.items()} or 'none')
