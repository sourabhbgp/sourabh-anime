"""Draft 8: eye and mouth patches for the reaction plate R3-b.png from media/art/v3/reaction/grid-v1.png.

Grid: 3 x 2 cells with white gutters, each a redraw of reaction/face-crop.png (= R3-b box 200,540,640,980, 2x).
Cells used: 1 blink, 2 half-blink, 4 lips-side, 5 duck, 6 wavy (3 is rejected: sad frown).
Per cell: cut it out at the gutters, register it (scale, rotation, shift) to the plate crop on the parts that must not
change around the feature (eyes: hair strands, side hair, nose, brows; mouth: cheek outline, chin, jaw line, nose),
excluding the feature itself; match its colour to the plate's skin (per channel gain/offset plus a plane, fit on the
skin ring around the patch); paste ONLY a feathered mask over the eyes or the mouth onto a copy of R3-b.png.
The mask always covers the plate's old eyes / old pout (alpha 1), so no ghost; outside the mask the pixels are R3-b's.
Writes media/art/v3/reaction/R3-b-<name>.png (plate size) and R3-b-<name>-mask.png (alpha, 8 bit, plate size).
Run from the project folder: ../../.venv-parler/bin/python video/tools/make_reaction_patches.py
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage, optimize

PROJ = Path(__file__).resolve().parents[2]
ART = PROJ / "media/art/v3"
RX = ART / "reaction"
BOX = (200, 540, 640, 980)
N = BOX[2] - BOX[0]                                   # 440 plate px

# name: (cell number, feature, zones) ; zones are ellipses (cx, cy, rx, ry) in crop px (= plate px - box origin)
EYES = [(197, 283, 38, 19), (300, 261, 31, 19)]
MOUTH = [(275, 350, 36, 24)]
CELLS = {"blink": (1, "eyes"), "halfblink": (2, "eyes"), "side": (4, "mouth"), "duck": (5, "mouth"), "wavy": (6, "mouth")}
# Phone-size boost (draft 8 review: the wavy lips barely read at phone size): the new mouth line, inside its own box,
# is stretched vertically about its centre (taller waves) and thickened (grey erosion, px). Applied before the mask.
BOOST = {"wavy": (1.5, 2)}
REG_BOX = {"eyes": (125, 190, 355, 335), "mouth": (180, 285, 350, 425)}


def gray(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def cells(grid):
    a = np.asarray(grid.convert("RGB")).astype(np.int16)
    white = a.min(axis=2) > 225
    def runs(m):
        out, s = [], None
        for i, v in enumerate(list(m) + [True]):
            if not v and s is None: s = i
            elif v and s is not None:
                if i - s > 40: out.append((s, i))
                s = None
        return out
    cols, rows = runs(white.mean(0) > 0.8), runs(white.mean(1) > 0.8)
    assert len(cols) == 3 and len(rows) == 2, (cols, rows)
    return [(x0 + 2, y0 + 2, x1 - 2, y1 - 2) for (y0, y1) in rows for (x0, x1) in cols]   # 2 px inset: no gutter AA


def warp(cell, p, order=1):
    """Cell -> crop px. p = (s, theta, tx, ty): the cell is scaled by s, rotated, shifted (crop px)."""
    s, th, tx, ty = p
    n = cell.shape[0]; f = n / N
    c = np.array([(N - 1) / 2] * 2); cc = np.array([(cell.shape[0] - 1) / 2, (cell.shape[1] - 1) / 2])
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) * f / s
    off = cc - R @ c - R @ np.array([ty, tx])
    chans = [cell] if cell.ndim == 2 else [cell[..., i] for i in range(cell.shape[2])]
    out = [ndimage.affine_transform(ch, R, off, output_shape=(N, N), order=order, mode="nearest") for ch in chans]
    return out[0] if cell.ndim == 2 else np.dstack(out)


def ellipses(zones, grow=1.0):
    yy, xx = np.mgrid[0:N, 0:N]
    m = np.zeros((N, N), bool)
    for cx, cy, rx, ry in zones:
        m |= ((xx - cx) / (rx * grow)) ** 2 + ((yy - cy) / (ry * grow)) ** 2 <= 1
    return m


def register(cell, crop, feature, zones):
    x0, y0, x1, y1 = REG_BOX[feature]
    m = np.zeros((N, N), bool); m[y0:y1, x0:x1] = True
    m &= ~ellipses(zones, 1.25)
    cg, Cg = ndimage.gaussian_filter(gray(cell), 0.8), ndimage.gaussian_filter(gray(crop), 0.8)
    f = lambda p: np.abs(warp(cg, p) - Cg)[m].mean()
    best = None
    for s in np.arange(0.96, 1.08, 0.01):
        for tx in range(-4, 14, 2):
            for ty in range(14, 32, 2):
                e = f((s, 0.0, tx, ty))
                if best is None or e < best[0]: best = (e, (s, 0.0, tx, ty))
    r = optimize.minimize(f, best[1], method="Powell", options={"xtol": 1e-3, "ftol": 1e-5, "maxfev": 4000})
    return r.x, r.fun


def colour_match(w, crop, ring):
    """Per channel multiplicative gain as a plane (g = a + b x + c y), fit on the skin pixels of the ring: the skin
    lands on the plate's skin and the dark lines stay dark (an offset would lift them)."""
    lum = gray(crop)
    sk = ring & (lum > 120) & (gray(w) > 120) & (np.abs(gray(w) - lum) < 40)
    yy, xx = np.mgrid[0:N, 0:N]
    out = w.copy()
    B = np.stack([np.ones(sk.sum()), xx[sk], yy[sk]], 1)
    for c in range(3):
        ratio = crop[..., c][sk] / np.maximum(w[..., c][sk], 1)
        pl = np.linalg.lstsq(B, ratio, rcond=None)[0]
        out[..., c] = w[..., c] * (pl[0] + pl[1] * xx + pl[2] * yy)
    err = np.abs(out[sk] - crop[sk]).mean()
    return out, err, int(sk.sum())


