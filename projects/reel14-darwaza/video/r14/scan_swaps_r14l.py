"""r14l: find every mouth (or face) swap in a render and save the swap list.
A swap = a frame whose change from the previous frame is local and much stronger than the push alone (the change
from f-1 to f minus the change from f-2 to f-1). Usage: scan_swaps_r14l.py <mp4> <out.json>"""
import json, subprocess, sys
import numpy as np, scipy.ndimage as nd
mp4, out = sys.argv[1:3]
W, H = 540, 960
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                     stdout=subprocess.PIPE)
prev = prevd = None
f, res = 0, []
while True:
    buf = p.stdout.read(W * H)
    if len(buf) < W * H:
        break
    g = nd.gaussian_filter(np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.float32), 1.0)
    if prev is not None:
        d = np.abs(g - prev)
        glob = float(d.mean())
        if prevd is not None:
            s = d - nd.maximum_filter(prevd, 3)
            m = nd.binary_opening(s > 18, iterations=1)
            n = int(m.sum())
            if 30 < n and glob < 6:                      # local change, not a cut or dissolve
                ys, xs = np.nonzero(m)
                res.append(dict(f=f, n=n, glob=round(glob, 2), bbox=[int(xs.min()) * 2, int(ys.min()) * 2,
                                int(xs.max()) * 2, int(ys.max()) * 2]))
        prevd = d
    prev = g
    f += 1
json.dump(res, open(out, "w"), indent=0)
print(f, "frames,", len(res), "swap frames ->", out)
