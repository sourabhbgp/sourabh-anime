"""Register redrawn panels onto one reference with a whole-frame scale + shift (no part warps), so the room does
not jump on a hard cut between drawings of the same camera. N1, N1b, N3 -> N2 (door masked out); S2 -> S1 (phone
masked out); M2, M3 -> M1 (Beta masked out). Brute force over scale, phase correlation for the shift, on gradient images at 1/4 size.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/register_v11.py
Writes hook-test/v11/register.json: {name: [scale, tx, ty]} mapping panel px -> reference panel px about the centre.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

H = Path(__file__).resolve().parent
ART = H.parents[1] / "media/art/hook11"
Q = 4
CURVE = []
W0, H0 = 1440, 2160  # common crop of every panel


def grad(name):
    """the panel cropped (or edge-padded) to 1440 x 2160 like render_v11.load, at 1/4 size"""
    a = np.asarray(Image.open(ART / f"{name}-hd.png").convert("L")).astype(np.float32)
    if a.shape[0] < H0:
        a = np.concatenate([a, np.repeat(a[-1:], H0 - a.shape[0], 0)], 0)
    a = a[:H0]
    return np.asarray(Image.fromarray(a, "F").resize((W0 // Q, H0 // Q), Image.BILINEAR)).astype(float)


def edges(a):
    gx = np.zeros_like(a); gy = np.zeros_like(a)
    gx[:, 1:-1] = a[:, 2:] - a[:, :-2]
    gy[1:-1] = a[2:] - a[:-2]
    e = np.hypot(gx, gy)
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(e, 2.0)


def warp(a, s, out_shape):
    """scale a about its centre by s (no shift) into out_shape"""
    im = Image.fromarray(a.astype(np.float32), "F")
    cx, cy = a.shape[1] / 2, a.shape[0] / 2
    ox, oy = out_shape[1] / 2, out_shape[0] / 2
    return np.asarray(im.transform((out_shape[1], out_shape[0]), Image.AFFINE,
                                   (1 / s, 0, cx - ox / s, 0, 1 / s, cy - oy / s), resample=Image.BILINEAR))


def register(name, ref, mask_box):
    R = edges(grad(ref))
    M = np.ones_like(R)
    h, w = R.shape
    x0, y0, x1, y1 = mask_box
    M[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 0
    M[:8] = M[-8:] = 0; M[:, :8] = M[:, -8:] = 0
    A = edges(grad(name))
    CURVE.clear()
    best = None
    m = M.astype(bool)
    r = R[m] - R[m].mean()
    rn = np.sqrt((r ** 2).sum())
    for s in np.arange(0.96, 1.1001, 0.004):
        B = warp(A, s, R.shape)
        for y in range(-12, 13):
            for x in range(-12, 13):
                Bs = np.roll(np.roll(B, y, 0), x, 1)[m]
                bb = Bs - Bs.mean()
                c = float((r * bb).sum() / (rn * np.sqrt((bb ** 2).sum()) + 1e-9))
                if best is None or c > best[0]:
                    best = (c, s, x * Q, y * Q)
        CURVE.append((round(float(s), 3), round(best[0], 3)))
    c0 = np.corrcoef((R * M).ravel(), (warp(A, 1.0, R.shape) * M).ravel())[0, 1]
    print(f"{name} -> {ref}: corr {best[0]:.3f} (unregistered {c0:.3f}) scale {best[1]:.3f} shift ({best[2]:+.0f}, {best[3]:+.0f}) px")
    print('   ', CURVE[::5])
    if best[0] <= c0:  # no better than as drawn: keep it as drawn
        return [1.0, 0.0, 0.0]
    return [float(best[1]), float(best[2]), float(best[3])]


if __name__ == "__main__":
    door = (0.45, 0.15, 0.95, 0.75)    # the door leaf and the opening (it changes between states)
    phone = (0.5, 0.15, 1.0, 0.7)      # the phone and its glow
    out = {"N2": [1.0, 0.0, 0.0], "S1": [1.0, 0.0, 0.0]}
    for n in ("N1", "N1b", "N3"):
        out[n] = register(n, "N2", door)
    out["S2"] = register("S2", "S1", phone)
    # v11.1: the morning drawings (one camera) onto M1, Beta masked out
    beta = (0.08, 0.2, 0.62, 0.85)
    out["M1"] = [1.0, 0.0, 0.0]
    for n in ("M2", "M3"):
        out[n] = register(n, "M1", beta)
    (H / "register.json").write_text(json.dumps(out, indent=1))
