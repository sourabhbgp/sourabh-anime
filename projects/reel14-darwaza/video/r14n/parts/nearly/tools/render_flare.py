#!/usr/bin/env python3
"""r14n nearly, S6: the 48 > 55 age flare (r14m 1101/1102) swaps the drawing at about 50 % wash, so the head, braid,
window and chair jump through the haze. Fix (light only, no drawing touched): the flare's own warm white is pushed to
about 88 % for the two swap frames, eased in over 6 frames and out over 7, on r14m's own decoded frames (the flare is
already in them; this only lifts it). Both drawings and the frame count stay as built.
Usage (repo root): .venv-parler/bin/python .../tools/render_flare.py <r14m frames dir> <outdir>"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
WHITE = np.array([255, 249, 238], np.float32)          # the flare's own warm white (its brightest haze)
W = {1095: .03, 1096: .08, 1097: .17, 1098: .31, 1099: .50, 1100: .70, 1101: .88, 1102: .88, 1103: .72, 1104: .54,
     1105: .37, 1106: .23, 1107: .13, 1108: .06, 1109: .02}
for f, w in W.items():
    a = np.asarray(Image.open(src / f"f{f:04d}.png").convert("RGB"), np.float32)
    b = a + (WHITE - a) * w
    Image.fromarray(np.clip(b + 0.5, 0, 255).astype(np.uint8)).save(out / f"f{f:04d}.png")
    print(f, w, round(float(a.mean()), 1), ">", round(float(b.mean()), 1))
