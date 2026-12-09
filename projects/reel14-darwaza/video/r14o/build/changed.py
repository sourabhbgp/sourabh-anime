"""per-frame diff of rendered r14o frames (r14m numbering) vs decoded r14n frames, through the yuv420p path.
usage: changed.py <rdir> <ndir> <a> <b> <off>  -> prints frames with mean diff and % of pixels over 40; spans of change"""
import sys, subprocess, numpy as np
from pathlib import Path
from PIL import Image
rd, nd_, a, b, off = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
def rt(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-i", "-", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], input=x.tobytes(), capture_output=True).stdout
    q = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "1080x1920", "-i", "-", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], input=p, capture_output=True).stdout
    return np.frombuffer(q, np.uint8).reshape(1920, 1080, 3)
ch = []
for f in range(a, b):
    x = rt(np.asarray(Image.open(rd / f"f{f:04d}.png").convert("RGB"))).astype(np.int16)
    y = np.asarray(Image.open(nd_ / f"n{f - off:04d}.png").convert("RGB")).astype(np.int16)
    d = np.abs(x - y); pc = float((d.max(2) > 40).mean() * 100)
    ch.append((f, f - off, round(float(d.mean()), 2), round(pc, 3)))
chg = [c for c in ch if c[3] > 0.01]
print("range r14m", a, b, "r14n", a - off, b - off, "changed", len(chg), "of", len(ch))
if chg: print(" first", chg[0], "last", chg[-1])
same = [c for c in ch if c[3] <= 0.01]
if same: print(" unchanged: worst mean", max(c[2] for c in same))
