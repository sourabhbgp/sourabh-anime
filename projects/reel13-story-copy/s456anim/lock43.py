#!/usr/bin/env python3
"""Shot 43 fix (VISUAL #4): the bully's box stays where it is. In the drawn sit-back the box drifts left (press and
ib1 at x 719, ib2 at 695, B3 and its blink drawings at 672: 24 and 47 px at plate size). This moves the box in ib2
and the B3 family back to the press position (a paste of the press drawing's own box, nothing warped), keeps his
hands and forearm in front of it (their own pixels, cut on the skin and the drawn outline), and fills the strip the
box left with his shirt (mirrored from the shirt beside it) and the desk (the press drawing's desk).
Writes shots/43/<name>-lock.png and out/chk-43lock.jpg (before / after crops).
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/lock43.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = Path(__file__).parent
D = HERE / "shots/43"
BOX = (719, 846, 916, 1016)            # the press box incl. latches and its contact shadow (x0, y0, x1, y1)
SHIRT_Y1, DESK_Y0 = 966, 974           # shirt rows mirror above this; press desk rows from this down


def rgb(n):
    return np.asarray(Image.open(D / f"{n}.png").convert("RGB")).astype(np.float32)


def poly(pts, shape):
    m = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.asarray(m) > 0


def boxcol(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = (r > 150) & (g < 120) & (b < 110) & (r - g > 70)
    yel = (r > 180) & (g > 140) & (b < 80)
    blu = (b > r + 50) & (b > 110)
    return red | yel | blu


def box_mask(a, dx, grow=4):
    """the box drawn in a at press position + dx: box colours in its rectangle, holes filled, outline included"""
    x0, y0, x1, y1 = BOX
    m = np.zeros(a.shape[:2], bool)
    sl = (slice(y0, y1), slice(x0 + dx, x1 + dx))
    m[sl] = boxcol(a[sl])
    m = ndi.binary_closing(m, np.ones((9, 9)), iterations=2)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_dilation(m, iterations=grow)         # the dark outline round it
    return m


def skin(a, region, seeds):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    s = (r > 170) & (g > 105) & (g < 200) & (b > 40) & (b < 150) & (r - b > 80) & region
    lab, _ = ndi.label(s)
    keep = np.isin(lab, [lab[y, x] for x, y in seeds if lab[y, x]])
    keep = ndi.binary_closing(keep, np.ones((7, 7)), iterations=2)
    keep = ndi.binary_fill_holes(keep)
    lum = a.mean(2)
    ring = ndi.binary_dilation(keep, iterations=3) & ~keep & (lum < 120) & ~boxcol(a)   # its drawn outline only
    return (keep | ring) & region


def harmonic(img, hole, it=400):
    out = img.copy()
    out[hole] = out[~hole].mean(0)
    for _ in range(it):
        p = np.pad(out, ((1, 1), (1, 1), (0, 0)), mode="edge")
        avg = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
        out[hole] = avg[hole]
    return out


def arm_mask(a, arm_regions, arm_seeds, force=()):
    arm = np.zeros(a.shape[:2], bool)
    for reg, seeds in zip(arm_regions, arm_seeds):
        arm |= skin(a, poly(reg, a.shape), seeds)
    for f in force:                                        # the watch: its dark pixels inside the polygon
        arm |= ndi.binary_fill_holes(ndi.binary_closing(poly(f, a.shape) & (a.mean(2) < 110), np.ones((5, 5))))
    return arm


def lock(name, dx, arm_regions, arm_seeds, force=(), a=None, out_name=None):
    a = rgb(name) if a is None else a
    press = rgb("43-press-p-o")
    H, W = a.shape[:2]
    old = box_mask(a, dx, 7)
    new = box_mask(press, 0)
    arm = arm_mask(a, arm_regions, arm_seeds, force)
    out = a.copy()
    # the strip the box leaves: shirt mirrored about the old box edge, the press desk below, the rest smoothed
    vac = old & ~new & ~arm
    x_edge = BOX[0] + dx                                   # the old box's left edge
    ys, xs = np.nonzero(vac)
    fill = np.zeros((H, W), bool)
    for y, x in zip(ys, xs):
        if y < SHIRT_Y1 and x < BOX[0]:
            xm = 2 * x_edge - x - 2
            if 0 <= xm < W and not old[y, xm]:
                out[y, x] = a[y, xm]
                continue
        fill[y, x] = True
    if fill.any():
        # the desk under the old box: the press drawing's desk (the same desk) seamlessly cloned in: its own detail
        # plus a smooth correction that matches this drawing's light at the hole's left and bottom edges
        fy, fx = np.nonzero(fill)
        y0, y1, x0, x1 = DESK_Y0 - 8, fy.max() + 8, max(fx.min() - 6, 0), fx.max() + 1
        hole = fill[y0:y1, x0:x1]
        solve = hole | old[y0:y1, x0:x1]                   # the old box area is unknown too (right edge Neumann)
        diff = harmonic(a[y0:y1, x0:x1] - press[y0:y1, x0:x1], solve)
        sub = out[y0:y1, x0:x1]
        sub[hole] = (press[y0:y1, x0:x1] + diff)[hole]
        fill[y0:y1, x0:x1] &= ~hole
        y0, y1 = np.nonzero(fill)[0].min() - 4, np.nonzero(fill)[0].max() + 5
        x0, x1 = np.nonzero(fill)[1].min() - 4, np.nonzero(fill)[1].max() + 5
        x1 = min(x1, BOX[0])                             # never draw from the box side (old box pixels)
        sub = harmonic(out[y0:y1, x0:x1], fill[y0:y1, x0:x1])
        out[y0:y1, x0:x1] = sub
    # the press box (with its contact shadow), soft edged, then his arm back on top
    nm = ndi.gaussian_filter(new.astype(np.float32), 1.0)[..., None]
    out = out * (1 - nm) + press * nm
    am = ndi.gaussian_filter(arm.astype(np.float32), 0.8)[..., None]
    out = out * (1 - am) + a * am
    res = Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))
    res.save(D / (out_name or f"{name.replace('-p-o', '')}-lock.png"))
    return a, out, vac, fill, arm


B3_ARM = [[(815, 892), (941, 872), (941, 1040), (812, 1040)]]
B3_SEEDS = [[(870, 935), (860, 995), (888, 1000), (845, 990)]]
B3_WATCH = [[(864, 942), (916, 948), (914, 990), (862, 982)]]
IB2_ARM = [[(598, 935), (738, 935), (738, 1035), (598, 1035)], [(838, 925), (941, 915), (941, 1040), (836, 1040)]]
IB2_SEEDS = [[(640, 985), (690, 990), (710, 995)], [(870, 995), (890, 1000), (900, 950)]]
IB2_WATCH = [[(878, 936), (925, 940), (924, 972), (876, 968)]]

if __name__ == "__main__":
    tiles = []
    for name, dx, reg, seeds, force in [("43-ib2-p-o", -24, IB2_ARM, IB2_SEEDS, IB2_WATCH),
                                        ("43-B3-p-o", -47, B3_ARM, B3_SEEDS, B3_WATCH),
                                        ("43-B3half-p-o", -47, B3_ARM, B3_SEEDS, B3_WATCH),
                                        ("43-B3closed-p-o", -47, B3_ARM, B3_SEEDS, B3_WATCH)]:
        a, out, vac, fill, arm = lock(name, dx, reg, seeds, force)
        if "half" in name or "closed" in name:
            continue
        for im in (a, out):
            tiles.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).crop((560, 800, 941, 1060)).resize((762, 520)))
        dbg = out.copy()
        dbg[arm] = dbg[arm] * 0.5 + np.array([0, 255, 0]) * 0.5
        dbg[vac] = dbg[vac] * 0.5 + np.array([255, 0, 255]) * 0.5
        tiles.append(Image.fromarray(np.clip(dbg, 0, 255).astype(np.uint8)).crop((560, 800, 941, 1060)).resize((762, 520)))
    press = Image.open(D / "43-press-p-o.png").convert("RGB").crop((560, 800, 941, 1060)).resize((762, 520))
    sheet = Image.new("RGB", (762 * 3, 520 * 3))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % 3) * 762, (i // 3) * 520))
    sheet.paste(press, (0, 1040))
    sheet.save(HERE / "out/chk-43lock.jpg", quality=88)
    print("wrote", [p.name for p in sorted(D.glob("*-lock.png"))])
