"""Glasses sprites for H-03 (run: ./py prep_glasses.py).
The gold wire is keyed by colour (saturated or bright AND different from the empty floor); each lens is the closed
rim filled, carried at low alpha (glass). Motion arcs and the drawn floor reflection are left out: the reflection is
made in build_step2.py by mirroring the sprite about its contact line (it then follows a bounce correctly).
Writes work/gA.png, work/gB.png (RGBA, plate px) and work/glasses.json (box, centre, contact y = lowest wire row)."""
import json
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
SZ = (941, 1672)
L = lambda p: np.asarray(Image.open(p).convert("RGB").resize(SZ, Image.LANCZOS), np.uint8)
F = "../../board/frames/"
cfg = {"A": (F + "H-03a.png", "fall/r/empty-a.png", (85, 935, 850, 1300)),
       "B": (F + "H-03b.png", "fall/r/empty-b.png", (25, 1025, 745, 1392))}
info = {}
for tag, (dp, ep, (x0, y0, x1, y1)) in cfg.items():
    D, E = L(dp), L(ep)
    hsv = cv2.cvtColor(D, cv2.COLOR_RGB2HSV).astype(np.float32)
    d = np.abs(D.astype(np.float32) - E).max(2)
    wire = (d > 25) & ((hsv[..., 1] > 145) | (hsv[..., 2] > 200))
    box = np.zeros(wire.shape, bool)
    box[y0:y1, x0:x1] = True
    wire = (wire & box).astype(np.uint8)
    wire = cv2.morphologyEx(wire, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(wire)
    keep = np.zeros_like(wire)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= 80:
            keep[lab == i] = 1
    closed = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    filled = ndi.binary_fill_holes(closed).astype(np.uint8)
    lens = (filled & (1 - closed)).astype(np.float32)
    # keep only big holes (the two lenses), not gaps between temple and rim
    n, lab, st, _ = cv2.connectedComponentsWithStats(lens.astype(np.uint8))
    lk = np.zeros_like(lens)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= 2500:
            lk[lab == i] = 1
    wa = cv2.GaussianBlur(cv2.dilate(keep.astype(np.float32), np.ones((3, 3), np.uint8)), (0, 0), 0.8)
    la = cv2.GaussianBlur(lk, (0, 0), 1.0) * 0.28
    a = np.maximum(wa, la)
    Image.fromarray(np.dstack([D, np.clip(a * 255, 0, 255)]).astype(np.uint8), "RGBA").save(f"work/g{tag}.png")
    ys, xs = np.nonzero(keep)
    info[tag] = {"box": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                 "centre": [float(xs.mean()), float(ys.mean())], "contact": int(ys.max()),
                 "lens_px": int(lk.sum())}
    print(tag, info[tag])
json.dump(info, open("work/glasses.json", "w"), indent=1)
