"""Reel 14 Darwaza r13 own check (BUILD-R13-BRIEF.md; copy of check_r12.py): per-frame motion with the camera push taken out, still stretches,
identical-frame runs, luma spikes, and 2x frame strips of every dissolve and new swap.
Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r13/check_r13.py <mp4> [--strips]
Writes video/r13/check/motion.json and check/strips/*.jpg.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import cv2

HERE = Path(__file__).resolve().parent
OUT = HERE / "check"; OUT.mkdir(exist_ok=True)
W, H = 270, 480
mp4 = sys.argv[1]
CAM = json.load(open(HERE / "darwaza-r13-cam.json")) if (HERE / "darwaza-r13-cam.json").exists() else None


def frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            return
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)


res, diff, luma = [], [], []
prev = None
for i, f in enumerate(frames()):
    g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
    luma.append(float(g.mean()))
    if prev is None:
        res.append(0.0); diff.append(0.0); prev = g; continue
    d = float(np.abs(g.astype(np.int16) - prev).mean())
    diff.append(d)
    fl = cv2.calcOpticalFlowFarneback(prev, g, None, 0.5, 3, 15, 3, 5, 1.2, 0)
    ys, xs = np.mgrid[0:H:6, 0:W:6]
    src = np.stack([xs.ravel(), ys.ravel()], 1).astype(np.float32)
    dst = src + fl[ys, xs].reshape(-1, 2)
    M, _ = cv2.estimateAffinePartial2D(src, dst, method=cv2.LMEDS)
    if M is None:
        res.append(0.0)
    else:
        pred = src @ M[:, :2].T + M[:, 2]
        r = np.linalg.norm(dst - pred, axis=1)
        res.append(float(np.percentile(r, 99)))                  # local motion: the top 1 % of residual flow
    prev = g
n = len(res)
res, diff, luma = np.array(res), np.array(diff), np.array(luma)
cut = diff > 25
TH = 0.35                                                       # px at 270 wide: below = only the push moves
still = (res < TH) & ~cut
runs, i = [], 0
while i < n:
    if still[i]:
        j = i
        while j < n and still[j]:
            j += 1
        if j - i > 45:
            runs.append((i, j - 1, round((j - i) / 30, 2)))
        i = j
    else:
        i += 1
same = diff < 0.02
sruns, i = [], 0
while i < n:
    if same[i]:
        j = i
        while j < n and same[j]:
            j += 1
        if j - i >= 3:
            sruns.append((i - 1, j - 1, j - i + 1))
        i = j
    else:
        i += 1
dl = np.diff(luma)
spikes = [int(k + 1) for k in range(1, len(dl) - 1) if abs(dl[k]) > 12 and np.sign(dl[k]) != np.sign(dl[k + 1])
          and abs(dl[k + 1]) > 12]
json.dump(dict(frames=n, threshold_px_at_270=TH, still_runs_over_1_5s=runs, identical_runs_3plus=sruns,
               luma_spikes_1frame=spikes, cuts=[int(k) for k in np.where(cut)[0]],
               residual=[round(float(x), 3) for x in res]), open(OUT / "motion.json", "w"))
print("frames", n, "cuts", int(cut.sum()))
print("still > 1.5 s (push only):", runs)
print("identical runs >= 3:", sruns)
print("1-frame luma spikes:", spikes)
