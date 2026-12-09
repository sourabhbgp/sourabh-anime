#!/usr/bin/env python3
"""Put the NEW her (from a composited key) into an old drawing of the same locked camera, keeping HIS changed pixels.
usage: lock.py old_drawing.png old_key.png new_key.png her_mask.png out.png [--thr 14] [--grow 4]
  his = pixels where old_drawing differs from old_key (his move), grown; out = old_drawing, with new_key inside
  her_mask minus his. Prints his pixel count and the pixels changed outside her_mask (must be 0)."""
import argparse, cv2, numpy as np
ap = argparse.ArgumentParser()
for x in ("drw", "okey", "nkey", "hm", "out"): ap.add_argument(x)
ap.add_argument("--zone"); ap.add_argument("--thr", type=float, default=14); ap.add_argument("--grow", type=int, default=4)
a = ap.parse_args()
D, O, N = (cv2.imread(p).astype(np.float32) for p in (a.drw, a.okey, a.nkey))
hm = cv2.imread(a.hm, 0).astype(np.float32) / 255
d = cv2.GaussianBlur(np.abs(D - O).mean(2), (0, 0), 1.2) > a.thr
d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(d)
his = np.zeros(d.shape, np.uint8)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] >= 60:
        his[lab == i] = 1
his = cv2.morphologyEx(his, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
if a.zone:
    his &= (cv2.imread(a.zone, 0) > 127).astype(np.uint8)
his = cv2.dilate(his, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * a.grow + 1,) * 2)).astype(np.float32)
his = cv2.GaussianBlur(his, (0, 0), 1.5)
m = hm * (1 - his)
out = D * (1 - m[..., None]) + N * m[..., None]
cv2.imwrite(a.out, np.clip(out + .5, 0, 255).astype(np.uint8))
cv2.imwrite(a.out.replace(".png", "-his.png"), (his * 255).astype(np.uint8))
o = np.clip(out + .5, 0, 255).astype(np.int16)
print(a.out, "his px", int((his > .5).sum()), "changed outside her mask:", int(((np.abs(o - D.astype(np.int16)).max(2) > 1) & (hm < 1e-3)).sum()))
