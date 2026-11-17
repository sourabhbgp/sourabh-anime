"""Scenes 6+7 in-betweens not covered by the video-model moves (vid67, 2026-11-17):
  bite-1..3: the bite (S7-01b): his hand comes up out of the kadhai, the potato at his lips, the hand down at his chest
             (as S7-02a); her ladle lifts off his hand and goes back to stirring. Codex in-place edits of one crop,
             pasted through ONE fixed mask (the union of the moving parts), faces kept from the plate.
  lean-1, lean-2: the S7-02 a > b lean at 1/3 and 2/3 (Codex, both keys as refs), aligned to S7-02a and pasted
             through the people mask (where a and b differ), the background from the plate.
Out: states/<id>.png (RGBA, plate px at the xy in boxes.json), work/look-*.png. Run: .venv-parler/bin/python composite.py"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
FR = HERE.parents[2] / "board" / "frames"
(HERE / "states").mkdir(exist_ok=True)
(HERE / "work").mkdir(exist_ok=True)
PW, PH = 941, 1672


def gray(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def plate(name):
    a = np.asarray(Image.open(FR / f"{name}.png").convert("RGB"), np.float32)[:PH, :PW]
    return np.pad(a, ((0, PH - a.shape[0]), (0, PW - a.shape[1]), (0, 0)), mode="edge")


def fit_place(ref, raw, w, h, valid, sc_rng=(0.97, 1.03), sh=8):
    """best scale + shift of raw onto ref (w x h) on the valid pixels (median abs error); returns the placed raw."""
    best = None
    rng = np.random.default_rng(0)
    ys, xs = np.nonzero(valid)
    pick = rng.choice(len(xs), min(8000, len(xs)), replace=False)
    ys, xs = ys[pick], xs[pick]
    g = gray(ref)
    for sc in np.arange(sc_rng[0], sc_rng[1] + 1e-6, 0.005):
        r = gray(np.asarray(raw.resize((round(w * sc), round(h * sc)), Image.BICUBIC), np.float32))
        for dx in np.arange(-sh, sh + 0.01, 1.0):
            for dy in np.arange(-sh, sh + 0.01, 1.0):
                ox, oy = (w - w * sc) / 2 + dx, (h - h * sc) / 2 + dy
                rx = np.round(xs - ox).astype(int)
                ry = np.round(ys - oy).astype(int)
                ok = (rx >= 0) & (ry >= 0) & (rx < r.shape[1]) & (ry < r.shape[0])
                e = np.median(np.abs(r[ry[ok], rx[ok]] - g[ys[ok], xs[ok]]))
                if best is None or e < best[0]:
                    best = (float(e), float(sc), float(dx), float(dy))
    e, sc, dx, dy = best
    up = 4
    big = Image.new("RGB", (w * up, h * up))
    big.paste(raw.resize((round(w * sc * up), round(h * sc * up)), Image.LANCZOS),
              (round(((w - w * sc) / 2 + dx) * up), round(((h - h * sc) / 2 + dy) * up)))
    return np.asarray(big.resize((w, h), Image.LANCZOS), np.float32), best


def ell(shape, ells):
    m = Image.new("L", (shape[1], shape[0]), 0)
    d = ImageDraw.Draw(m)
    for cx, cy, rx, ry in ells:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    return np.asarray(m) > 0


def save_state(id_, comp, a, xy, boxes):
    Image.fromarray(np.dstack([comp, a * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(HERE / "states" / f"{id_}.png")
    boxes[id_] = xy


boxes = {}
fits = {}
# ---------------------------------------------------------------- the bite (crop of S7-01b at 280, 520, 480 px)
crop = np.asarray(Image.open(HERE / "crops" / "bite.png").convert("RGB"), np.float32)
s = crop.shape[0]
FACE_HIM, FACE_HER = (165, 128, 58, 66), (420, 150, 58, 68)
valid = ~ell(crop.shape, [(170, 260, 170, 150), (360, 160, 120, 110)])       # the arms' area is not used to fit
bite = {}
for k in ("bite-1", "bite-2", "bite-3"):
    al, f = fit_place(crop, Image.open(HERE / "raw" / f"{k}.png").convert("RGB"), s, s, valid, sh=6)
    fits[k] = dict(err=round(f[0], 2), scale=round(f[1], 3), shift=[f[2], f[3]])
    bite[k] = al
core = np.zeros((s, s), bool)
for k, al in bite.items():
    dd = nd.gaussian_filter(np.abs(gray(al) - gray(crop)), 1.5) > 22
    faces = [FACE_HER, (165, 100, 58, 46)] if k == "bite-2" else [FACE_HIM, FACE_HER]   # the hand at his lips counts
    dd &= ~ell(crop.shape, faces)
    lab, n = nd.label(dd)
    if n:
        sz = nd.sum(np.ones_like(dd, float), lab, range(1, n + 1))
        dd = np.isin(lab, np.where(sz >= 40)[0] + 1)
    core |= dd
core = nd.binary_closing(core, np.ones((7, 7)), iterations=2)
core = nd.binary_fill_holes(core)
m = nd.binary_dilation(core, iterations=5)
a = np.clip(nd.gaussian_filter(m.astype(np.float32), 2.5) * 1.15, 0, 1)
Image.fromarray((a * 255).astype(np.uint8)).save(HERE / "work" / "mask-bite.png")
tiles = [crop]
for k, al in bite.items():
    # tone: match the edit to the plate on a ring outside the mask
    ring = nd.binary_dilation(m, iterations=10) & ~m
    al = al + np.median((crop - al)[ring], 0)[None, None, :]
    comp = crop * (1 - a[..., None]) + al * a[..., None]
    save_state(k, comp, a, [280, 520], boxes)
    tiles.append(comp)
sheet = np.concatenate(tiles, 1)
Image.fromarray(sheet.clip(0, 255).astype(np.uint8)).save(HERE / "work" / "look-bite.png")

# ---------------------------------------------------------------- the lean (S7-02a > S7-02b), full plates
A, B = plate("S7-02a"), plate("S7-02b")
people = nd.binary_dilation(nd.gaussian_filter(np.abs(gray(A) - gray(B)), 2.0) > 18, iterations=6)
people = nd.binary_fill_holes(nd.binary_closing(people, np.ones((9, 9)), iterations=2))
lab, n = nd.label(people)
if n:
    sz = nd.sum(np.ones_like(people, float), lab, range(1, n + 1))
    people = np.isin(lab, np.where(sz >= 2000)[0] + 1)
people = nd.binary_dilation(people, iterations=10)
a = np.clip(nd.gaussian_filter(people.astype(np.float32), 4.0) * 1.15, 0, 1)
Image.fromarray((a * 255).astype(np.uint8)).save(HERE / "work" / "mask-lean.png")
tiles = [A]
for k in ("lean-1", "lean-2"):
    al, f = fit_place(A, Image.open(HERE / "raw" / f"{k}.png").convert("RGB"), PW, PH, ~people, sh=10)
    fits[k] = dict(err=round(f[0], 2), scale=round(f[1], 3), shift=[f[2], f[3]])
    ring = nd.binary_dilation(people, iterations=12) & ~people
    al = al + np.median((A - al)[ring], 0)[None, None, :]
    comp = A * (1 - a[..., None]) + al * a[..., None]
    save_state(k, comp, a, [0, 0], boxes)
    tiles.append(comp)
tiles.append(B)
sheet = np.concatenate([np.asarray(Image.fromarray(t.clip(0, 255).astype(np.uint8)).resize((470, 836))) for t in tiles], 1)
Image.fromarray(sheet).save(HERE / "work" / "look-lean.png")
(HERE / "boxes.json").write_text(json.dumps(boxes, indent=1))
(HERE / "fits.json").write_text(json.dumps(fits, indent=1))
print(json.dumps(fits))
