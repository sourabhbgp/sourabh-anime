"""Render r14m frames through the r14l chain + r14m s10fix + r14n n10fix (+ r14o o10fix with --fix).
usage: render_o.py <outdir> <a> <b> [--fix] [--list f1,f2,..]   (frames named by r14m number)"""
import sys
from pathlib import Path
B = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video"
sys.path.insert(0, B + "/r14n/parts/n10/build"); sys.path.insert(0, B + "/r14o/build"); sys.path.insert(0, B + "/r14p/build")
import numpy as np
from PIL import Image
import chain, fmap, s10fix, n10fix
out, a, b = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
fix = "--fix" in sys.argv
L = chain.load()
s10fix.install(L)
n10fix.install(L)
if fix:
    import o10fix
    o10fix.install(L)
    import p10fix
    p10fix.install(L)
out.mkdir(parents=True, exist_ok=True)


def render_l(fl):
    ff = fmap.l_to_f(fl)
    s10fix.CURL[0] = fl
    L.R14F.R14E.BR.clear()
    L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = ff
    return np.asarray(L.R13.out(ff), np.float32)


n10fix.RENDER_L[0] = render_l
frames = [int(x) for x in sys.argv[sys.argv.index("--list") + 1].split(",")] if "--list" in sys.argv else range(a, b)
for fm in frames:
    arr = n10fix.frame(fm)
    Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(out / f"f{fm:04d}.png", compress_level=1)
if fix:
    for k in sorted(o10fix.LOG): print("  OLOG", k, o10fix.LOG[k])
print("rendered r14m", a, b, "->", out, "fix" if fix else "base")
