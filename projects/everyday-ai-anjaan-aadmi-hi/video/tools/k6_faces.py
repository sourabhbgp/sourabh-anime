"""Draft 10: register the 6 cells of K6-face-grid.png (3x2, 512 px) to K6-head.png (1254 px) and cut mouth / eye
patches in K6-head coordinates.
Fit: similarity (tx, ty, s, rot; head px -> cell px) on the face outside the eyes and mouth (glasses, nose, ears, face
outline), at half resolution; then a local refit on the eye zone (brows, glasses) and on the mouth ring (moustache,
nose bottom, chin; lips excluded). Writes video/build/k6/cells.json, cell<k>-reg.png (head size, global fit),
mouth<k>.png (k = 2..5) and eyes1.png (RGBA, head size)."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage, optimize

PROJ = Path(__file__).resolve().parents[2]
SRC = PROJ / "media/art/v3/papa-end"
OUT = PROJ / "video/build/k6"
head = np.asarray(Image.open(SRC / "K6-head.png").convert("RGB")).astype(np.float32)
grid = np.asarray(Image.open(SRC / "K6-face-grid.png").convert("RGB")).astype(np.float32)
HS = head.shape[0]
EYES = (400, 540, 920, 730)        # head px: eyes above the glasses, lids, brows
MOUTH = (560, 905, 780, 1075)      # lips and the opening
def cell_img(k): r, c = divmod(k - 1, 3); return grid[r * 512:(r + 1) * 512, c * 512:(c + 1) * 512]
def gray(a): return a @ np.array([0.299, 0.587, 0.114], np.float32)

def warp(cell, p, shape, scale=1.0):
    """out (head px / scale) <- cell; p = (tx, ty, s, rot) maps head px h to cell px: s R (h - C) + C' + t."""
    tx, ty, s, r = p; a = np.deg2rad(r)
    Hh, Wh = shape
    yy, xx = np.mgrid[0:Hh, 0:Wh].astype(np.float32) * scale
    dx, dy = xx - HS / 2, yy - HS / 2
    cx = s * (np.cos(a) * dx - np.sin(a) * dy) + 256 + tx
    cy = s * (np.sin(a) * dx + np.cos(a) * dy) + 256 + ty
    ch = cell if cell.ndim == 3 else cell[..., None]
    o = np.stack([ndimage.map_coordinates(ch[..., k], [cy, cx], order=1, mode="nearest") for k in range(ch.shape[2])], -1)
    return o if cell.ndim == 3 else o[..., 0]

