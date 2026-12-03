import sys; sys.path.insert(0,'.')
from s42 import *
for n in ("a0", "i1", "i2"):
    Image.fromarray(np.clip(D[n] + .5, 0, 255).astype(np.uint8)).crop((0, 0, 941, 1000)).save(WB / f"chk/z42-{n}.png")