def strand_tips(crop, zones):
    """Plate hair strands that hang into an eye zone from above: dark components (8-connected) that reach above the
    zone; inside the zone only their thin parts (horizontal dark run <= 7 px, so not a lid) in the upper part of the
    zone, not at the outer corner (lash tips there are replaced), are kept. Those pixels (+2 px) stay the plate's."""
    dark = gray(crop) < 110
    lab, n = ndimage.label(dark, structure=np.ones((3, 3)))
    run = np.zeros((N, N), np.int32)                     # length of the horizontal dark run each pixel sits in
    for y in range(N):
        row = dark[y]; x = 0
        while x < N:
            if row[x]:
                e = x
                while e < N and row[e]: e += 1
                run[y, x:e] = e - x; x = e
            else: x += 1
    prot = np.zeros((N, N), bool)
    yy, xx = np.mgrid[0:N, 0:N]
    for cx, cy, rx, ry in zones:
        z = ellipses([(cx, cy, rx, ry)], 1.3)
        top = cy - ry * 1.3
        for i in np.unique(lab[z & dark]):
            comp = lab == i
            if (comp & (yy < top)).any():
                outer = (xx < cx - 0.45 * rx) if cx < N / 2 + 30 else (xx > cx + 0.45 * rx)   # lash tips at the
                prot |= comp & z & (run <= 7) & (yy < cy - 0.3 * ry) & ~outer              # outer corners go
    return ndimage.binary_dilation(prot, iterations=2)


