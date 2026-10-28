"""Remove faint ghost limbs a pose edit leaves beside the new legs (S1-02e strides, 2026-10-28): below the shorts hem,
the solid leg shapes (strongly skin-coloured, the two biggest pieces, with their outlines) stay; faint skin-tinted
pixels outside them are refilled from the surrounding grey background (multi-scale normalised blur). Our own pixels.
Usage: deghost_legs.py <in> <out> x0,y0,x1,y1   (the area below the hem)"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src, out = sys.argv[1], sys.argv[2]; x0, y0, x1, y1 = map(int, sys.argv[3].split(","))
a = np.asarray(Image.open(src).convert("RGB")).astype(float); s = a.max(-1) - a.min(-1)
reg = np.zeros(s.shape, bool); reg[y0:y1, x0:x1] = True
solid = nd.binary_opening((s > 45) & reg, iterations=3); lab, n = nd.label(solid)
sizes = nd.sum(solid, lab, range(1, n + 1)); keep = np.isin(lab, 1 + np.argsort(sizes)[-2:])
keep = nd.binary_dilation(nd.binary_fill_holes(keep), iterations=7)        # with their black outlines
ghost = reg & ~keep & (s > 10); ghost = nd.binary_dilation(ghost, iterations=6) & reg & ~keep
known = (reg | nd.binary_dilation(reg, iterations=60)) & ~ghost & ~keep
known = known.astype(float); fill = np.zeros_like(a); done = np.zeros(s.shape, bool)
for sg in [6, 15, 40, 100, 300]:
    den = nd.gaussian_filter(known, sg)
    f = np.stack([nd.gaussian_filter(a[..., c] * known, sg) for c in range(3)], -1) / np.maximum(den, 1e-9)[..., None]
    ok = ((den > 0.2) | (sg == 300)) & ~done; fill[ok] = f[ok]; done |= ok
g = (fill @ [0.3, 0.59, 0.11])[..., None].repeat(3, -1)                   # neutral, like the frozen world
w = nd.gaussian_filter(ghost.astype(float), 1.5)[..., None]
Image.fromarray(np.clip(a * (1 - w) + g * w, 0, 255).round().astype(np.uint8)).save(out)
print(out, "ghost px", int(ghost.sum()))
