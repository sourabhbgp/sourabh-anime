#!/usr/bin/env python3
"""Reel 14 Darwaza r14e (BUILD-R14E-CHAIR-BRIEF.md, 2026-12-08): the 0:48 chair shot S4-03 from his approved redraw.

Sourabh approved S4-03r-* (art/r14chair/NOTES.md, board/reviews/r14-chair.png). The whole S4-03 plate sequence is
replaced; the camera (s4-3 push 1.0199 > 1.0925, anchor as before), the motes, the window flare, the cut at 1581 to
S5-01 and the audio are r13's. Every pose change is a hard swap on threes, never a dissolve. The face change c4 > rl is a hard
swap too (an 8-frame features dissolve was tried: double eyebrows at full size on its middle frames); the plates are
pixel-identical outside the face box. The tear fades in as one thin strip (rl and rlt differ only there).

r13 frames (s4-3 = [1405, 1581), cam json):
  1405-1423  w    worried, both hands at the phone (as old 03c)
  1424-1435  c1 c2 c3 c4 on threes: the hand to her chest on her exhale after "Mummy! Pahunch gaya!" (old h1 at 1424)
  1433-1439  c4 held; 1440 hard swap to rl (relief, eyes/brows/mouth only), under "Aur haan"
  RL_T       rl > rlt one thin tear line fades in over 1.5 s from "kha liya" (the old 03a > 03b point)
  1557-1568  d1 d2 d3 d4 on threes: the hand down to her lap (0.4 s), d4 lands before the flare starts (1571)
  1569-1580  d4 held under the flare to the S5-01 match cut
She only listens (his phone voice): no lip flap, her lips stay as drawn.
Plates: video/r14/src/S4-03r-*-hd.png (scripts/upscale_art.sh from video/r14/art/S4-03r-*.png).

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14e.py <outdir> <a> <b> [--map]
                   [--plain]   (--plain: the r14d chain unchanged, to prove the base)
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
args = sys.argv[1:]
outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
show_map, plain = "--map" in args, "--plain" in args
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14d", HERE / "render_r14d.py")
R14D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R14D)
R13, R8 = R14D.R13, R14D.R8
CACHE, PW, PH = R8.CACHE, R8.PW, R8.PH

S43 = (1405, 1581)                       # r13 frames of s4-3 (cam json)
C0 = 1424                                # c1 (old h1)
F0 = C0 + 12                             # c4 held from here
FN = 4                                   # rl hard swap at F0 + FN = 1440
RL_T = 1478                              # tear starts ("kha liya", old 03a > 03b)
RL_N = 45                                # 1.5 s
D0 = 1557                                # d1; d4 at D0 + 9 = 1566
CUR = [0]
BR = {}


def load_r(name):
    k = "r14e-" + name
    if k not in CACHE:
        im = Image.open(SRC / f"S4-03r-{name}-hd.png").convert("RGB")
        if im.size != (PW, PH):
            im = im.resize((PW, PH), Image.LANCZOS)
        CACHE[k] = np.asarray(im, np.float32)
    return CACHE[k]


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def plate4_3_14e(k):
    f = CUR[0]
    if f < C0:
        name = "w"
    elif f < C0 + 12:
        name = ("c1", "c2", "c3", "c4")[(f - C0) // 3]
    elif f >= D0:
        name = ("d1", "d2", "d3", "d4")[min(3, (f - D0) // 3)]
    elif f < F0 + FN:
        name = "c4"
    elif f < RL_T:
        name = "rl"
    elif f < RL_T + RL_N:
        u = smooth((f - RL_T + 1) / (RL_N + 1))
        BR[0] = f"rl>rlt {u:.2f}"
        return load_r("rl") * (1 - u) + load_r("rlt") * u
    else:
        name = "rlt"
    BR[0] = name
    return load_r(name)


if not plain:
    R8.plate4_3 = plate4_3_14e

if __name__ == "__main__":
    outdir.mkdir(parents=True, exist_ok=True)
    for fr in range(a, b):
        BR.clear()
        CUR[0] = R14D.CUR13[0] = fr
        R13.out(fr).save(outdir / f"f{fr:04d}.png")
        if show_map:
            print(fr, BR.get(0, "-"), flush=True)
    print("rendered", a, b, "->", outdir, "(r14d chain plain)" if plain else "(r14e chair S4-03r)")
