#!/usr/bin/env python3
"""Shot 01 v2: the plate's own lid + hands + sleeves (one rigid group, matte from the plate) lifted over the open box.
No redrawn lid: every drawing = base (01-open, box from the clean open plate) + the plate group shifted up by dy,
with a soft lid shadow on the box inside that fades as the lid rises. mask/overlay checks into 01/v2/."""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from pathlib import Path
W = Path(__file__).resolve().parents[1]
V2 = W / "01/v2"; V2.mkdir(exist_ok=True)
L = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
A = L(W.parents[1] / "board/frames/S1-01a.png")
H, Wd = A.shape[:2]

LID = [(150, 425), (165, 404), (200, 396), (790, 394), (822, 408), (846, 470), (890, 700), (911, 800), (913, 850),
       (897, 886), (862, 900), (640, 907), (300, 927), (120, 922), (60, 907), (34, 882), (27, 820), (40, 740),
       (100, 560), (140, 450)]

def group_mask():
    im = Image.new("L", (Wd, H), 0); ImageDraw.Draw(im).polygon(LID, fill=255)
    lid = np.asarray(im) > 0
    a = Image.fromarray(A.astype(np.uint8))
    h = np.asarray(a.convert("HSV")).astype(float)
    Hh, S, Vv = h[..., 0] * 360 / 255, h[..., 1] / 255, h[..., 2] / 255
    skin = (Hh > 12) & (Hh < 40) & (S > 0.2) & (Vv > 0.35)
    sleeve = (A[..., 2] >= A[..., 0] - 6) & (Vv > 0.3) & (S < 0.25)
    zone = np.zeros_like(lid); zone[:800, :215] = True; zone[:780, 735:] = True
    hs = (skin | sleeve) & zone
    hs = ndi.binary_closing(hs, iterations=4)
    hs = ndi.binary_fill_holes(hs)
    hs = ndi.binary_opening(hs, iterations=3)
    lab, n = ndi.label(hs)
    sizes = ndi.sum(hs, lab, range(1, n + 1))
    hs = np.isin(lab, 1 + np.where(sizes > 8000)[0])
    # sleeves reach the top edge: fill the frayed cuffs
    hs = ndi.binary_closing(hs, iterations=6); hs = ndi.binary_fill_holes(hs)
    sl = Image.new("L", (Wd, H), 0); d = ImageDraw.Draw(sl)
    d.polygon([(0, 0), (118, 0), (142, 120), (166, 250), (0, 250)], fill=255)
    d.polygon([(812, 0), (941, 0), (941, 250), (772, 250), (796, 120)], fill=255)
    m = lid | hs | ((np.asarray(sl) > 0) & ((A.mean(2) > 45) | (np.asarray(sl) > 0)))
    m = ndi.binary_dilation(m, iterations=2)
    return m

if __name__ == "__main__":
    m = group_mask()
    np.save(V2 / "group.npy", m)
    ov = A.copy(); ov[m] = ov[m] * 0.5 + np.array([0, 255, 0]) * 0.5
    Image.fromarray(ov.astype(np.uint8)).crop((0, 0, 941, 1150)).save(V2 / "mask-check.png")
    print("group px", int(m.sum()))
