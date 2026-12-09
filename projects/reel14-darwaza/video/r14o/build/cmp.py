"""compare rendered frames (r dir, f%04d by r14m/key number) vs decoded r14n (n dir, n%04d), with offset off (n = r - off).
Rendered frames go through the clips' path (rgb24 -> yuv420p -> rgb24, ffmpeg default swscale) first.
usage: cmp.py <rdir> <ndir> <off> [--raw]"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
rd, nd_, off = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3])
FB = 1080 * 1920 * 3
def rt(a):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-i", "-",
                        "-pix_fmt", "yuv420p", "-f", "rawvideo", "-", ], input=a.tobytes(), capture_output=True).stdout
    q = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "1080x1920", "-i", "-",
                        "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], input=p, capture_output=True).stdout
    return np.frombuffer(q, np.uint8).reshape(1920, 1080, 3)
res = []
for r in sorted(rd.glob("f*.png")):
    f = int(r.stem[1:]); n = nd_ / f"n{f - off:04d}.png"
    if not n.exists(): continue
    a = np.asarray(Image.open(r).convert("RGB"))
    if "--raw" not in sys.argv: a = rt(a)
    b = np.asarray(Image.open(n).convert("RGB"))
    d = np.abs(a.astype(np.int16) - b.astype(np.int16))
    res.append((f, f - off, round(float(d.mean()), 2), round(float((d.max(2) > 40).mean() * 100), 3)))
for x in res: print(*x)
m = [x[2] for x in res]
print("N", len(res), "mean of means", round(np.mean(m), 2), "max mean", max(m), "max %>40", max(x[3] for x in res))
