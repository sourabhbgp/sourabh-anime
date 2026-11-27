#!/usr/bin/env python3
"""Fix 2 for shot 03 heads: the plate's hair outline stays; only the face interior (brows, glasses, face, chin)
changes. chin-closed = Codex chin-up interior; chin-slight/aa/o = the pre-chin mouths moved with the face (-2,-14);
chin-mid-<m> = the pre-chin face interior moved halfway (-1,-6), the in-between of the lift."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
EP = sys.argv[1]
D = f"{EP}/step2/shots/03/"
L = lambda f: np.asarray(Image.open(D + f + ".png").convert("RGB")).astype(np.float32)
plate = np.asarray(Image.open(f"{EP}/board/frames/S1-03.png").convert("RGB")).astype(np.float32)
H, W = plate.shape[:2]
def pmask(pl, s=3):
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon(pl, fill=255)
    return ndi.gaussian_filter(np.asarray(im).astype(np.float32) / 255, s)[..., None]
poly = [(364,623),(368,608),(393,589),(418,559),(455,550),(518,546),(536,550),(593,565),(611,583),(624,620),(632,664),
        (646,700),(642,740),(616,764),(585,778),(569,790),(550,800),(448,800),(424,770),(406,740),(403,709),(386,684),(374,648)]
FACE = pmask(poly)
fx = [(55,165),(60,140),(100,110),(140,62),(200,48),(300,42),(330,48),(420,72),(450,100),(470,160),(440,250),(330,320),(200,320),(110,260),(70,205)]
FEAT = pmask([(330 + x / 1.6, 520 + y / 1.6) for x, y in fx])


def shift(a, dx, dy):
    yy = np.clip(np.arange(H) - dy, 0, H - 1); xx = np.clip(np.arange(W) - dx, 0, W - 1)
    return a[yy][:, xx]


def save(a, name):
    Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8)).save(D + name + ".png")


base = L("03_head-closed")              # plate hair + pre-chin closed mouth
chin_raw = np.asarray(Image.open(f"{EP}/step2/day-work/03/v1-chin/03_head-chin-closed.png").convert("RGB")).astype(np.float32)     # Codex chin-up head (hair redrawn: only its face interior is used)
chin_closed = base * (1 - FACE) + chin_raw * FACE
save(chin_closed, "03_head-chin-closed")
# mouth masks from the pre-chin set (where each mouth differs from the closed one, or the closed from the plate)
MZ = np.zeros((H, W), bool); MZ[630:720, 430:590] = True
for m in ("slight", "aa", "o"):
    src = L("03_head-" + m)
    diff = (np.abs(src - base).max(2) > 14) | (np.abs(base - plate).max(2) > 14)
    diff = ndi.binary_dilation(diff & MZ, iterations=5)
    # also cover the chin-up head's own closed mouth (at the moved place)
    cm = ndi.binary_dilation(shift((np.abs(chin_raw - base).max(2) > 14) & MZ, 0, 0) & ndi.binary_dilation(shift(diff, -2, -14), iterations=8), iterations=2)
    mk = ndi.gaussian_filter((shift(diff, -2, -14) | cm).astype(np.float32), 2)[..., None]
    out = chin_closed * (1 - mk) + shift(src, -2, -14) * mk
    save(out, "03_head-chin-" + m)
    mid = base * (1 - FEAT) + shift(src, -1, -6) * FEAT
    save(mid, "03_head-chinmid-" + m)
save(base * (1 - FEAT) + shift(base, -1, -6) * FEAT, "03_head-chinmid-closed")
print("ok")
