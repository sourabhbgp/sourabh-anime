#!/usr/bin/env python3
"""Shot 03 v2: the hand lowers to the tin after the chew. Patches the Codex in-place edits down1-3 (made from
shots/03/03-closed.png with guide cells c04/c06/c10) onto the plate + hand-bit layer with tight arm mattes:
the face (above the cheek line) is never touched; in the tin (y > 968) only the hand (skin, grown a little) is taken,
so the food stays the plate's. Writes work-a/03/v2/p-down{1,2,3}.png (RGBA) and a check sheet."""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import comp
W = Path(__file__).resolve().parents[1]; V2 = W / "03/v2"
L = lambda p, m="RGB": np.asarray(Image.open(p).convert(m)).astype(np.float32)
BASE = L(W.parent / "shots/03/03-closed.png")          # what Codex edited
PLATE = L(W.parents[1] / "board/frames/S1-03a.png")
HB = L(W / "03/p/hand-bit.png", "RGBA"); hb = HB[..., 3:] / 255
CUR = PLATE * (1 - hb) + HB[..., :3] * hb               # plate + hand-bit (the raised hand, no mouth layer)
H, Wd = PLATE.shape[:2]
yy, xx = np.mgrid[:H, :Wd]
# face: above the cheek/jaw line (measured on the plate) and right of x 330
ex = np.array([300, 410, 430, 445, 449, 460, 472, 484, 560, 700]); ey = np.array([700, 771, 789, 801, 810, 817, 823, 832, 880, 960])
FACE = (yy < np.interp(xx, ex, ey) - 2) & (xx > 300)
ZONE = np.zeros((H, Wd), bool); ZONE[760:1175, 110:600] = True
ZONE &= ~FACE

def make(i):
    E = Image.open(V2 / f"down{i}.png").convert("RGB")
    if E.size != (Wd, H): E = E.resize((Wd, H), Image.LANCZOS)
    E = np.asarray(E).astype(np.float32)
    ring = ndi.binary_dilation(ZONE, iterations=30) & ~ndi.binary_dilation(ZONE, iterations=4); ring[::2] = False
    d, dx, dy = comp.best_shift(BASE, E, ring, 10)
    E = comp.shift(E, dx, dy); E = np.clip(E + (BASE[ring] - E[ring]).mean(0), 0, 255)
    diff = (np.abs(E - BASE).max(2) > 26) & ZONE
    # in the tin only the hand: skin pixels of the edit, grown 10 px
    h = np.asarray(Image.fromarray(E.astype(np.uint8)).convert("HSV")).astype(float)
    skin = (h[..., 0] * 360 / 255 > 10) & (h[..., 0] * 360 / 255 < 40) & (h[..., 1] > 60) & (h[..., 2] > 110)
    skin = ndi.binary_opening(skin, iterations=2)
    tin = yy > 968
    diff[tin] = False
    ho = np.asarray(Image.fromarray(CUR.astype(np.uint8)).convert("HSV")).astype(float)
    skin_old = (ho[..., 0] * 360 / 255 > 10) & (ho[..., 0] * 360 / 255 < 40) & (ho[..., 1] > 60) & (ho[..., 2] > 110)
    skin_old = ndi.binary_opening(skin_old, iterations=2) & (xx < 470)
    t = ndi.binary_dilation((skin | skin_old) & tin & ZONE, iterations=5)
    t = ndi.binary_fill_holes(ndi.binary_closing(t, iterations=8))
    diff |= t & ZONE
    diff = ndi.binary_opening(diff, iterations=2); diff = ndi.binary_closing(diff, iterations=6)
    diff = ndi.binary_fill_holes(diff)
    lab, n = ndi.label(diff); sz = ndi.sum(diff, lab, range(1, n + 1))
    diff = np.isin(lab, 1 + np.where(sz > 400)[0])
    diff = ndi.binary_dilation(diff, iterations=3) & ZONE
    m = ndi.gaussian_filter(diff.astype(np.float32), 2.0) * ndi.gaussian_filter(ZONE.astype(np.float32), 1.0)
    Image.fromarray(np.dstack([E, m * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(V2 / f"p-down{i}.png")
    out = CUR * (1 - m[..., None]) + E * m[..., None]
    print(i, "shift", dx, dy, "err %.1f" % d, "px", int((m > .5).sum()))
    return out

if __name__ == "__main__":
    outs = [CUR] + [make(i) for i in (1, 2, 3)]
    s = Image.new("RGB", (4 * 506, 500), "red")
    for k, o in enumerate(outs):
        s.paste(Image.fromarray(o.astype(np.uint8)).crop((100, 700, 600, 1200)), (k * 506, 0))
    s.save(V2 / "down-check.png")
