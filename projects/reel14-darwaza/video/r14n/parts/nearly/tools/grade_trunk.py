#!/usr/bin/env python3
"""r14n nearly, S5: match the dip frames to r14m (step 0 offsets): the face side to r14m 1945 (the dissolve's first
frame, ~pure face), the trunk side to r14m 1966-1975 (pure LIFT, as built). Per-channel affine a*x + b*level.
Usage: grade_trunk.py <work dir>"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

W = Path(sys.argv[1])
rd = lambda p: np.asarray(Image.open(p).convert("RGB"), np.float64)


def fit(pairs):
    g = []
    for c in range(3):
        x = np.concatenate([a[::5, ::5, c].ravel() for a, b in pairs])
        y = np.concatenate([b[::5, ::5, c].ravel() for a, b in pairs])
        s, t = np.polyfit(x, y, 1)
        g.append((float(s), float(t)))
    return g


face = fit([(rd(W / "s0trunk/f1945.png"), rd(W / "m/f1945.png"))])
trunk = fit([(rd(W / f"s0trunk/f{f}.png"), rd(W / f"m/f{f}.png")) for f in range(1966, 1976)])
json.dump(dict(face=face, trunk=trunk), open(W / "grade-trunk.json", "w"), indent=1)
FLOOR = 0.035
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1.0, max(0.0, u)))
for j in range(21):
    f = 1945 + j
    lev = (1.0 - (1 - FLOOR) * sm((j + 1) / 10)) if j < 10 else FLOOR if j == 10 else FLOOR + (1 - FLOOR) * sm((j - 10) / 10)
    g = face if j <= 10 else trunk
    a = rd(W / f"trunk/f{f}.png")
    b = np.stack([a[..., c] * g[c][0] + g[c][1] * lev for c in range(3)], 2)
    Image.fromarray(np.clip(b + 0.5, 0, 255).astype(np.uint8)).save(W / f"out/f{f}.png")
    print(f, "face" if j <= 10 else "trunk", round(lev, 3), round(float(b.mean()), 1))
print("grade", json.dumps(dict(face=face, trunk=trunk)))
