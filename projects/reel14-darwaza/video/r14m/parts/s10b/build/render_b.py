"""Render r14l frames [a,b) of the s10-3 bell shot through the r14l chain.
usage: render_b.py <outdir> <a> <b> [--fix]
base: the chain unchanged (+ the measured r14l level offset, see s10 MANIFEST step 0)
--fix: the s10b plate (bellfix.py) in place of S10-03, the lamp layer moved to the new lamp"""
import sys; sys.path.insert(0, "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14m/parts/s10b/build")
from pathlib import Path
import numpy as np
from PIL import Image
import chain, fmap
BELL_OFFSET = np.array([-4.47, -3.16, -3.96], np.float32)
out, a, b = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
L = chain.load()
if "--fix" in sys.argv:
    import bellfix
    bellfix.install(L)
out.mkdir(parents=True, exist_ok=True)
for fl in range(a, b):
    assert 2917 <= fl < 2962
    ff = fmap.l_to_f(fl)
    L.R14F.R14E.BR.clear()
    L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = ff
    if "--fix" in sys.argv:
        bellfix.CURL[0] = fl
    arr = L.R13.frame13(ff) + BELL_OFFSET
    Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(out / f"f{fl:04d}.png")
print("rendered", a, b, "->", out)
