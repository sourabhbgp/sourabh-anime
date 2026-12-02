#!/usr/bin/env python3
"""Shot 03 v3 base: plate S1-03a with (1) the navy backpack straps replaced by shirt (Codex strapsa, pasted only where
the plate has strap navy, grown 6 px) and (2) the tin food = two folded burnt parathas, the top one with a torn corner,
plus aloo (Codex foodb, pasted only inside the tin). Face, hand and everything else = the plate.
Writes 03/v3/base.png, p-straps.png, p-food.png (RGBA) and base-check.png."""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import comp
W = Path(__file__).resolve().parents[1]; V3 = W / "03/v3"
P = comp.load(W.parents[1] / "board/frames/S1-03a.png"); H, Wd = P.shape[:2]; yy, xx = np.mgrid[:H, :Wd]

def aligned(path, ring):
    E = comp.load(path)
    d, dx, dy = comp.best_shift(P, E, ring, 10); E = comp.shift(E, dx, dy)
    E = np.clip(E + (P[ring] - E[ring]).mean(0), 0, 255); print(path.name, "shift", dx, dy, "err", round(float(d), 1))
    return E

def save(name, img, m):
    Image.fromarray(np.dstack([img, m * 255]).astype(np.uint8), "RGBA").save(V3 / name)

# straps: navy in the plate (blue over red, darkish, saturated), on the shoulders only
h = np.asarray(Image.fromarray(P.astype(np.uint8)).convert("HSV")).astype(float)
Hh, S, V = h[..., 0] * 360 / 255, h[..., 1] / 255, h[..., 2] / 255
navy = (Hh > 190) & (Hh < 260) & (S > 0.17) & (V < 0.62) & (yy > 600) & (yy < 1120) & (xx > 330)
navy = ndi.binary_opening(navy, iterations=1); navy = ndi.binary_closing(navy, iterations=4)
lab, n = ndi.label(navy); sz = ndi.sum(navy, lab, range(1, n + 1)); navy = np.isin(lab, 1 + np.where(sz > 400)[0])
ms = ndi.gaussian_filter(ndi.binary_dilation(navy, iterations=12).astype(np.float32), 2)
ring = ndi.binary_dilation(navy, iterations=40) & ~ndi.binary_dilation(navy, iterations=10); ring[::2] = False
ES = aligned(V3 / "strapsa.png", ring)
# food: changed pixels inside the tin's inner area
im = Image.new("L", (Wd, H), 0)
ImageDraw.Draw(im).polygon([(150, 1012), (300, 1000), (548, 996), (560, 1020), (545, 1110), (520, 1140), (200, 1150),
                            (130, 1120), (118, 1060)], fill=255)
tin = np.asarray(im) > 0
ring = ndi.binary_dilation(tin, iterations=30) & ~ndi.binary_dilation(tin, iterations=6); ring[::2] = False
EF = aligned(V3 / "foodb.png", ring)
diff = (np.abs(EF - P).max(2) > 24) & tin
diff = ndi.binary_fill_holes(ndi.binary_closing(diff, iterations=5)); diff = ndi.binary_dilation(diff, iterations=3) & tin
mf = ndi.gaussian_filter(diff.astype(np.float32), 1.5)
save("p-straps.png", ES, ms); save("p-food.png", EF, mf)
B = P * (1 - ms[..., None]) + ES * ms[..., None]; B = B * (1 - mf[..., None]) + EF * mf[..., None]
Image.fromarray(np.clip(B + .5, 0, 255).astype(np.uint8)).save(V3 / "base.png")
c = Image.new("RGB", (1890, 1000)); c.paste(Image.fromarray(P.astype(np.uint8)).crop((0, 560, 941, 1560)), (0, 0))
c.paste(Image.open(V3 / "base.png").crop((0, 560, 941, 1560)), (949, 0)); c.save(V3 / "base-check.png")
print("straps px", int(navy.sum()), "food px", int(diff.sum()))
