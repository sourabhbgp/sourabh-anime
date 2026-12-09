"""Render r14l frames through the r14l chain (unchanged, or with the s10 package's overrides).
usage: render_l.py <outdir> <a> <b> [--fix]   (s10-3 frames get the measured r14l level offset in both modes)"""
import sys; sys.path.insert(0, "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14m/parts/s10/build")
from pathlib import Path
import numpy as np
from PIL import Image
import chain, fmap, s10fix
out, a, b = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
fix = "--fix" in sys.argv
L = chain.load()
if fix:
    s10fix.install(L)
out.mkdir(parents=True, exist_ok=True)
for fl in range(a, b):
    ff = fmap.l_to_f(fl)
    s10fix.CURL[0] = fl
    L.R14F.R14E.BR.clear()
    L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = ff
    if 2917 <= fl < 2962:
        arr = L.R13.frame13(ff) + s10fix.BELL_OFFSET
        Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(out / f"f{fl:04d}.png")
    else:
        L.R13.out(ff).save(out / f"f{fl:04d}.png")
    if fix and fl in s10fix.LOG:
        print(fl, s10fix.LOG[fl], flush=True)
print("rendered r14l", a, b, "->", out, "fix" if fix else "base")
