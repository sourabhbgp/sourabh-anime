#!/usr/bin/env python3
"""Reel 14 Darwaza r14b (BUILD-R14B-SHOES-BRIEF.md, 2026-12-08): r14a frames with the shoe sequence redrawn.

Sourabh approved S2S3-c1 > c2 > c3 (video/r14/art, art/r14v2/NOTES.md) in place of S2S3-b1 > b2 > b3r > b4.
Same clock, same camera (r12's jump push + r11's shift), same S2-04b > light wipe (B = c1 instead of b1):
  r8 jump frame f < JF + WIPE_N : r12 as is, wipe into c1
  f < JB2 - 9                   : c1 holds where b1 held
  JB2 - 9 <= f < JB4            : HARD CUT to c2 where b2 appeared (legs_enter dropped), held through b2 + b3r
  f >= JB4                      : HARD CUT to c3 where b4 appeared, to the S3-01a cut
Plates: video/r14/src/S2S3-c*-hd.png (scripts/upscale_art.sh, Real-ESRGAN 4x > 1440 wide, as the other plates).

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14b.py <outdir> <a> <b> [--map]
  renders r14a frames [a, b) with the new shoes to <outdir>/fNNNN.png (--map: also print the jump branch per frame)
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
show_map = "--map" in args
sys.argv = [sys.argv[0], outdir.as_posix(), "0", "0"]             # render_r14 sets up r14a (renders nothing for 0, 0)
spec = importlib.util.spec_from_file_location("render_r14", HERE / "render_r14.py")
R14 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R14)
R13 = R14.R13
R8, R12 = R13.R8, R13.R12
CACHE, PW, PH = R8.CACHE, R8.PW, R8.PH
SRC = HERE / "src"

_load = R8.load


def load14(name):
    if name.startswith("S2S3-c"):
        k = "r14b-" + name
        if k not in CACHE:
            im = Image.open(SRC / f"{name}-hd.png").convert("RGB")
            if im.size != (PW, PH):
                im = im.resize((PW, PH), Image.LANCZOS)
            CACHE[k] = np.asarray(im, np.float32)
        return CACHE[k]
    return _load(name)


R8.load = load14
_jump12 = R12.jump12
BR = {}


def jump14(f):
    JF, JB2, JB4 = R8.JF, R8.JB2, R8.JB4
    if f < JF + R12.WIPE_N:                       # S2-04b, then the light wipe: r12's code, its b1 read as c1
        swap = {"S2S3-b1": "S2S3-c1"}
        R8.load = lambda n: load14(swap.get(n, n))
        try:
            p = _jump12(f)
        finally:
            R8.load = load14
        BR[R8.CUR[0]] = (f, "04b" if f < JF else "wipe>c1")
        return p
    if f < JB2 - 9:
        name = "S2S3-c1"
    elif f < JB4:
        name = "S2S3-c2"
    else:
        name = "S2S3-c3"
    BR[R8.CUR[0]] = (f, name[-2:])
    return R8.view(R8.load(name), 1.0 + R8.zrate(R8.J1 - R8.J0 + 1) * (f - R8.J0), (0.47, 0.58), "jump")


R8.jump = jump14
outdir.mkdir(parents=True, exist_ok=True)
for fr in range(a, b):
    BR.clear()
    R13.out(fr).save(outdir / f"f{fr:04d}.png")
    if show_map:
        print(fr, *(BR.popitem()[1] if BR else ("-", "not jump")), flush=True)
print("rendered", a, b, "->", outdir, "(r14b: c1 > c2 > c3)")