def iris_recolour(w, crop, zones):
    """Each eye keeps the plate's iris colour (he has one gold and one red-brown eye; the sheet made both gold)."""
    out = w.copy()
    for z in zones:
        zm = ellipses([z], 1.2)
        def irisness(a):
            L = gray(a); R, B = a[..., 0], a[..., 2]
            return zm & (L > 30) & (L < 175) & (B < 0.2 * R) & (R > 60)
        pi, wi = irisness(crop), irisness(w)
        if pi.sum() < 15 or wi.sum() < 15: continue
        pm, ps = crop[pi].mean(0), crop[pi].std(0) + 1
        wm, wsd = w[wi].mean(0), w[wi].std(0) + 1
        if np.abs(pm - wm).max() < 18: continue                  # already the same colour
        soft = ndimage.gaussian_filter(wi.astype(np.float32), 0.8)[..., None]
        rec = (w - wm) / wsd * ps + pm
        out = out * (1 - soft) + np.clip(rec, 0, 255) * soft
        print(f"   iris at {z[:2]}: {wm.round()} -> {pm.round()} ({int(wi.sum())} px)")
    return out


def boost(w, crop, zones, stretch, thick):
    zone = ellipses(zones)
    line = zone & (gray(w) < 110)
    ys, xs = np.where(line)
    cy = float(np.average(ys, weights=110 - gray(w)[line]))
    x0, x1, y0, y1 = xs.min() - 6, xs.max() + 7, int(cy - (cy - ys.min()) * stretch) - 8, int(cy + (ys.max() - cy) * stretch) + 9
    sub = w[y0:y1, x0:x1]
    yy = (np.arange(y0, y1) - cy) / stretch + cy - y0                 # source row for each output row
    st = np.stack([ndimage.map_coordinates(sub[..., c], np.meshgrid(yy, np.arange(x1 - x0), indexing="ij"), order=1,
                                           mode="nearest") for c in range(3)], -1)
    if thick: st = np.stack([ndimage.grey_erosion(st[..., c], size=(thick, thick)) for c in range(3)], -1)
    # crisp ink again: darkness t (0 skin .. 1 ink) through a steep curve, recoloured between the local skin and the
    # plate's own line colour (its jaw line); faint hairlines (t < 0.35) drop out, the stroke edge is 1-2 px AA
    skin = np.stack([ndimage.median_filter(st[..., c], size=11) for c in range(3)], -1)
    jaw = crop[380:398, 240:300].reshape(-1, 3); ink = jaw[gray(jaw) < np.percentile(gray(jaw), 8)].mean(0)
    t = np.clip((gray(skin) - gray(st)) / np.maximum(gray(skin) - gray(ink), 1), 0, 1)
    t = np.clip((t - 0.35) / 0.3, 0, 1); t = (t * t * (3 - 2 * t))[..., None]
    st = skin * (1 - t) + ink * t
    win = np.zeros((N, N), np.float32); win[y0 + 4:y1 - 4, x0 + 4:x1 - 4] = 1
    win = ndimage.gaussian_filter(win, 2.0)[..., None]
    out = w.copy(); big = np.zeros_like(w); big[y0:y1, x0:x1] = st
    out = out * (1 - win) + big * win
    print(f"   boost: line centre y {cy:.1f}, box x {x0}-{x1} y {y0}-{y1}, stretch {stretch}, thicken {thick}")
    return out


