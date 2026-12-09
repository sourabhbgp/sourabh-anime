"""Render r14m frames [a, b) through the r14l chain + r14m's s10 fixes (+ n10 fixes with --fix).
usage: render_n.py <outdir> <a> <b> [--fix] [--step S]   (frames named by r14m number)"""
import sys; sys.path.insert(0, "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14n/parts/n10/build")
from pathlib import Path
import numpy as np
from PIL import Image
import chain, fmap, s10fix
out, a, b = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
fix = "--fix" in sys.argv
step = int(sys.argv[sys.argv.index("--step") + 1]) if "--step" in sys.argv else 1
L = chain.load()
s10fix.install(L)
if fix:
    import n10fix
    n10fix.install(L)
out.mkdir(parents=True, exist_ok=True)


def render_l(fl):
    ff = fmap.l_to_f(fl)
    s10fix.CURL[0] = fl
    L.R14F.R14E.BR.clear()
    L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = ff
    return np.asarray(L.R13.out(ff), np.float32)


if fix:
    n10fix.RENDER_L[0] = render_l
frames = [int(x) for x in sys.argv[sys.argv.index("--list") + 1].split(",")] if "--list" in sys.argv else range(a, b, step)
for fm in frames:
    if fix:
        arr = n10fix.frame(fm)
    else:
        arr = render_l(fm + 12)
    Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(out / f"f{fm:04d}.png")
if fix:
    for k in sorted(n10fix.LOG, key=str): print("  LOG", k, n10fix.LOG[k])
print("rendered r14m", a, b, "->", out, "fix" if fix else "base")
