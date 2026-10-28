"""Register hook v11.2's same-camera drawings with a whole-frame scale + shift (no part warps): D0, D2, D3 -> D1
(the door slit, the light bar and the feet masked out); P2, P3 -> P1 (his face, the phone and his hand masked out).
D2 came from the fix grid and sits about 4% off D1. Writes register_v112.json.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/register_v112.py
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import panels_v112 as PN  # noqa: E402

Q = 4


def edges(name):
    a = PN.load(name)[:PN.PH, :PN.PW].mean(2)
    a = np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((PN.PW // Q, PN.PH // Q), Image.BILINEAR)).astype(float)
    a = a ** 0.6  # dark panels: lift the shadows so their edges count
    gx = np.zeros_like(a); gy = np.zeros_like(a)
    gx[:, 1:-1] = a[:, 2:] - a[:, :-2]; gy[1:-1] = a[2:] - a[:-2]
    return gaussian_filter(np.hypot(gx, gy), 2.0)


def warp(a, s):
    im = Image.fromarray(a.astype(np.float32), "F")
    cx, cy = a.shape[1] / 2, a.shape[0] / 2
    return np.asarray(im.transform((a.shape[1], a.shape[0]), Image.AFFINE, (1 / s, 0, cx - cx / s, 0, 1 / s, cy - cy / s),
                                   resample=Image.BILINEAR))


def register(name, ref, boxes):
    R, A = edges(ref), edges(name)
    h, w = R.shape
    M = np.ones_like(R, bool)
    for x0, y0, x1, y1 in boxes:
        M[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = False
    M[:6] = M[-6:] = False; M[:, :6] = M[:, -6:] = False
    r = R[M] - R[M].mean(); rn = np.sqrt((r ** 2).sum())

    def corr(B):
        b = B[M] - B[M].mean()
        return float((r * b).sum() / (rn * np.sqrt((b ** 2).sum()) + 1e-9))
    c0 = corr(A)
    best = (c0, 1.0, 0, 0)
    for s in np.arange(0.92, 1.0801, 0.004):
        B = warp(A, s)
        for y in range(-14, 15):
            for x in range(-24, 25):
                c = corr(np.roll(np.roll(B, y, 0), x, 1))
                if c > best[0]:
                    best = (c, s, x * Q, y * Q)
    print(f"{name} -> {ref}: corr {best[0]:.3f} (as drawn {c0:.3f}) scale {best[1]:.3f} shift ({best[2]:+d}, {best[3]:+d}) px")
    return [float(best[1]), float(best[2]), float(best[3])]


if __name__ == "__main__":
    door = [(0.40, 0.25, 0.75, 0.75), (0.25, 0.6, 0.85, 1.0)]  # the door and slit, the light bar on the floor
    face = [(0.0, 0.3, 1.0, 1.0)]  # P: all of his face, the phone, the hand (only the room above them counts)
    out = {"D1": [1.0, 0.0, 0.0], "P1": [1.0, 0.0, 0.0]}
    for n in ("D0", "D2", "D3"):
        out[n] = register(n, "D1", door)
    for n in ("P2", "P3"):
        out[n] = register(n, "P1", face)
    (H / "register_v112.json").write_text(json.dumps(out, indent=1))