def make_mask(w, crop, feature, zones):
    zone = ellipses(zones)
    d = np.abs(w - crop).max(2)
    d = ndimage.gaussian_filter(d, 0.7)
    lum = gray(crop)
    old = zone & ((lum < 150) | (crop[..., 2] > 110))           # the plate's own lines, whites, iris inside the zone
    core = zone & (d > 22)
    core |= old & (d > 10)
    core = ndimage.binary_closing(core, iterations=3)
    core = ndimage.binary_fill_holes(core)
    lab, n = ndimage.label(core)                                 # drop specks
    sizes = ndimage.sum(core, lab, range(1, n + 1))
    core = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 25])
    full = ndimage.binary_dilation(core, iterations=3) & ellipses(zones, 1.15)
    full = ndimage.binary_fill_holes(full)
    alpha = ndimage.gaussian_filter(full.astype(np.float32), 1.6)
    alpha = np.maximum(alpha, ndimage.binary_dilation(core, iterations=1))
    alpha *= ellipses(zones, 1.3)                                 # hard limit: never reaches hair, outline, jaw
    if feature == "eyes":                                         # strand tips over the eyes stay the plate's,
        dark = gray(crop) < 70                                    # and so does solid hair (side hair next to the eyes:
        mass = ndimage.uniform_filter(dark.astype(np.float32), 7) > 0.85     # dark 7x7 neighbourhood, not a thin lid)
        lab, n = ndimage.label(mass & dark)                       # only masses that run on outside the zone (hair),
        outside = ~ellipses(zones, 1.3)                           # not the old lids' own thick lash lines
        hair = np.isin(lab, [i for i in np.unique(lab[outside & (lab > 0)])])
        prot = strand_tips(crop, zones) | ndimage.binary_dilation(hair, iterations=2)
        alpha *= 1 - np.clip(ndimage.gaussian_filter(prot.astype(np.float32), 1.0) * 1.5, 0, 1)
    alpha[alpha < 0.02] = 0
    return np.clip(alpha, 0, 1), core, old


def main():
    plate = np.asarray(Image.open(ART / "R3-b.png").convert("RGB"), np.float32)
    crop = plate[BOX[1]:BOX[3], BOX[0]:BOX[2]]
    grid = Image.open(RX / "grid-v1.png")
    boxes = cells(grid)
    report = {}
    for name, (k, feature) in CELLS.items():
        cb = boxes[k - 1]
        cimg = grid.crop(cb).convert("RGB")
        side = min(cimg.size); cimg = cimg.crop((0, 0, side, side))
        cell = np.asarray(cimg, np.float32)
        zones = EYES if feature == "eyes" else MOUTH
        p, e = register(cell, crop, feature, zones)
        w = warp(ndimage.gaussian_filter(cell, (0.45, 0.45, 0)), p, order=3)
        ring = ellipses(zones, 1.9) & ~ellipses(zones, 1.1)
        w, cerr, nsk = colour_match(w, crop, ring)
        if feature == "eyes": w = iris_recolour(w, crop, zones)
        if name in BOOST: w = boost(w, crop, zones, *BOOST[name])
        alpha, core, old = make_mask(w, crop, feature, zones)
        out = crop * (1 - alpha[..., None]) + w * alpha[..., None]
        full = plate.copy()
        full[BOX[1]:BOX[3], BOX[0]:BOX[2]] = out
        full = np.clip(np.round(full), 0, 255).astype(np.uint8)
        A = np.zeros(plate.shape[:2], np.uint8); A[BOX[1]:BOX[3], BOX[0]:BOX[2]] = np.round(alpha * 255)
        orig = plate.astype(np.uint8)
        outside = A == 0
        diff_out = int(np.abs(full.astype(int) - orig)[outside].max())
        ghost = int((old & (alpha < 0.999) & (np.abs(w - crop).max(2) > 25)).sum())   # old line px not fully covered
        Image.fromarray(full).save(RX / f"R3-b-{name}.png")
        Image.fromarray(A).save(RX / f"R3-b-{name}-mask.png")
        report[name] = {"cell": k, "cell_box": cb, "scale": round(float(p[0]), 4), "rot_deg": round(float(np.degrees(p[1])), 2),
                        "shift": [round(float(p[2]), 2), round(float(p[3]), 2)], "reg_err": round(float(e), 2),
                        "colour_err": round(float(cerr), 2), "skin_px": nsk, "mask_px": int((alpha > 0).sum()),
                        "diff_outside_mask": diff_out, "old_px_not_covered": ghost}
        print(name, report[name], flush=True)
    (RX / "PATCHES.json").write_text(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
