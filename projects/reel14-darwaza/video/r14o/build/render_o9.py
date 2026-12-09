#!/usr/bin/env python3
"""r14o scene 9 (items 5 and 6) on top of r14n's render_n9.py (r14m's s9 + n9). Frames named by r14m number
(r14n = r14m - 48 in scene 9). Without --fix: n9 exactly (step 0).
  5  phone drop: the chest and low drawings keep their whole hand and phone (no matte edge), the ribbed cuff patch on
     the sweater is gone, and one in-between (mid05, collar > chest) at x 2716 (r14m 2704, r14n 2656):
     slip 2710-2713, collar 2714-2715, in-between 2716, chest 2717, low 2718, gone 2719 (was chest 2716-2717).
  6  her close: the shoe pair behind her = the door insert's child pair at 0.27 of the door's width.
usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o9.py <outdir> <a> <b> [--fix] [--list ..]"""
import importlib.util, sys
from pathlib import Path
import numpy as np
from PIL import Image
PRJ = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza")
args = sys.argv[1:]
fix = "--fix" in args
lst = [int(v) for v in args[args.index("--list") + 1].split(",")] if "--list" in args else None
outdir, A, B = Path(args[0]), int(args[1]), int(args[2])
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_n9", PRJ / "video/r14n/parts/n9/render_n9.py")
N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
M = N.M
if fix:
    N.FN = PRJ / "video/r14o/art/s9feat"
    N.CACHE.clear()
    N.HAND = N.ranges([(2710, 2713, "his-hand-down"), (2714, 2715, "his-hand-mid0"), (2716, 2716, "his-hand-mid05"),
                       (2717, 2717, "his-hand-mid"), (2718, 2718, "his-hand-low"), (2719, 2743, "his-hand-gone")], None)
    z = np.load(PRJ / "video/r14o/art/s9feat/her-shoes.npz")
    SX, SY, SRGB, SA = int(z["x0"]), int(z["y0"]), z["rgb"].astype(np.float32), z["alpha"].astype(np.float32)[..., None]
    _her = N.her_plate

    def her_plate_o(x):
        p = _her(x).copy()
        h, w = SA.shape[:2]
        p[SY:SY + h, SX:SX + w] = p[SY:SY + h, SX:SX + w] * (1 - SA) + SRGB * SA
        return p

    N.her_plate = her_plate_o
outdir.mkdir(parents=True, exist_ok=True)
for f in (lst if lst else range(A, B)):
    x = f + N.SHIFT
    assert x < N.CL1
    fr = x + M.OFF
    N.L.R14F.R14E.BR.clear()
    N.L.R14F.R14E.CUR[0] = N.L.R14F.R14E.R14D.CUR13[0] = fr
    N.R13.out(fr).save(outdir / f"f{f:04d}.png", compress_level=1)
print("rendered r14m", A, B, "->", outdir, "fix" if fix else "base (n9)")
