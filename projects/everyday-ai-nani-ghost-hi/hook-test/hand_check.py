"""Measure the hands frame by frame across the F2 (hands) to F3 (head) burst, straight from the renderer:
the bangle row (lowest row of red bangle pixels) and the palm width (widest bright row below it), each hand.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/hand_check.py
Pass: at the F2 to F3 cut the bangle row moves under 20 px and the palm width changes under 5%.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cues  # noqa: E402
import render_hook as R  # noqa: E402

c = cues.timeline()[0][0]["cues"]
f0 = round(c["F2"] * R.FPS)
for f in range(f0, f0 + 9):
    img = R.compose_hook(c, f / R.FPS, f)
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    L = img.mean(2)
    out = []
    for x0, x1 in ((0, 540), (540, 1080)):
        red = (r[:, x0:x1] - np.maximum(g[:, x0:x1], b[:, x0:x1]) > 12) & (r[:, x0:x1] > 45)
        rows = np.where(red.sum(1) > 6)[0]
        rows = rows[rows > 900]
        bang = int(rows.max()) if len(rows) else -1
        hand = (L[:, x0:x1] > 60) & (L[:, x0:x1] < 185)  # skin, not the white post icons and text
        widths = [int(hand[y].sum()) for y in range(bang + 20, min(bang + 260, 1920))] if bang > 0 else [0]
        out.append((bang, max(widths)))
    tag = "F3" if f / R.FPS >= c["F3"] - 1e-6 else "F2"
    print(f, tag, "bangle bottom y, palm width (left, right):", out)
