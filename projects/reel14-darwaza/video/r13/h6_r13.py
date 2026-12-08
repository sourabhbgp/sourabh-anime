"""Reel 14 Darwaza r13: the S6 echo's boys (art13 #19, S1-H6-i1 / i2): two in-betweens on twos between the laugh
(S1-H6b) and the ready-to-run turn (S1-H6c), r13 frames 2275-2278 (the pop was at 2279; r12 2157). The echo plays the as-built
hook v7c frames, so the drawings are registered to the screen frame by scale search + phase correlation ( the board S1-H6b vs the screen
frame 2278) and only the bodies (every pixel the in-between changes vs S1-H6b) are pasted, gain matched.
Writes work/h6fix-fNNNN.png for splice_r13.py. Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r13/h6_r13.py
"""
import importlib.util, sys
from pathlib import Path
import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("build_r13", HERE / "build_r13.py")
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)

def rgb(p): return np.asarray(Image.open(p).convert("RGB"), np.float32)

key = rgb(PRJ / "board/frames/S1-H6b.png")
scr = B.frame13(2278)
g1 = cv2.cvtColor(np.clip(key, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
g2 = cv2.cvtColor(np.clip(scr, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
best = None                                                    # scale search + phase correlation (shared house)
for z in np.arange(0.96, 1.16, 0.005):
    sc = scr.shape[1] / key.shape[1] * z
    kk = cv2.resize(g1, (int(round(key.shape[1] * sc)), int(round(key.shape[0] * sc))))
    hh_, ww_ = g2.shape
    pad = np.zeros_like(g2); pad[:min(hh_, kk.shape[0]), :min(ww_, kk.shape[1])] = kk[:hh_, :ww_]
    (dx, dy), r = cv2.phaseCorrelate(pad, g2, cv2.createHanningWindow(g2.shape[::-1], cv2.CV_32F))
    if best is None or r > best[0]:
        best = (r, sc, dx, dy)
cc, sc, dx, dy = best
M = np.float32([[sc, 0, dx], [0, sc, dy]])
print("phase corr", round(cc, 3), np.round(M, 4))
Hh, Ww = scr.shape[:2]
for f, aid in ((2275, "S1-H6-i1"), (2276, "S1-H6-i1"), (2277, "S1-H6-i2"), (2278, "S1-H6-i2")):
    art = rgb(B.artpath(aid))
    d = nd.gaussian_filter(np.abs(art - key).mean(2), 2) > 14
    d = nd.binary_closing(d, iterations=4)
    lab, n = nd.label(d)
    sizes = nd.sum(d, lab, range(1, n + 1))
    d = np.isin(lab, 1 + np.where(sizes > 300)[0])
    d = nd.binary_dilation(nd.binary_fill_holes(d), iterations=5)
    m = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 2.5)
    wa = cv2.warpAffine(art, M, (Ww, Hh), flags=cv2.INTER_CUBIC)
    wm = cv2.warpAffine(m, M, (Ww, Hh))[..., None]
    base = B.frame13(f)
    ring = (cv2.dilate((wm[..., 0] > 0.5).astype(np.uint8), np.ones((31, 31))) > 0) & (wm[..., 0] < 0.05)
    g = base[ring].mean(0) / np.maximum(wa[ring].mean(0), 1)
    out = base * (1 - wm) + wa * g * wm
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(HERE / "work" / f"h6fix-f{f:04d}.png")
    print(f, aid, "gain", np.round(g, 3), "mask px", int((wm > 0.5).sum()))
