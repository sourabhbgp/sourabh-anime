#!/usr/bin/env python3
"""Reel 14 Darwaza r14 (BUILD-R14-TROLLEY-BRIEF.md, 2026-12-08): render r13 frames with ONE override removed.

r14a: the trolley. r13's plate3_13 patched art13's step (S3-01a-st) and tug (S3-01a-tg) onto S3-01a; the tug left a
ghost of the old trolley. Here S3-01a goes back to r12 behaviour (r12's plate3 for "01a"); every other plate3 branch
(cab wave, peak face) and everything else is build_r13 unchanged.

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14.py <outdir> <a> <b> [--r13]
  renders r13 frames [a, b) to <outdir>/fNNNN.png (--r13: the unchanged r13 build, for comparison)
Splice with video/shot_splice.py.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
args = sys.argv[1:]
outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
keep13 = "--r13" in args
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("build_r13", PRJ / "video/r13/build_r13.py")
R13 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R13)
R8 = R13.R8


def plate3_14(name, k):
    if name == "01a":
        return R13._plate3(name, k)                 # r12's plate3: the walk cycle, no step / tug patch
    return R13.plate3_13(name, k)


if not keep13:
    R8.plate3 = plate3_14
outdir.mkdir(parents=True, exist_ok=True)
for f in range(a, b):
    R13.out(f).save(outdir / f"f{f:04d}.png")
print("rendered", a, b, "->", outdir, "(r13 unchanged)" if keep13 else "(r14a: trolley reverted)")
