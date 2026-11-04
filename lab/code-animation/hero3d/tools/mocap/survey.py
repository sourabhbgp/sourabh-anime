#!/usr/bin/env python3
"""Draws survey.mjs output: one row per clip section. Green = performer's left arm, magenta = right. Dot size grows toward the camera."""
import json, sys
from PIL import Image, ImageDraw
data = json.load(open(sys.argv[1]))
C, COLS = 96, 16
rows = []
for k, v in data.items():
    r = v['rows']
    for a in range(0, len(r), COLS):
        rows.append((k, r[a:a + COLS]))
im = Image.new('RGB', (C * COLS, (C + 2) * len(rows)), (24, 24, 24))
d = ImageDraw.Draw(im)
for y, (k, cells) in enumerate(rows):
    for x, c in enumerate(cells):
        p = c['pts']
        ox, oy, s = x * C + C / 2, y * (C + 2) + C * 0.58, C / 62
        P = lambda i: (ox - p[i][0] * s, oy - p[i][1] * s)  # viewer in front: performer's left is picture right
        P = lambda i: (ox + p[i][0] * s, oy - p[i][1] * s)
        d.line([P(5), P(0)], fill=(230, 230, 230), width=1)
        d.line([P(10), P(11)], fill=(230, 230, 230), width=2)
        d.line([((P(0)[0] + P(5)[0]) / 2, P(0)[1]), P(12)], fill=(120, 120, 120), width=1)
        for base, col in ((0, (90, 240, 90)), (5, (250, 90, 250))):
            d.line([P(base), P(base + 1), P(base + 2), P(base + 3)], fill=col, width=2)
            z = p[base + 2][2]
            r = max(1.5, 3 + z * s * 0.25)
            w = P(base + 2)
            d.ellipse([w[0] - r, w[1] - r, w[0] + r, w[1] + r], outline=col)
        d.text((x * C + 3, y * (C + 2) + 1), f"{k} {c['t']:g}" if x == 0 else f"{c['t']:g}", fill=(255, 220, 90))
im.save(sys.argv[2])
print(sys.argv[2], im.size)
