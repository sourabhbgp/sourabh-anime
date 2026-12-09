import numpy as np, sys
from PIL import Image
from pathlib import Path
W = Path("work"); res = []
for x in range(2343, 2857):
    a = np.asarray(Image.open(W/f"s0/f{x:04d}.png").convert("RGB"), np.float32)
    b = np.asarray(Image.open(W/f"m/f{x-12:04d}.png").convert("RGB"), np.float32)
    d = a - b
    res.append((x, abs(d).mean(), d.mean()))
r = np.array(res)
print("frames", len(r), "mean abs: mean %.2f max %.2f (at r14l %d); mean signed %.2f" % (r[:,1].mean(), r[:,1].max(), r[r[:,1].argmax(),0], r[:,2].mean()))
for lo, hi in [(2343,2418),(2418,2641),(2641,2857)]:
    s = r[(r[:,0]>=lo)&(r[:,0]<hi)]; print(lo, hi, "mean %.2f max %.2f" % (s[:,1].mean(), s[:,1].max()))
