"""qa45: fit raw Codex edits onto their S5-01 crops (faces2/fit.py's fit), cut each through ONE feathered mask per
crop (union of where any state differs, inside a region ellipse), tone-matched by the ring median.
Out: states/<id>.png (RGBA, crop size; placed at BOX xy on S5-01), work/comp-<crop>.png. Run: .venv-parler/bin/python fit45.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "faces2"))
from fit import fit, place, gray  # noqa: E402
BOX = {"b01": ("S5-01", 530, 990, 220), "him01": ("S5-01", 176, 812, 150)}
USE = {"b01": ["b01-empty"], "him01": ["him01-t1", "him01-t2"]}
REGION = {"b01": (85, 118, 60, 48, 16), "him01": (76, 64, 62, 62, 14)}   # cx, cy, rx, ry (crop px), diff thr
FLOOR = {"him01": 118}       # the head mask never goes below this row (neck, collar, jacket stay the plate's)
fits = {}
for k, ids in USE.items():
    crop = np.asarray(Image.open(HERE / "crops" / f"{k}.png").convert("RGB"), np.float32)
    s = crop.shape[0]
    al = {}
    for i in ids:
        e, sc, dx, dy = fit(crop, Image.open(HERE / "raw" / f"{i}.png").convert("RGB"))
        fits[i] = dict(err=round(e, 2), scale=round(sc, 3), shift=[dx, dy])
        print(i, fits[i], flush=True)
        al[i] = place(Image.open(HERE / "raw" / f"{i}.png").convert("RGB"), s, sc, dx, dy)
    cx, cy, rx, ry, thr = REGION[k]
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    ell = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    if k in FLOOR:
        ell &= yy < FLOOR[k]
    ring = nd.binary_dilation(ell, iterations=8) & ~ell
    core = np.zeros((s, s), bool)
    for i in ids:
        al[i] = al[i] + np.median((crop - al[i])[ring], 0)[None, None, :]
        core |= (nd.gaussian_filter(np.abs(gray(al[i]) - gray(crop)), 1.2) > thr) & ell
    lab, n = nd.label(core)
    if n:
        sz = nd.sum(np.ones_like(core, float), lab, range(1, n + 1))
        core = np.isin(lab, np.where(sz >= 10)[0] + 1)
    core = nd.binary_fill_holes(nd.binary_closing(core, np.ones((5, 5)), iterations=2))
    m = nd.binary_fill_holes(nd.binary_dilation(core, iterations=3) & ell)
    a = np.clip(nd.gaussian_filter(m.astype(np.float32), 1.5) * 1.15, 0, 1)
    if k in FLOOR:
        a[FLOOR[k]:] = 0
        a = np.minimum(a, np.clip((FLOOR[k] - yy) / 4, 0, 1))
    tiles = [crop]
    for i in ids:
        rgba = np.dstack([al[i].clip(0, 255), a * 255]).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").save(HERE / "states" / f"{i}.png")
        tiles.append(crop * (1 - a[..., None]) + al[i] * a[..., None])
    tiles.append(np.dstack([a * 255] * 3))
    sh = np.concatenate(tiles, 1).clip(0, 255).astype(np.uint8)
    Image.fromarray(sh).resize((sh.shape[1] * 3, sh.shape[0] * 3), Image.LANCZOS).save(HERE / "work" / f"comp-{k}.png")
(HERE / "fits.json").write_text(json.dumps(dict(boxes=BOX, fits=fits), indent=1))
