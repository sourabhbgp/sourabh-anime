"""Scenes 6+7 drawn in-betweens, round 2 (vid67, 2026-11-17; the video-model run was stopped, so these are drawn):
  walk-1, walk-2: him one third and two thirds of the way to the gate (S6-01a > S6-01b); pasted as HIS FIGURE ONLY
                  (and his reflection) onto Scene 1's clean lane plate (board/work/s67/S6-01-plate-s1.png).
  reach-1:        his hand darting to the kadhai, her ladle lifting (S7-01a > S7-01b); moving parts only, faces from the plate.
  feet-1:         his left foot slipping out of the flip-flop (S6-02); the foot only.
  lean-0:         her head just before it rests on his shoulder (S7-03a); her head and neck only, his face from the plate.
Out: states/<id>.png (RGBA at boxes.json xy, plate px), work/look2-*.png. Run: .venv-parler/bin/python composite2.py"""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import sys
sys.argv = sys.argv[:1]
import importlib.util
_s = importlib.util.spec_from_file_location("c1", str(Path(__file__).resolve().parent / "composite.py"))
_src = open(_s.origin).read().split("boxes = {}")[0]          # the helpers only (do not re-run round 1)
_ns = {"__file__": _s.origin}
exec(compile(_src, _s.origin, "exec"), _ns)
fit_place, gray, ell, plate = _ns["fit_place"], _ns["gray"], _ns["ell"], _ns["plate"]

HERE = Path(__file__).resolve().parent
WORK67 = HERE.parents[2] / "board" / "work" / "s67"
B2 = json.loads((HERE / "crops" / "boxes2.json").read_text())
boxes = json.loads((HERE / "boxes.json").read_text())
fits = json.loads((HERE / "fits.json").read_text())


def crop_of(arr, box):
    x0, y0, x1, y1 = box
    return arr[y0:y1, x0:x1]


def clean_mask(dd, min_px, close=7, dil=5, blur=2.5):
    lab, n = nd.label(dd)
    if n:
        sz = nd.sum(np.ones_like(dd, float), lab, range(1, n + 1))
        dd = np.isin(lab, np.where(sz >= min_px)[0] + 1)
    dd = nd.binary_fill_holes(nd.binary_closing(dd, np.ones((close, close)), iterations=2))
    m = nd.binary_dilation(dd, iterations=dil)
    return np.clip(nd.gaussian_filter(m.astype(np.float32), blur) * 1.15, 0, 1)


def tone(ref, al, m):
    ring = nd.binary_dilation(m > 0.5, iterations=10) & ~(m > 0.5)
    return al + np.median((ref - al)[ring], 0)[None, None, :]


def save(id_, comp, a, box):
    Image.fromarray(np.dstack([comp, a * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(HERE / "states" / f"{id_}.png")
    boxes[id_] = [box[0], box[1]]


# ---------------------------------------------------------------- the walk: his figure onto the clean lane
box = B2["walk"]
A = crop_of(plate("S6-01a"), box)
cl = np.asarray(Image.open(WORK67 / "S6-01-plate-s1.png").convert("RGB"), np.float32)[:1672, :941]
cl = np.pad(cl, ((0, 1672 - cl.shape[0]), (0, 941 - cl.shape[1]), (0, 0)), mode="edge")
C = crop_of(cl, box)
h, w = C.shape[:2]
him_a = nd.gaussian_filter(np.abs(gray(A) - gray(C)), 1.5) > 14
tiles = [A]
for k in ("walk-1", "walk-2"):
    raw = Image.open(HERE / "raw" / f"{k}.png").convert("RGB")
    al, f = fit_place(C, raw, w, h, ~nd.binary_dilation(him_a, iterations=40), sc_rng=(0.96, 1.04), sh=12)
    fits[k] = dict(err=round(f[0], 2), scale=round(f[1], 3), shift=[f[2], f[3]])
    dd = nd.gaussian_filter(np.abs(gray(al) - gray(C)), 1.5) > 26          # his figure and his reflection
    a = clean_mask(dd, 150, close=9, dil=4, blur=2.0)
    al = tone(C, al, a)
    comp = C * (1 - a[..., None]) + al * a[..., None]
    save(k, comp, np.ones_like(a), box)          # the whole crop: the clean lane + him (the a-plate figure gone)
    tiles.append(comp)
tiles.append(crop_of(plate("S6-01b"), box))
Image.fromarray(np.concatenate(tiles, 1).clip(0, 255).astype(np.uint8)).save(HERE / "work" / "look2-walk.png")

# ---------------------------------------------------------------- the reach, the feet, the lean: moving parts only
SPEC = {   # id: (move, parent plate, faces kept from the plate (crop px), diff threshold, min blob)
    "reach-1": ("reach", "S7-01a", [(120, 112, 58, 66), (420, 138, 58, 68)], 22, 40),
    "feet-1": ("feet", "S6-02", [], 22, 200),
    "lean-0": ("lean", "S7-03a", [(212, 240, 50, 56)], 20, 60),
}
for k, (mv, par, faces, thr, mn) in SPEC.items():
    box = B2[mv]
    P = crop_of(plate(par), box)
    h, w = P.shape[:2]
    raw = Image.open(HERE / "raw" / f"{k}.png").convert("RGB")
    moving = {"reach": [(250, 260, 230, 200)], "feet": [(330, 860, 200, 260)], "lean": [(330, 250, 130, 130)]}[mv]
    al, f = fit_place(P, raw, w, h, ~ell(P.shape, moving), sh=8)
    fits[k] = dict(err=round(f[0], 2), scale=round(f[1], 3), shift=[f[2], f[3]])
    dd = nd.gaussian_filter(np.abs(gray(al) - gray(P)), 1.5) > thr
    dd &= ell(P.shape, moving) if mv != "reach" else np.ones_like(dd)
    if mv == "lean":                               # her whole head and neck area (the old head must not show)
        dd = ell(P.shape, [(322, 262, 118, 140)])
    if faces:
        dd &= ~ell(P.shape, faces)
    a = clean_mask(dd, mn)
    al = tone(P, al, a)
    comp = P * (1 - a[..., None]) + al * a[..., None]
    save(k, comp, a, box)
    Image.fromarray(np.concatenate([P, comp, np.dstack([a * 255] * 3)], 1).clip(0, 255).astype(np.uint8)).save(
        HERE / "work" / f"look2-{k}.png")
(HERE / "boxes.json").write_text(json.dumps(boxes, indent=1))
(HERE / "fits.json").write_text(json.dumps(fits, indent=1))
print(json.dumps({k: fits[k] for k in ("walk-1", "walk-2", "reach-1", "feet-1", "lean-0")}))
