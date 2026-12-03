#!/usr/bin/env python3
"""Sourabh's note 1 (part 2, 0:14): the bully's right hand passed THROUGH his box in ib2 and the B3 drawings (the lock
composite laid his forearm over the box). Codex in-place edits move his hands beside the box (work-lead/raw/n1-B3-b,
n1-ib2-a); here only the bully's arm zone is taken from them, the box is the press drawing's own box at its locked
place (the edit redrew it narrower), his hands go back on top only where they really are in front, the rest of the
frame stays the old drawing. B3half / B3closed = the new B3 with their own eye patches.
Writes shots/43/43-ib2-lock2.png, 43-B3-lock2.png, 43-B3half-lock2.png, 43-B3closed-lock2.png and out/chk-n1.jpg.
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/n1fix43.py"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

import lock43 as L

HERE = Path(__file__).parent
D = HERE / "shots/43"
ZONE = [(540, 870), (941, 860), (941, 1048), (540, 1048)]          # the bully's arms and the desk round the box


def raw(n):
    return np.asarray(Image.open(HERE / f"work-lead/raw/{n}.png").convert("RGB")).astype(np.float32)


def fix(base_name, cand, dx, regions, seeds, force, out_name):
    L.lock(None, dx, regions, seeds, force, a=raw(cand), out_name="_tmp.png")
    comp = L.rgb("_tmp")
    (D / "_tmp.png").unlink()
    base = L.rgb(base_name)
    z = ndi.gaussian_filter(L.poly(ZONE, base.shape).astype(np.float32), 3)[..., None]
    out = base * (1 - z) + comp * z
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(D / out_name)
    return out


RIGHT = [(800, 880), (941, 860), (941, 1045), (800, 1045)]
B3 = fix("43-B3-lock", "n1-B3-c", 0, [RIGHT], [[(910, 990), (900, 1010), (925, 1000), (925, 930)]],
         [[(895, 940), (941, 940), (941, 985), (895, 985)]], "43-B3-lock2.png")
IB2 = fix("43-ib2-lock", "n1-ib2-a", 0, [RIGHT, [(560, 930), (735, 930), (735, 1045), (560, 1045)]],
          [[(900, 1000), (890, 1015)], [(640, 990), (690, 1000)]], [[(895, 940), (941, 940), (941, 985), (895, 985)]],
          "43-ib2-lock2.png")
# the blink drawings: their own eyes on the new B3
b3 = L.rgb("43-B3-lock")
for n in ("43-B3half-lock", "43-B3closed-lock"):
    e = L.rgb(n)
    m = ndi.gaussian_filter((np.abs(e - b3).mean(2) > 6).astype(np.float32), 0)
    m = ndi.binary_dilation(m > 0, iterations=6)
    m[:690] = False; m[770:] = False
    mm = ndi.gaussian_filter(m.astype(np.float32), 2)[..., None]
    out = B3 * (1 - mm) + e * mm
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(D / n.replace("-lock", "-lock2.png").replace(".png.png", ".png"))
tiles = [Image.open(D / f).convert("RGB").crop((440, 650, 941, 1080)) for f in
         ("43-ib2-lock.png", "43-ib2-lock2.png", "43-B3-lock.png", "43-B3-lock2.png", "43-B3closed-lock2.png")]
s = Image.new("RGB", (501 * 5, 430))
for k, t in enumerate(tiles):
    s.paste(t, (k * 501, 0))
s.save(HERE / "out/chk-n1.jpg", quality=88)
print("ok")
