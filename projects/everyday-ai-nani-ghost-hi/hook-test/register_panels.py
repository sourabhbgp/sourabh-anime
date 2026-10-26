"""Find where the square K/P panels' room sits inside the J room frame (a uniform scale and a shift), by normalized
cross-correlation of the panels' hand-free right part (the median room over K1..K8) against JROOM_FRAME.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/register_panels.py
Prints the scale (panel px -> frame px) and the frame position of the panel's top-left corner.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.signal import fftconvolve

sys.path.insert(0, str(Path(__file__).parent))
import render_hook as R  # noqa: E402

ART = R.P / "media/art/hook"
K = [np.asarray(Image.open(ART / f"K{i}-hd.png").convert("L")).astype(float)[:1440, :1440] for i in range(1, 9)]
XR = 360  # use the panel's right part (no hand, no jamb)
room = np.median(np.stack(K), 0)[:, XR:]
J = R.JROOM_FRAME.mean(2)
q = 4
Jd = J[::q, ::q]
Jd = (Jd - Jd.mean()) / Jd.std()
best = None
for s in np.arange(0.55, 1.3, 0.02):
    w, h = int(room.shape[1] * s / q), int(room.shape[0] * s / q)
    if h > Jd.shape[0] or w > Jd.shape[1]:
        continue
    t = np.asarray(Image.fromarray(room.astype(np.uint8)).resize((w, h))).astype(float)
    t = (t - t.mean()) / t.std()
    num = fftconvolve(Jd, t[::-1, ::-1], mode="valid")
    ones = np.ones_like(t)
    s1 = fftconvolve(Jd, ones, mode="valid")
    s2 = fftconvolve(Jd ** 2, ones, mode="valid")
    var = s2 - s1 ** 2 / t.size
    ncc = num / np.sqrt(np.maximum(var, 1e-6) * t.size)
    y, x = np.unravel_index(ncc.argmax(), ncc.shape)
    if best is None or ncc.max() > best[0]:
        best = (ncc.max(), s, x * q - XR * s, y * q)
print("NCC %.3f  scale %.3f  panel top-left at frame (%.0f, %.0f)" % best)
