"""Fix 2, VISUAL #1: her left hand jumped 380 px from the hip (L1) to the chest (L2) in one frame (S3-06).
Three in-between drawings A, B, C: the L2 forearm and hand (cut out of 06-L2 by its difference to 06-L1) swung out from
behind her saree edge, its pivot sliding up her side, its angle and visible length growing from L1's to L2's. Background
= 06-L1 with its own low hand replaced by L2's curtain there. Everything outside the arm is 06-L1 (same face, mouth
closed, his eye open and gold), so nothing else changes. Writes shots/06/06-A|B|C-closed-open.png.
Usage: .venv-parler/bin/python projects/reel13-story-copy/s3anim/fix2/reach06.py [sheet.png]"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).parent
SH = HERE.parent / "shots/06"
L1 = np.asarray(Image.open(SH / "06-L1-closed-open.png").convert("RGB"), np.float32)
L2 = np.asarray(Image.open(SH / "06-L2-closed-open.png").convert("RGB"), np.float32)
H, W = L1.shape[:2]
D = np.abs(L1 - L2).max(2)


def comp_mask(box, thr):
    x0, y0, x1, y1 = box
    m = np.zeros((H, W), bool)
    m[y0:y1, x0:x1] = D[y0:y1, x0:x1] > thr
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m)
    if n > 1:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sizes)))
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=3))
    return m


# her saree / braid left edge (measured on 06-L1, pink rule per row): the arm is behind everything right of it
EDGE = [(940, 614), (1000, 594), (1040, 590), (1080, 600), (1120, 612), (1200, 614), (1260, 606), (1300, 598),
        (1340, 592), (1400, 590), (1460, 585)]
ey, ex = zip(*EDGE)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
edge_x = np.interp(yy, ey, ex)
FRONT = np.clip((edge_x + 1.0 - xx) / 2.0, 0, 1)          # 1 where the arm may show (left of her edge), 2 px soft

ARM = comp_mask((290, 950, 616, 1190), 30)                # L2 forearm + hand (+ bangles)
ARM = ndi.binary_dilation(ARM, iterations=2)
ARM_A = ndi.gaussian_filter(ARM.astype(np.float32), 0.8)
HAND1 = ndi.binary_dilation(comp_mask((430, 1285, 625, 1400), 22), iterations=6)
BG = L1.copy()
h1 = ndi.gaussian_filter(HAND1.astype(np.float32), 2)[..., None]
BG = BG * (1 - h1) + L2 * h1                                # L1's low hand gone (L2 has the curtain there)

P1, F1 = np.array([592.0, 1335.0]), np.array([460.0, 1350.0])   # L1: hand emerges at the saree edge, fingertips
P2, F2 = np.array([608.0, 1135.0]), np.array([318.0, 1000.0])   # L2: forearm root at the edge, fingertips
a1 = math.atan2(F1[1] - P1[1], F1[0] - P1[0])
a2 = math.atan2(F2[1] - P2[1], F2[0] - P2[0])
if a2 - a1 > math.pi:
    a2 -= 2 * math.pi
if a1 - a2 > math.pi:
    a2 += 2 * math.pi
d1, d2 = np.linalg.norm(F1 - P1), np.linalg.norm(F2 - P2)
K1 = 125.0 / 188.0
RGBA2 = np.dstack([L2, ARM_A * 255]).astype(np.uint8)


def drawing(f):
    fp, fd, fa = f ** 0.6, f ** 1.5, f ** 0.8           # rises first along her side, then opens toward his face
    k = K1 + (1 - K1) * f ** 0.7                         # L1's hand is foreshortened (tip to bangles 125 px, L2 188)
    py = P1[1] + (P2[1] - P1[1]) * fp
    px = float(np.interp(py, ey, ex)) - 2
    ang = a1 + (a2 - a1) * fa
    dist = d1 + (d2 - d1) * fd
    s = k * d2 - dist                                    # how far the arm is still inside her body (slides out)
    rot = ang - a2
    c, si = math.cos(rot), math.sin(rot)
    u = np.array([math.cos(ang), math.sin(ang)])
    T = np.array([px, py]) - s * u                       # where L2's pivot lands
    # forward: p' = k R (p - P2) + T ; inverse for PIL: p = R^-1 (p' - T) / k + P2
    ia, ib = c / k, si / k
    ic, id_ = -si / k, c / k
    ox = P2[0] - (ia * T[0] + ib * T[1])
    oy = P2[1] - (ic * T[0] + id_ * T[1])
    im = Image.fromarray(RGBA2, "RGBA").transform((W, H), Image.AFFINE, (ia, ib, ox, ic, id_, oy), Image.BICUBIC)
    arm = np.asarray(im, np.float32)
    a = arm[..., 3:4] / 255 * FRONT[..., None]
    out = BG * (1 - a) + arm[..., :3] * a
    tip = T + k * np.array([[c, -si], [si, c]]) @ (F2 - P2)
    return np.uint8(np.clip(out + 0.5, 0, 255)), (px, py, math.degrees(ang), dist, tip)


if __name__ == "__main__":
    outs = []
    for name, f in (("A", 0.22), ("B", 0.52), ("C", 0.80)):
        img, info = drawing(f)
        Image.fromarray(img).save(SH / f"06-{name}-closed-open.png")
        print(name, f, "pivot (%.0f, %.0f) angle %.1f dist %.0f tip" % info[:4], np.round(info[4]))
        outs.append(img)
    if len(sys.argv) > 1:
        seq = [L1.astype(np.uint8)] + outs + [L2.astype(np.uint8)]
        crop = [Image.fromarray(x).crop((250, 900, 750, 1450)) for x in seq]
        sheet = Image.new("RGB", (500 * len(crop), 550))
        for i, c in enumerate(crop):
            sheet.paste(c, (500 * i, 0))
        sheet.save(sys.argv[1])
