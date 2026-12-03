#!/usr/bin/env python3
"""VISUAL #3 / TECH #3 fix: register the deep wide (63, S6-02b) on the two-shot (62, S6-02a) at the dissolve, so the
two boys and the two bullies land on themselves (no double heads). Finds the zoom and the framing of the 63 plate
whose view matches 62's last view best (gradient correlation of the pair region, coarse to fine), and checks each
head separately (residual offset in output px). Writes fit63.json; build.py starts 63's pull back from it.
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/fit63.py"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy.signal import fftconvolve

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import build as B  # noqa: E402

T_JOIN = 44.7
ROI = (0.08, 0.30, 0.92, 0.80)          # the pair and their desks in the 62 frame (fractions)
Q = 8                                    # coarse search at an eighth of the output size


def grad(a):
    a = ndi.gaussian_filter(a, 1.0)
    return np.hypot(ndi.sobel(a, 0), ndi.sobel(a, 1))


def grey(im, size=None):
    if size:
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im.convert("L"), np.float32)


def match(tpl, img):
    """normalised cross correlation of tpl over img (valid positions): best score and its top-left"""
    t = tpl - tpl.mean()
    tn = np.sqrt((t ** 2).sum())
    num = fftconvolve(img, t[::-1, ::-1], mode="valid")
    ones = np.ones_like(t)
    s1 = fftconvolve(img, ones, mode="valid")
    s2 = fftconvolve(img ** 2, ones, mode="valid")
    var = np.maximum(s2 - s1 ** 2 / t.size, 1e-6)
    ncc = num / (np.sqrt(var) * tn)
    i = np.unravel_index(np.argmax(ncc), ncc.shape)
    return float(ncc[i]), i


def main():
    B.prep()
    s62 = next(s for s in B.SHOTS if s["id"] == "62")
    s63 = next(s for s in B.SHOTS if s["id"] == "63")
    z62, fx62, fy62 = B.camera("62", s62, T_JOIN)
    A = B.view(B.base(s62, T_JOIN), z62, fx62, fy62)              # 62 as it shows at the join (no overlays)
    P = B.base(s63, T_JOIN)                                       # the 63 plate (HD)
    iw, ih = P.size
    W, H = B.W // Q, B.H // Q
    ga = grad(grey(A, (W, H)))
    x0, y0, x1, y1 = int(ROI[0] * W), int(ROI[1] * H), int(ROI[2] * W), int(ROI[3] * H)
    tpl = ga[y0:y1, x0:x1]
    # coarse: one zoom for the whole pair region (eighth size, 0.1 steps)
    best = None
    for z in np.arange(1.6, 3.6, 0.1):
        s = W * z / iw
        gp = grad(grey(P, (max(1, round(iw * s)), max(1, round(ih * s)))))
        sc, (oy, ox) = match(tpl, gp)
        if best is None or sc > best[0]:
            best = (sc, z, s, ox - x0, oy - y0)
    sc, z, s, ox, oy = best
    # fine: each head on its own (half size, local window), then the zoom and framing that put BOTH heads on
    # themselves (scale from their spacing, centred between them): no single zoom fits both when the two drawings
    # space the pair differently, so the residual is split evenly between the two heads
    R = 2
    gA = grad(grey(A, (B.W // R, B.H // R)))
    for _ in range(2):
        k = B.W * z / iw / R                                      # plate px -> half-size output px
        gp = grad(grey(P, (round(iw * k), round(ih * k))))
        xv, yv = ox * Q / R, oy * Q / R                           # the view's top-left in this scaled plate
        pa, pb = {}, {}
        for name, (cx, cy) in HEADS.items():
            X, Y = int(cx * B.W / R), int(cy * B.H / R)
            h = 55
            t = gA[Y - h:Y + h, X - h:X + h]
            X2, Y2 = int(X + xv), int(Y + yv)
            m = 50
            win = gp[max(0, Y2 - h - m):Y2 + h + m, max(0, X2 - h - m):X2 + h + m]
            sc3, (dy, dx) = match(t, win)
            pa[name] = np.array([X, Y], float) * R                       # output px (62 frame)
            pb[name] = (np.array([max(0, X2 - h - m) + dx + h, max(0, Y2 - h - m) + dy + h], float)) / k   # plate px
        da = np.linalg.norm(pa["boy"] - pa["bully"])
        db = np.linalg.norm(pb["boy"] - pb["bully"])
        kk = da / db                                              # output px per plate px
        z = kk * iw / B.W
        ma, mb = (pa["boy"] + pa["bully"]) / 2, (pb["boy"] + pb["bully"]) / 2
        xp, yp = mb[0] - ma[0] / kk, mb[1] - ma[1] / kk           # plate top-left of the view
        s = B.W * z / iw / Q
        ox, oy = xp * s, yp * s
    cw, ch = iw / z, ih / z
    fx, fy = (xp + cw / 2) / iw, (yp + ch / 2) / ih
    Bv = B.view(P, z, fx, fy)
    heads = {}
    gb, gA1 = grad(grey(Bv)), grad(grey(A))
    for name, (cx, cy) in HEADS.items():
        X, Y = int(cx * B.W), int(cy * B.H)
        t = gA1[Y - 90:Y + 90, X - 90:X + 90]
        win = gb[Y - 130:Y + 130, X - 130:X + 130]
        sc3, (dy, dx) = match(t, win)
        heads[name] = dict(dx=int(dx - 40), dy=int(dy - 40), score=round(sc3, 3))
    out = dict(t_join=T_JOIN, z=round(float(z), 3), fx=round(float(fx), 4), fy=round(float(fy), 4),
               spacing_ratio=round(float(db * kk / da), 3), view62=[round(z62, 3), fx62, fy62], heads=heads,
               plate63=str(B.SEQ["63"][0][0] if "63" in B.SEQ else B.PLATE_HD[s63["plates"][0]]))
    json.dump(out, open(HERE / "fit63.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
    # check image: 62 | 63 fitted | 50 % blend (what the dissolve's middle frame shows)
    mix = Image.blend(A, Bv, 0.5)
    sheet = Image.new("RGB", (B.W * 3 // 2, B.H // 2))
    for k, im in enumerate((A, Bv, mix)):
        sheet.paste(im.resize((B.W // 2, B.H // 2)), (k * B.W // 2, 0))
    d = ImageDraw.Draw(sheet)
    for k in range(3):
        for name, (cx, cy) in HEADS.items():
            X, Y = k * B.W // 2 + cx * B.W / 2, cy * B.H / 2
            d.ellipse((X - 4, Y - 4, X + 4, Y + 4), outline=(255, 0, 255))
    sheet.save(HERE / "out/chk-fit63.jpg", quality=88)


# the two heads' centres in the 62 frame (fractions of the output); measured on the current 62 view
HEADS = {"boy": (0.278, 0.427), "bully": (0.731, 0.432)}

if __name__ == "__main__":
    main()
