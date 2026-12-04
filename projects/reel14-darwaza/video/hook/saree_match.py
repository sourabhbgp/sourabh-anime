#!/usr/bin/env python3
"""Hook v8 (QA v7c #7): H3c's saree is warmer and more saturated than H3a/H3b's. Colour-match the SAREE REGION ONLY of
src7/S1-H3c-hd.png to S1-H3a-hd.png (Lab mean/std transfer on the saree pixels, feathered mask; skin, floor, runner,
slippers and the hall untouched). Writes src7/S1-H3c-cm-hd.png and work/v8/saree-check.png.
Usage: .venv-parler/bin/python saree_match.py"""
from pathlib import Path
import cv2, numpy as np
from scipy import ndimage

HERE = Path(__file__).parent
SRC = HERE / "src7"


def saree_mask(bgr):
    """Pink body and maroon border of the saree: red-pink hue, some saturation, in the upper part, largest blob."""
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
    h, s, v = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    red = ((h >= 335) | (h <= 13)) & (s > 0.22) & (v > 0.22)
    red[int(bgr.shape[0] * 0.62):] = False                  # the hem never reaches below 62 % (floor reflections)
    red = ndimage.binary_opening(red, iterations=2)
    red = ndimage.binary_closing(red, iterations=6)
    lab, n = ndimage.label(red)
    m = lab == (1 + np.argmax(ndimage.sum(red, lab, range(1, n + 1))))
    return ndimage.binary_fill_holes(m)


def main():
    a = cv2.imread(str(SRC / "S1-H3a-hd.png"))
    c = cv2.imread(str(SRC / "S1-H3c-hd.png"))
    ma, mc = saree_mask(a), saree_mask(c)
    la = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(np.float32)
    lc = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32)
    out = lc.copy()
    for ch in range(3):
        ma_, sa = la[..., ch][ma].mean(), la[..., ch][ma].std()
        mc_, sc = lc[..., ch][mc].mean(), lc[..., ch][mc].std()
        k = sa / sc if ch else 1.0                             # lightness: shift the mean only (keep the fold shading)
        out[..., ch] = (lc[..., ch] - mc_) * k + ma_
        print("Lab ch%d  H3a %.1f+-%.1f  H3c %.1f+-%.1f" % (ch, ma_, sa, mc_, sc))
    res = cv2.cvtColor(out.clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    al = cv2.GaussianBlur(ndimage.binary_erosion(mc, iterations=2).astype(np.float32), (0, 0), 2.5)[..., None]
    fin = (res * al + c * (1 - al)).round().astype(np.uint8)
    cv2.imwrite(str(SRC / "S1-H3c-cm-hd.png"), fin)
    lf = cv2.cvtColor(fin, cv2.COLOR_BGR2LAB).astype(np.float32)
    print("after: H3c saree Lab", [round(float(lf[..., ch][mc].mean()), 1) for ch in range(3)])
    (HERE / "work/v8").mkdir(parents=True, exist_ok=True)
    sm = lambda im: cv2.resize(im, (im.shape[1] // 3, im.shape[0] // 3))
    vis = c.copy(); vis[mc] = (vis[mc] * 0.5 + np.array([0, 255, 0]) * 0.5).astype(np.uint8)
    cv2.imwrite(str(HERE / "work/v8/saree-check.png"), np.hstack([sm(a), sm(c), sm(fin), sm(vis)]))


if __name__ == "__main__":
    main()