def zone_mask(boxes_in, boxes_out, sc):
    n = HS // sc; m = np.zeros((n, n), bool)
    for x0, y0, x1, y1 in boxes_in: m[y0 // sc:y1 // sc, x0 // sc:x1 // sc] = True
    for x0, y0, x1, y1 in boxes_out: m[y0 // sc:y1 // sc, x0 // sc:x1 // sc] = False
    return m

def fit(cellg, target, m, p0, sc):
    def cost(p):
        w = warp(cellg, p, target.shape, sc)
        return np.mean(np.minimum(np.abs(w - target)[m], 40))
    o = optimize.minimize(cost, p0, method="Powell", options={"xtol": 1e-3, "ftol": 1e-4, "maxiter": 4000})
    return o

def main():
    sc = 2
    hg = ndimage.gaussian_filter(gray(head), 1.0)[::sc, ::sc]
    fgm = np.load(OUT / "K6-masks.npz")["fg"][::sc, ::sc]
    gm = zone_mask([(250, 450, 1050, 1090)], [EYES, MOUTH], sc) & fgm
    em = zone_mask([(330, 520, 980, 850)], [], sc)
    mm = zone_mask([(430, 800, 890, 1095)], [(575, 915, 765, 1065)], sc)
    res = {}
    for k in range(1, 7):
        cg = ndimage.gaussian_filter(gray(cell_img(k)), 0.6)
        best = None
        for p0 in ([0, 0, 512 / HS, 0], [0, -8, 0.40, 0], [0, -12, 0.39, 0]):
            o = fit(cg, hg, gm, p0, sc)
            if best is None or o.fun < best.fun: best = o
        g = best.x
        oe = fit(cg, hg, em, g, sc); om = fit(cg, hg, mm, g, sc)
        res[k] = {"g": g.tolist(), "g_cost": float(best.fun), "eyes": oe.x.tolist(), "eyes_cost": float(oe.fun),
                  "mouth": om.x.tolist(), "mouth_cost": float(om.fun)}
        reg = warp(cell_img(k), g, (HS, HS))
        Image.fromarray(np.clip(reg + .5, 0, 255).astype(np.uint8)).save(OUT / f"cell{k}-reg.png")
        print(k, "g", np.round(g, 3), "%.1f" % best.fun, "eyes %.1f mouth %.1f" % (oe.fun, om.fun), flush=True)
    (OUT / "cells.json").write_text(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()

MOUTH_E = ((667, 968), (102, 88))                    # lips, opening; top edge inside the moustache, bottom above the chin
EYE_E = [((513, 640), (98, 74)), ((808, 636), (98, 74))]   # each eye with its lids; bottom edge on the glasses' top bar

def ellipse(c, r, feather):
    yy, xx = np.mgrid[0:HS, 0:HS].astype(np.float32)
    d = np.sqrt(((xx - c[0]) / r[0]) ** 2 + ((yy - c[1]) / r[1]) ** 2)
    return np.clip((1 - d) * min(r) / feather + 0.5, 0, 1)

def skin_gain(img, m):
    """per-channel gain making img's skin in m match K6-head's there (the grid is drawn ~5 levels greener/bluer)."""
    def med(a):
        c = a[m]; s = c[(c[:, 0] > 200) & (c[:, 2] < 75) & (c[:, 0] - c[:, 2] > 150)]; return np.median(s, 0)
    return med(head) / np.maximum(med(img), 1)

def skin_clean(img, zone):
    """inside zone (bool), paint everything that is not skin with the zone's skin colour (soft by darkness)."""
    c = img[zone]; sk = c[(c[:, 0] > 200) & (c[:, 2] < 80) & (c[:, 0] - c[:, 2] > 150)]
    col = np.median(sk, 0)
    L = img.mean(2); w = np.clip((col.mean() - 12 - L) / 40, 0, 1) * zone
    w = ndimage.gaussian_filter(ndimage.grey_dilation(w, size=3), 0.7)
    return img * (1 - w[..., None]) + col * w[..., None]

def build_patches():
    res = json.loads((OUT / "cells.json").read_text())
    am = ellipse(*MOUTH_E, 10)
    ring = (ellipse(MOUTH_E[0], (MOUTH_E[1][0] + 40, MOUTH_E[1][1] + 30), 1) > 0.5) & (am < 0.01)
    for k in (2, 3, 4, 5):
        w = warp(cell_img(k), res[str(k)]["mouth"], (HS, HS))
        g = skin_gain(w, ring); w = w * g
        if k == 5:                                        # thin crease under the "oo": not in the rest face
            yy, xx = np.mgrid[0:HS, 0:HS]; w = skin_clean(w, (yy > 1003) & (yy < 1060) & (np.abs(xx - 667) < 80))
        print("mouth", k, "gain", np.round(g, 3))
        Image.fromarray(np.dstack([np.clip(w + .5, 0, 255), am * 255]).astype(np.uint8)).save(OUT / f"mouth{k}.png")
    ae = np.maximum(*[ellipse(c, r, 10) for c, r in EYE_E])
    ring = (np.maximum(*[ellipse(c, (r[0] + 30, r[1] + 25), 1) for c, r in EYE_E]) > 0.5) & (ae < 0.01)
    w = warp(cell_img(1), res["1"]["eyes"], (HS, HS)); g = skin_gain(w, ring); w = w * g
    # cell 1 draws a thin round crease above each closed lid (reads as a bulging eyeball): skin above the lid line
    yy, xx = np.mgrid[0:HS, 0:HS]
    for (cx, cy), (rx, ry) in EYE_E:
        lid = cy + 30                                    # closed lid line at y ~ 670-704 (x 535: 685, x 790: 679)
        w = skin_clean(w, (((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 < 1.1) & (yy < lid))
    print("eyes1 gain", np.round(g, 3))
    Image.fromarray(np.dstack([np.clip(w + .5, 0, 255), ae * 255]).astype(np.uint8)).save(OUT / "eyes1.png")

def sheet(path, box=(380, 500, 960, 1100)):
    x0, y0, x1, y1 = box
    tiles = [head]
    for nm in ["mouth2", "mouth3", "mouth4", "mouth5", "eyes1"]:
        p = np.asarray(Image.open(OUT / f"{nm}.png")).astype(np.float32); a = p[..., 3:] / 255
        tiles.append(head * (1 - a) + p[..., :3] * a)
    S = Image.new("RGB", ((x1 - x0) * 3, (y1 - y0) * 2), "white")
    for i, t in enumerate(tiles):
        S.paste(Image.fromarray(np.clip(t[y0:y1, x0:x1] + .5, 0, 255).astype(np.uint8)), ((i % 3) * (x1 - x0), (i // 3) * (y1 - y0)))
    S.save(path)
