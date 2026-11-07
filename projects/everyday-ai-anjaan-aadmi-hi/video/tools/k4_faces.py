"""Draft 9: register the 6 cells of K4-face-grid.png (3x2, 512 px) to K4-face-crop.png (280x290, K4-base 310,295).
Affine fit (tx, ty, sx, sy, rot) on the face outside eyes and mouth. Writes video/build/k4/cell<k>-reg.png (crop size)
and cells.json."""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage, optimize

PROJ = Path(__file__).resolve().parents[2]
SRC = PROJ / "media/art/v3/papa-end"
OUT = PROJ / "video/build/k4"; OUT.mkdir(parents=True, exist_ok=True)
crop = np.asarray(Image.open(SRC / "K4-face-crop.png").convert("RGB")).astype(np.float32)
grid = np.asarray(Image.open(SRC / "K4-face-grid.png").convert("RGB")).astype(np.float32)
CH, CW = crop.shape[:2]
EYES = (60, 125, 220, 195)      # crop px (x0, y0, x1, y1): glasses
MOUTH = (85, 175, 195, 265)     # moustache, mouth, chin

def warp(img, p, shape):
    """crop pixel (y, x) -> cell pixel: cell = A (crop) + t (about the centres)."""
    tx, ty, sx, sy, r = p
    a = np.deg2rad(r)
    M = np.array([[sy * np.cos(a), sy * np.sin(a)], [-sx * np.sin(a), sx * np.cos(a)]])
    cc = np.array([img.shape[0] / 2 + ty, img.shape[1] / 2 + tx]); oc = np.array([shape[0] / 2, shape[1] / 2])
    off = cc - M @ oc
    return np.stack([ndimage.affine_transform(img[..., k], M, offset=off, output_shape=shape, order=1, mode="nearest")
                     for k in range(img.shape[2])], -1)

def gray(a): return a @ np.array([0.299, 0.587, 0.114], np.float32)

if __name__ == "__main__":
    m = np.ones((CH, CW), bool)
    for x0, y0, x1, y1 in (EYES, MOUTH): m[y0:y1, x0:x1] = False
    gc = ndimage.gaussian_filter(gray(crop), 1)
    res = {}
    for k in range(6):
        r, c = divmod(k, 3)
        cell = grid[r * 512:(r + 1) * 512, c * 512:(c + 1) * 512]
        gcell = ndimage.gaussian_filter(gray(cell), 1.5)
        def cost(p):
            w = warp(gcell[..., None], p, (CH, CW))[..., 0]
            return np.mean(np.minimum(np.abs(w - gc)[m], 40))
        best = None
        for p0 in ([0, 0, 512 / CW, 512 / CH, 0], [0, 0, 512 / CH, 512 / CH, 0]):
            o = optimize.minimize(cost, p0, method="Powell", options={"xtol": 1e-4, "ftol": 1e-5, "maxiter": 6000})
            if best is None or o.fun < best.fun: best = o
        reg = warp(cell, best.x, (CH, CW))
        d = np.abs(reg - crop).mean(2)
        Image.fromarray(np.clip(reg + .5, 0, 255).astype(np.uint8)).save(OUT / f"cell{k + 1}-reg.png")
        def zone(b): x0, y0, x1, y1 = b; return round(float(d[y0:y1, x0:x1].mean()), 1)
        res[k + 1] = {"p": [float(v) for v in best.x], "cost": float(best.fun), "eyes": zone(EYES), "mouth": zone(MOUTH)}
        print(k + 1, np.round(best.x, 3), "cost %.2f" % best.fun, "eyes", zone(EYES), "mouth", zone(MOUTH), flush=True)
    (OUT / "cells.json").write_text(json.dumps(res, indent=1))

def local_fits():
    """Per cell, refine the fit on the eye zone (glasses) and the mouth zone (lips excluded): cells.json 'eyes_p', 'mouth_p'."""
    res = json.loads((OUT / "cells.json").read_text())
    gc = ndimage.gaussian_filter(gray(crop), 1)
    zones = {"eyes": ((55, 115, 225, 200), None), "mouth": ((70, 160, 210, 285), (100, 192, 180, 238))}
    for k in range(6):
        r, c = divmod(k, 3)
        cell = grid[r * 512:(r + 1) * 512, c * 512:(c + 1) * 512]
        gcell = ndimage.gaussian_filter(gray(cell), 1.5)
        for zn, ((x0, y0, x1, y1), ex) in zones.items():
            m = np.zeros((CH, CW), bool); m[y0:y1, x0:x1] = True
            if ex: m[ex[1]:ex[3], ex[0]:ex[2]] = False
            def cost(p):
                w = warp(gcell[..., None], p, (CH, CW))[..., 0]
                return np.mean(np.minimum(np.abs(w - gc)[m], 40))
            o = optimize.minimize(cost, res[str(k + 1)]["p"], method="Powell", options={"xtol": 1e-4, "ftol": 1e-5, "maxiter": 6000})
            res[str(k + 1)][zn + "_p"] = [float(v) for v in o.x]; res[str(k + 1)][zn + "_cost"] = float(o.fun)
            print(k + 1, zn, np.round(o.x, 3), "cost %.2f" % o.fun, flush=True)
    (OUT / "cells.json").write_text(json.dumps(res, indent=1))

