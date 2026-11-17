"""Cut every aligned state (work/fit/<face>-<state>.png) into a patch through ONE fixed feathered mask per face.

Mask per face = the union of where any state differs from the plate crop, inside the face's region ellipse
(REGION, crop px), closed, filled, dilated and feathered: every state of a face is pasted through the SAME mask, so
the outline of the patch never changes between states. Tone: each state is matched to the plate by a smooth colour
field (the plate minus the edit, blurred, measured only outside the changing core), so the patch edge is the plate's
colour. Out: states/<face>-<state>.png (RGBA, crop size; place at boxes.json xy), work/mask-<face>.png,
work/comp-<face>.png (every state composited at 4x), work/zoom-<face>.png (the changed region at 6x).
Run: .venv-parler/bin/python composite.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
HERE = Path(__file__).resolve().parent
BOX = json.loads((HERE / "boxes.json").read_text())
(HERE / "states").mkdir(exist_ok=True)
# face: (cx, cy, rx, ry) region ellipse in crop px, diff threshold, plate state name
REGION = {
    "him63": ((103, 135, 36, 28), 18, "aa"),
    "him64a": ((132, 88, 126, 46), 16, "open"),
    "him64b": ((132, 88, 126, 46), 16, "open"),
    "him64c": ((150, 122, 118, 42), 16, "open"),
    "him71a": ((90, 113, 28, 22), 18, "aa"),
    "him71b": ((85, 113, 32, 28), 18, "grin"),
    "mum71b": ((85, 114, 26, 20), 18, "closed"),
    "him72a": ((150, 172, 62, 50), 18, "wide"),
    "mum72a": ((118, 195, 64, 52), 18, "wide"),
    "him72b": ((135, 160, 58, 48), 18, "wide"),
    "mum72b": ((88, 175, 58, 48), 18, "wide"),
    "two73a": ((96, 107, 62, 42), 16, "wide"),
    # v3 (build67): the new kitchen finals P4, P5, P6
    "himP4": ((125, 170, 52, 44), 18, "wide"),
    "mumP4": ((95, 218, 54, 42), 18, "wide"),
    "himP5": ((135, 163, 42, 34), 18, "smile"),
    "mumP5": ((110, 170, 48, 40), 18, "half"),
    "twoP6": ((162, 140, 24, 18), 16, "half"),
}
# hand-drawn masks (crop px): the whole lower face, chin and jaw edge (a closing mouth lifts the jaw), B also his eye
POLY = {   # lids: one fixed eye band (both eyes, the far one partly under the hair), brows kept outside
    "him64a": [(8, 62), (70, 50), (180, 44), (258, 46), (258, 128), (180, 126), (70, 132), (8, 120)],
    "him64b": [(8, 62), (70, 50), (180, 44), (258, 46), (258, 128), (180, 126), (70, 132), (8, 120)],
    "him64c": [(20, 96), (110, 86), (200, 84), (278, 88), (278, 160), (200, 158), (110, 162), (20, 156)],
}


def gray(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def build(face):
    (cx, cy, rx, ry), thr, plate_state = REGION[face]
    crop = np.asarray(Image.open(HERE / "crops" / f"{face}.png").convert("RGB"), np.float32)
    s = crop.shape[0]
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    ell = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    sts = {p.stem[len(face) + 1:]: np.asarray(Image.open(p).convert("RGB"), np.float32)
           for p in sorted((HERE / "work/fit").glob(f"{face}-*.png"))}
    # tone match first (so the diff is the drawing, not the colour shift): low-frequency colour field outside the region
    out = {}
    for st, e in sts.items():
        ring = nd.binary_dilation(ell, iterations=10) & ~ell
        field = np.median((crop - e)[ring], 0)[None, None, :]
        out[st] = e + field
    if face in POLY:
        from PIL import ImageDraw
        pm = Image.new("L", (s, s), 0)
        ImageDraw.Draw(pm).polygon(POLY[face], fill=255)
        m = np.asarray(pm) > 0
        return finish(face, crop, out, m, plate_state, s)
    core = np.zeros((s, s), bool)
    for st, e in out.items():
        dd = nd.gaussian_filter(np.abs(gray(e) - gray(crop)), 1.2)
        core |= (dd > thr) & ell
    lab, n = nd.label(core)
    if n:
        sizes = nd.sum(np.ones_like(core, float), lab, range(1, n + 1))
        core = np.isin(lab, np.where(sizes >= 12)[0] + 1)
    core = nd.binary_closing(core, np.ones((5, 5)), iterations=2)
    core = nd.binary_fill_holes(core)
    m = nd.binary_dilation(core, iterations=4) & ell
    m = nd.binary_fill_holes(m)
    return finish(face, crop, out, m, plate_state, s)


def shade_match(crop, e):
    """keep the edit's lines, take the plate's soft shading: smooth the edit-minus-plate difference over pixels
    where both are plain skin or background (small difference, not ink) and remove it."""
    d = crop - e
    w = (np.abs(d).max(-1) < 20) & (gray(crop) > 80) & (gray(e) > 80)
    w = nd.binary_erosion(w, iterations=2).astype(np.float32)
    num = np.stack([nd.gaussian_filter(d[..., c] * w, 5) for c in range(3)], -1)
    den = nd.gaussian_filter(w, 5)[..., None]
    return e + num / np.maximum(den, 0.05) * np.clip(den / 0.3, 0, 1)


def finish(face, crop, out, m, plate_state, s):
    if not face.startswith("unc"):
        out = {k: shade_match(crop, v) for k, v in out.items()}
    a = np.clip(nd.gaussian_filter(m.astype(np.float32), 3.0 if face in POLY else 2.2) * 1.15, 0, 1)
    Image.fromarray((a * 255).astype(np.uint8)).save(HERE / "work" / f"mask-{face}.png")
    tiles = [crop]
    names = [plate_state]
    for st, e in out.items():
        comp = crop * (1 - a[..., None]) + e * a[..., None]
        rgba = np.dstack([comp, a * 255]).clip(0, 255).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").save(HERE / "states" / f"{face}-{st}.png")
        tiles.append(comp)
        names.append(st)
    ys, xs = np.where(a > 0.02)
    y0, y1, x0, x1 = max(0, ys.min() - 6), min(s, ys.max() + 6), max(0, xs.min() - 6), min(s, xs.max() + 6)
    sheet = np.concatenate(tiles, 1)
    Image.fromarray(sheet.clip(0, 255).astype(np.uint8)).resize((sheet.shape[1] * 2, sheet.shape[0] * 2), Image.LANCZOS).save(HERE / "work" / f"comp-{face}.png")
    z = np.concatenate([t[y0:y1, x0:x1] for t in tiles], 1)
    k = max(2, int(900 / max(1, (y1 - y0))))
    k = min(k, 6)
    Image.fromarray(z.clip(0, 255).astype(np.uint8)).resize((z.shape[1] * k, z.shape[0] * k), Image.LANCZOS).save(HERE / "work" / f"zoom-{face}.png")
    print(face, "states", names, "mask px", int(m.sum()), "zoom box", (x0, y0, x1, y1))


if __name__ == "__main__":
    for f in (sys.argv[1:] or REGION):
        if list((HERE / "work/fit").glob(f"{f}-*.png")):
            build(f)
