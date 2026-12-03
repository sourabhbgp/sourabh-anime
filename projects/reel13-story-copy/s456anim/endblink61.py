#!/usr/bin/env python3
"""Note 2 (the pull back from the crying close): a slow wet blink on his last pose. The blink drawings exist only with
his hand in its earlier place, so their EYES (the pixels that differ from d-closed, inside the eye band) are pasted
on d-closed-h-end. Head locked, only the eyes change. Writes shots/61/d-half-closed-h-end.png, d-closed-closed-h-end.png
and out/chk-endblink.jpg. Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/endblink61.py"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

D = Path(__file__).parent / "shots/61"
g = lambda n: np.asarray(Image.open(D / f"{n}.png").convert("RGB")).astype(np.float32)
base, ref = g("d-closed-h-end"), g("d-closed")
tiles = []
for n in ("d-half-closed", "d-closed-closed"):
    e = g(n)
    m = np.abs(e - ref).mean(2) > 6
    lab, k = ndi.label(ndi.binary_dilation(m, iterations=3))
    sizes = ndi.sum(m, lab, range(1, k + 1))
    ys = [ndi.center_of_mass(m, lab, i + 1)[0] for i in range(k)]
    keep = np.zeros_like(m)
    for i in range(k):                                    # the eye blobs: the upper face, not the hand
        if sizes[i] > 30 and ys[i] < base.shape[0] * 0.5:
            keep |= lab == i + 1
    keep = ndi.binary_dilation(keep, iterations=6)
    a = ndi.gaussian_filter(keep.astype(np.float32), 2)[..., None]
    out = base * (1 - a) + e * a
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(D / f"{n}-h-end.png")
    ys_, xs_ = np.nonzero(keep)
    print(n, "eye zone", xs_.min(), xs_.max(), ys_.min(), ys_.max())
    tiles.append(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)))
tiles.insert(0, Image.fromarray(base.astype(np.uint8)))
s = Image.new("RGB", (941 * 3 // 2, 1672 // 2))
for k, t in enumerate(tiles):
    s.paste(t.resize((941 // 2, 1672 // 2)), (k * 941 // 2, 0))
s.save(Path(__file__).parent / "out/chk-endblink.jpg", quality=88)