def refit_global():
    res = json.loads((OUT / "cells.json").read_text())
    gc = ndimage.gaussian_filter(gray(crop), 1)
    m = np.ones((CH, CW), bool); m[175:285, 85:195] = False      # whole face minus mouth/jaw (eyes kept: glasses frame)
    m[:12] = False
    for k in range(6):
        r, c = divmod(k, 3)
        cell = grid[r * 512:(r + 1) * 512, c * 512:(c + 1) * 512]
        gcell = ndimage.gaussian_filter(gray(cell), 1.5)
        def cost(p):
            w = warp(gcell[..., None], p, (CH, CW))[..., 0]
            return np.mean(np.minimum(np.abs(w - gc)[m], 40))
        best = None
        for p0 in (res["2"]["eyes_p"], res[str(k + 1)]["eyes_p"]):
            o = optimize.minimize(cost, p0, method="Powell", options={"xtol": 1e-4, "ftol": 1e-5, "maxiter": 6000})
            if best is None or o.fun < best.fun: best = o
        res[str(k + 1)]["g_p"] = [float(v) for v in best.x]; res[str(k + 1)]["g_cost"] = float(best.fun)
        reg = warp(cell, best.x, (CH, CW)); Image.fromarray(np.clip(reg + .5, 0, 255).astype(np.uint8)).save(OUT / f"cell{k + 1}-reg.png")
        d = np.abs(reg - crop).mean(2)
        print(k + 1, np.round(best.x, 3), "cost %.2f" % best.fun, "eyes %.1f" % d[125:195, 60:220].mean(), "mouthring %.1f" % d[160:285, 70:210].mean(), flush=True)
    (OUT / "cells.json").write_text(json.dumps(res, indent=1))

def cell_img(k):
    r, c = divmod(k - 1, 3); return grid[r * 512:(r + 1) * 512, c * 512:(c + 1) * 512]

MOUTH_C, MOUTH_R = (140, 220), (52, 36)       # crop px: ellipse over lips, moustache bottom and chin top
def ellipse(c, r, feather):
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    d = np.sqrt(((xx - c[0]) / r[0]) ** 2 + ((yy - c[1]) / r[1]) ** 2)       # 1 on the rim
    rim = min(r) / feather
    return np.clip((1 - d) * rim + 0.5, 0, 1)

def build_patches():
    """RGBA patches in crop coordinates: mouth<k>.png (k = 2..6) and eyes1.png. Mouth transform: the cell's own mouth-ring
    fit for cells 1-3 and 6; cells 4 and 5 (jaw moves) take cell 6's (4, 5, 6 share one framing in the grid)."""
    res = json.loads((OUT / "cells.json").read_text())
    P = {k: res[str(k)]["mouth_p"] for k in (1, 2, 3, 6)}; P[4] = P[6]; P[5] = P[6]
    am = ellipse(MOUTH_C, MOUTH_R, 8)
    for k in (2, 3, 4, 5, 6):
        w = warp(cell_img(k), P[k], (CH, CW))
        Image.fromarray(np.dstack([np.clip(w + .5, 0, 255), am * 255]).astype(np.uint8)).save(OUT / f"mouth{k}.png")
    # blink: cell 1 vs cell 2 (same framing), both on the eye fit of their own cell
    e1 = warp(cell_img(1), res["1"]["eyes_p"], (CH, CW)); e2 = warp(cell_img(2), res["2"]["eyes_p"], (CH, CW))
    d = ndimage.gaussian_filter(np.abs(e1 - e2).mean(2), 2.0) > 14
    d[:110] = False; d[205:] = False; d[:, :50] = False; d[:, 230:] = False
    d = ndimage.binary_closing(d, iterations=4); d = ndimage.binary_fill_holes(d)
    d = ndimage.binary_dilation(d, iterations=5)
    ae = np.clip(ndimage.gaussian_filter(d.astype(np.float32), 3.0) * 1.6, 0, 1)
    ys, xs = np.nonzero(ae > .5); print("eye mask bbox", xs.min(), xs.max(), ys.min(), ys.max())
    Image.fromarray(np.dstack([np.clip(e1 + .5, 0, 255), ae * 255]).astype(np.uint8)).save(OUT / "eyes1.png")

def sheet(path):
    """Review sheet: base crop, then base + mouth 2..6, base + blink; 2x size."""
    tiles = [crop]
    for nm in ["mouth2", "mouth3", "mouth4", "mouth5", "mouth6", "eyes1"]:
        p = np.asarray(Image.open(OUT / f"{nm}.png")).astype(np.float32); a = p[..., 3:] / 255
        tiles.append(crop * (1 - a) + p[..., :3] * a)
    S = Image.new("RGB", (CW * 2 * 4, CH * 2 * 2), "white")
    for i, t in enumerate(tiles):
        S.paste(Image.fromarray(np.clip(t + .5, 0, 255).astype(np.uint8)).resize((CW * 2, CH * 2), Image.LANCZOS), ((i % 4) * CW * 2, (i // 4) * CH * 2))
    S.save(path)
