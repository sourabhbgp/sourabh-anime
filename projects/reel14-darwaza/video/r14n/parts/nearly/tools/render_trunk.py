#!/usr/bin/env python3
"""r14n package nearly, S5: the floor face > trunk time dissolve (r14m 1945-1965 = r14h s8 beat j 0-20) becomes a dip
through dark: the floor face (r14m 1944, scene 7's push run on, as render_r14h_s8.s7) fades down to near black, the
trunk LIFT (render_r14h_s8.render_beat, unchanged) rises out of it. Never two drawings on screen at once.
Usage (repo root): .venv-parler/bin/python .../tools/render_trunk.py <outdir> <r14m 1944 png> [--plain]
  writes f1945..f1965 (r14m numbers); --plain: the r14h_s8 dissolve as built (step 0), also j 21-30 (f1966-f1975)
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
R14 = HERE.parents[3] / "r14"
outdir, last_png = Path(sys.argv[1]), sys.argv[2]
PLAIN = "--plain" in sys.argv
sys.argv = [sys.argv[0], str(outdir)]
spec = importlib.util.spec_from_file_location("render_r14h_s8", R14 / "render_r14h_s8.py")
S8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S8)
M0 = 1945                                   # r14m frame of beat j 0
FLOOR = 0.035                               # darkest point: 3.5 % of the picture (a dark room, not a black card)


def sm(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def level_face(j):                          # j 0..9: full > floor (eased), then gone
    return 1.0 - (1 - FLOOR) * sm((j + 1) / 10) if j < 10 else 0.0


def level_trunk(j):                         # j 11..20: floor > full (eased); before: not on screen
    return FLOOR + (1 - FLOOR) * sm((j - 10) / 10) if j >= 11 else 0.0


if __name__ == "__main__":
    last = np.asarray(Image.open(last_png).convert("RGB"), np.float32)
    outdir.mkdir(parents=True, exist_ok=True)
    rng = range(0, 31) if PLAIN else range(0, 21)
    for j in rng:
        if PLAIN:
            img = S8.frame(j, last)
        else:
            if j < 10:
                img = S8.s7(j, last) * level_face(j)
            elif j == 10:
                img = S8.s7(j, last) * FLOOR       # the darkest frame: the room, barely
            else:
                img = S8.render_beat(j) * level_trunk(j)
        Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8)).save(outdir / f"f{M0 + j:04d}.png")
        print(M0 + j, "plain" if PLAIN else (f"face {level_face(j):.2f}" if j <= 10 else f"trunk {level_trunk(j):.2f}"), flush=True)
