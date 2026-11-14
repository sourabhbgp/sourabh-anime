#!/usr/bin/env python3
"""Seamless mouth set from 2x2 grids (film 02 copy). Every shape shares ONE footprint (union of every place any shape or the
art's own mouth differs from the art), so any hard swap fully covers the art mouth and never shows two mouths.
Steps: similarity-register each grid cell on the non-mouth face (eyes, nose, cheeks, contour), fill the low-frequency colour
difference (art - cell, sampled outside the footprint) into the footprint so skin matches, feather the footprint.
usage: mouth_v2.py <dir> <name:grid:cellindex> ...   (cell 0..3 = TL TR BL BR); writes <dir>/v2/m<k>.png and sheets"""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.optimize import minimize
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
from align_mouths import grid_cells

W = 320
D = Path(sys.argv[1]); OUT = D / "v2"
specs = [a.split(":") for a in sys.argv[2:]]
art = Image.open(D.parent.parent / "w" / "s5k-call.png").convert("RGB")
bx, by, bs = json.loads((D / "box.json").read_text())["box"]
face = art.crop((bx, by, bx + bs, by + bs)).resize((W, W), Image.LANCZOS)
F = np.asarray(face, np.float32)
gray = lambda a: a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11
yy, xx = np.mgrid[0:W, 0:W]
zone = (xx > 55) & (xx < 265) & (yy > 150) & (yy < 300)          # mouth zone: left out of the registration
anchor = ~ndi.binary_dilation(zone, iterations=4)
anchor &= (yy > 20) & (yy < 300)

def warp(img, p):
    s, r, tx, ty = p
    c = W / 2
    # output(x) = input(A^-1 (x - c - t) + c); similarity about the centre
    cs, sn = np.cos(r) / s, np.sin(r) / s
    a, b, d, e = cs, -sn, sn, cs
    cx = c - (a * (c + tx) + b * (c + ty)); cy = c - (d * (c + tx) + e * (c + ty))
    return img.transform((W, W), Image.AFFINE, (a, b, cx, d, e, cy), Image.BICUBIC)

def register(cell):
    cell = cell.resize((W, W), Image.LANCZOS)
    g0 = gray(F); z = lambda g: (g - g[anchor].mean()) / g[anchor].std()
    g0 = z(g0)
    cost = lambda p: np.abs(z(gray(np.asarray(warp(cell, p), np.float32))) - g0)[anchor].mean()
    best = None
    for s in np.arange(0.92, 1.09, 0.02):
        for tx in range(-24, 25, 6):
            for ty in range(-24, 25, 6):
                c = cost((s, 0, tx, ty))
                if best is None or c < best[0]: best = (c, (s, 0, tx, ty))
    r = minimize(cost, best[1], method="Nelder-Mead", options={"xatol": 1e-3, "fatol": 1e-3, "initial_simplex": None, "maxiter": 400})
    return warp(cell, r.x), r.x, r.fun

cells = {}
aligned = []
for name, gname, ci in specs:
    if gname not in cells: cells[gname] = grid_cells(D / "v2" / (gname + ".png"))
    im, p, e = register(cells[gname][int(ci)])
    A = np.asarray(im, np.float32)
    # global tone match on the anchor area (gain+offset per channel)
    for c in range(3):
        a, b = A[..., c][anchor], F[..., c][anchor]
        g = b.std() / max(a.std(), 1e-3); A[..., c] = (A[..., c] - a.mean()) * g + b.mean()
    aligned.append((name, A, p, e)); print(name, "scale %.4f rot %.4f shift %.1f,%.1f err %.2f" % (p[0], p[1], p[2], p[3], e))

# footprint: a fixed polygon around the art mouth and every open shape, kept 7 px inside the face contour
from PIL import ImageDraw
poly = [(86,224),(92,206),(120,196),(170,191),(200,195),(216,205),(216,224),(210,246),(202,264),(192,280),(165,285),(130,281),(104,263),(88,243)]
pm = Image.new("L", (W, W), 0); ImageDraw.Draw(pm).polygon(poly, fill=255)
foot = np.asarray(pm) > 0
dark = gray(F) < 105
xc = np.full(W, 400.0)
for y in range(198, 300):
    xs = np.nonzero(dark[y, 150:])[0]
    xc[y] = 150 + xs[0] if len(xs) else 400
xc = ndi.uniform_filter1d(np.minimum.accumulate(xc[::-1])[::-1] if False else xc, 5)
foot &= xx < (xc[:, None] - 7)
alpha = np.clip(ndi.gaussian_filter(foot.astype(np.float32), 3.0) * 1.7 - 0.35, 0, 1)
alpha = np.maximum(alpha, ndi.gaussian_filter(ndi.binary_erosion(foot, iterations=5).astype(np.float32), 2))
alpha *= (xx < (xc[:, None] - 3))
Image.fromarray((foot * 255).astype(np.uint8)).save(OUT / "footprint.png")
known = ~ndi.binary_dilation(foot, iterations=3) & (xx < (xc[:, None] - 14)) & ~ndi.binary_dilation(dark, iterations=3) & (yy > 150) & (yy < 300) & (xx > 40)
Image.fromarray((foot * 255).astype(np.uint8)).save(OUT / "footprint.png")

sheet = Image.new("RGB", (W * 4, W * 2))
for k, (name, A, p, e) in enumerate([("closed", F, None, 0)] + aligned):
    if k == 0: S = F.copy()
    else:
        R = F - A
        kn = (known & (np.abs(R).max(-1) < 22)).astype(np.float32)
        fill = np.stack([ndi.gaussian_filter(R[..., c] * kn, 9) / np.maximum(ndi.gaussian_filter(kn, 9), 1e-3) for c in range(3)], -1)
        S = A + fill
    sp = np.dstack([np.clip(S, 0, 255), alpha * 255]).astype(np.uint8)
    Image.fromarray(sp, "RGBA").save(OUT / f"m{k}.png")
    comp = F * (1 - alpha[..., None]) + np.clip(S, 0, 255) * alpha[..., None]
    sheet.paste(Image.fromarray(comp.astype(np.uint8)), ((k % 4) * W, (k // 4) * W))
    print(k, name)
sheet.save(OUT / "sheet.png")
json.dump({"names": ["closed"] + [a[0] for a in aligned]}, open(OUT / "names.json", "w"))
