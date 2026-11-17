"""Thoda Waqt Scene 5 mouths, from each face's OWN drawn mouth (the method of S3-01b v5 lips and the S3 friends).

Drawn OPEN mouths (him on S5-02, him / A / B on S5-04): per column the plate's opening [yT, yB) (the upper lip's ink,
teeth, the dark inside, tongue, the lower ink line) is squeezed to g = f x G rows (the state's opening); the plate's
lower lip moves up as a block by G - g; the skin under it is stretched back down to the plate at yF: the chin and
everything below yF, above yT and outside the mouth's columns are the plate's own pixels in every state. At the
corners G goes to 0, so the move fades out with no seam. Closed = the opening's darkest rows only (a dark lip line).

A drawn CLOSED smile (Friend A on S5-02): the open states are painted UNDER his own smile line in his own colours
(the dark inside, a hint of teeth on the widest), a lower ink line, skin below; corners closed.

Out: mouths/<face>-<state>.png (RGBA, plate px, box in mouths/boxes.json) and work/mouths-<face>.png (every state 6x).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S5/faces/make_mouths.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.ndimage import map_coordinates

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
FR = PROJ / "board" / "frames"
OUT = HERE / "mouths"
OUT.mkdir(exist_ok=True)

# face: plate, search box (x0, y0, x1, y1 plate px) around the drawn opening, lower lip thickness L and the stretch
# length S (plate px), states (name, fraction of the drawn opening)
OPEN = {
    "him02": dict(plate="S5-02", box=(286, 796, 342, 834), L=9, S=8,
                  states=[("closed", 0.0), ("slight", 0.25), ("aa", 0.6), ("o", 0.45)]),
    "him04": dict(plate="S5-04", box=(176, 932, 242, 982), L=10, S=10,
                  taper=False, states=[("small", 0.42), ("mid", 0.7), ("open", 1.0)]),
    "a04": dict(plate="S5-04", box=(500, 990, 584, 1046), L=10, S=11,
                taper=False, states=[("small", 0.42), ("mid", 0.7), ("open", 1.0)]),
    "b04": dict(plate="S5-04", box=(749, 970, 800, 1018), L=9, S=10,
                taper=False, states=[("mid", 0.82), ("open", 1.0)]),
}


def load(plate):
    return np.asarray(Image.open(FR / f"{plate}.png").convert("RGB"), np.float32)


def opening_mask(reg):
    """The drawn opening inside the search box: dark inside and ink, teeth (bright, grey), tongue (pink, low green)."""
    r, g, b = reg[..., 0], reg[..., 1], reg[..., 2]
    L = 0.3 * r + 0.59 * g + 0.11 * b
    sat = reg.max(2) - reg.min(2)
    dark = L < 105
    teeth = (L > 185) & (sat < 60)
    tongue = (g < 135) & (r - g > 65) & (b > 80)
    m = dark | teeth | tongue
    m = nd.binary_closing(m, np.ones((3, 3)), iterations=2)
    lab, n = nd.label(m)
    if n == 0:
        return m
    sizes = nd.sum(np.ones_like(L), lab, range(1, n + 1))
    m = lab == (np.argmax(sizes) + 1)
    return nd.binary_fill_holes(m)


def column_profile(m, taper=True):
    """per column: yT (first opening row), yB (last + 1), smoothed; 0 height where the mouth is not."""
    h, w = m.shape
    yT = np.full(w, np.nan)
    yB = np.full(w, np.nan)
    for x in range(w):
        ys = np.where(m[:, x])[0]
        if len(ys) >= 2:
            yT[x], yB[x] = ys.min(), ys.max() + 1
    ok = ~np.isnan(yT)
    xs = np.arange(w)
    G = np.where(ok, yB - yT, 0.0)
    xa, xb = xs[ok].min(), xs[ok].max()
    e = max(3.0, 0.2 * (xb - xa))                       # taper the opening toward both corners (no shear at a steep corner)
    u = np.clip(np.minimum(xs - xa, xb - xs) / e, 0, 1)
    if taper:
        G = G * (u * u * (3 - 2 * u))
    G = nd.gaussian_filter1d(G, 1.2)
    yTi = np.interp(xs, xs[ok], yT[ok])
    yTi = nd.gaussian_filter1d(yTi, 1.0)
    return yTi, G, ok


def remap(img, box, prof, f, L, S, closed_rows=2.0):
    """the plate region with the opening squeezed to f x G (f = 0: closed, the darkest `closed_rows`)."""
    x0, y0, x1, y1 = box
    pad = L + S + 4
    X0, Y0, X1, Y1 = x0 - 3, y0 - 3, x1 + 3, y1 + pad
    reg = img[Y0:Y1, X0:X1]
    h, w = reg.shape[:2]
    yT, G, ok = prof
    # profiles are in box coords: shift to region coords (3 px border)
    yTr = np.r_[np.full(3, yT[0]), yT, np.full(3, yT[-1])] + 3
    Gr = np.r_[np.zeros(3), G, np.zeros(3)]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    T = yTr[None, :].astype(np.float32)
    Gc = Gr[None, :].astype(np.float32)
    if f <= 0:
        g = np.minimum(Gc, closed_rows)
    else:
        g = np.maximum(f * Gc, np.minimum(Gc, closed_rows))
    D = Gc - g                                 # the lower lip rises by D
    B = T + Gc                                 # the plate's yB
    src = yy.copy()
    inside = (yy >= T) & (yy < T + g)
    if f <= 0:
        # closed: every row of the line samples the column's darkest row in the opening's top half (the upper ink)
        lum = reg @ np.array([0.3, 0.59, 0.11], np.float32)
        dr = np.zeros(w, np.float32)
        for x in range(w):
            a0 = int(round(yTr[x])); a1 = max(a0 + 1, int(round(yTr[x] + max(Gr[x] * 0.5, 1))))
            a1 = min(a1, h)
            if a0 < h:
                dr[x] = a0 + int(np.argmin(lum[a0:a1, x])) - yTr[x]
        src = np.where(inside, T + dr[None, :] + (yy - T) * 0.3, src)
    else:
        # squeeze the opening: the top (upper ink, teeth) keeps its rows, the rest is compressed
        top = np.minimum(Gc * 0.28, g * 0.5)
        u = yy - T
        s_in = np.where(u < top, u, top + (u - top) * (Gc - top) / np.maximum(g - top, 1e-3))
        src = np.where(inside, T + s_in, src)
    lip = (yy >= T + g) & (yy < B - D + L)
    src = np.where(lip, yy + D, src)
    st = (yy >= B - D + L) & (yy < B + L + S)
    k = (yy - (B - D + L)) / np.maximum(S + D, 1e-3)
    src = np.where(st, (B + L) + k * S, src)
    out = np.stack([map_coordinates(reg[..., c], [src, xx], order=1, mode="nearest") for c in range(3)], -1)
    moved = (np.abs(src - yy) > 0.01).astype(np.float32)
    alpha = nd.gaussian_filter(nd.binary_dilation(moved > 0, iterations=2).astype(np.float32), 0.8)
    return out, alpha, (X0, Y0)


def make_open(name, spec):
    img = load(spec["plate"])
    x0, y0, x1, y1 = spec["box"]
    m = opening_mask(img[y0:y1, x0:x1])
    prof = column_profile(m, spec.get("taper", True))
    tiles, boxes = [], {}
    for st, f in spec["states"]:
        out, a, (X0, Y0) = remap(img, spec["box"], prof, f, spec["L"], spec["S"])
        rgba = np.dstack([out, a * 255]).clip(0, 255).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").save(OUT / f"{name}-{st}.png")
        boxes[name] = [X0, Y0]
        reg = img[Y0:Y0 + out.shape[0], X0:X0 + out.shape[1]]
        tiles.append(reg * (1 - a[..., None]) + out * a[..., None])
    reg = img[Y0:Y0 + out.shape[0], X0:X0 + out.shape[1]]
    dbg = reg.copy()
    mm = np.zeros(reg.shape[:2], bool)
    mm[3:3 + m.shape[0], 3:3 + m.shape[1]] = m
    dbg[mm] = dbg[mm] * 0.4 + np.array([0, 255, 0]) * 0.6
    sheet = np.concatenate([reg, dbg] + tiles, 1)
    k = 6
    Image.fromarray(sheet.clip(0, 255).astype(np.uint8)).resize((sheet.shape[1] * k, sheet.shape[0] * k), Image.NEAREST) \
        .save(HERE / "work" / f"mouths-{name}.png")
    print(name, "opening px", int(m.sum()), "max G", round(float(prof[1].max()), 1))
    return boxes


# ---- Friend A on S5-02: open states painted under his drawn closed smile
A02 = dict(plate="S5-02", box=(596, 836, 652, 862))
A02_STATES = [("closed", 0.0), ("slight", 3.0), ("aa", 6.5), ("o", 5.0)]   # opening at the middle (plate px)


def make_a02():
    img = load("S5-02")
    x0, y0, x1, y1 = A02["box"]
    reg = img[y0:y1, x0:x1].copy()
    r, g, b = reg[..., 0], reg[..., 1], reg[..., 2]
    L = 0.3 * r + 0.59 * g + 0.11 * b
    line = L < 150                                  # his drawn smile line (ink, lighter toward the left)
    line = nd.binary_closing(line, np.ones((3, 3)))
    lab, n = nd.label(line)
    sizes = nd.sum(np.ones_like(L), lab, range(1, n + 1))
    line = lab == (np.argmax(sizes) + 1)
    h, w = reg.shape[:2]
    xs = np.where(line.any(0))[0]
    xa, xb = xs.min(), xs.max()
    ybot = np.array([np.where(line[:, x])[0].max() if line[:, x].any() else np.nan for x in range(w)])
    ok = ~np.isnan(ybot)
    ybot = np.interp(np.arange(w), np.arange(w)[ok], ybot[ok])
    ybot = nd.gaussian_filter1d(ybot, 1.5)
    ink = reg[line].mean(0)
    skin = np.median(reg[~nd.binary_dilation(line, iterations=3)], 0)
    inside_col = np.array([92, 38, 34], np.float32)     # the friends' drawn mouth inside (dark warm red)
    tongue_col = np.array([196, 104, 92], np.float32)
    teeth_col = np.array([242, 236, 226], np.float32)
    # the opening spans the middle 80% of the line; corners stay the drawn line
    xc0, xc1 = xa + 0.10 * (xb - xa), xb - 0.12 * (xb - xa)
    tiles = []
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for st, gmax in A02_STATES:
        out = reg.copy()
        a = np.zeros((h, w), np.float32)
        if gmax > 0:
            u = np.clip((xx - xc0) / (xc1 - xc0), 0, 1)
            prof = np.sin(np.pi * u) ** 0.8 * gmax * ((xx >= xc0) & (xx <= xc1))
            top = ybot[None, :] - 0.5
            depth = (yy - top) / np.maximum(prof, 1e-3)
            inm = (yy >= top) & (yy < top + prof)
            col = np.where((depth > 0.62)[..., None], tongue_col, inside_col)
            if st == "aa":
                col = np.where((depth < 0.22)[..., None] & (prof > 2.5)[..., None], teeth_col, col)
            lower = (yy >= top + prof - 0.2) & (yy < top + prof + 1.1) & (prof > 0.3)   # the lower ink line
            out = np.where(inm[..., None], col, out)
            out = np.where(lower[..., None], ink, out)
            a = nd.gaussian_filter((inm | lower).astype(np.float32), 0.6)
            out = reg * (1 - a[..., None]) + out * a[..., None]
            a = np.clip(a * 1.0, 0, 1)
        rgba = np.dstack([out, np.maximum(a, 0) * 255]).clip(0, 255).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").save(OUT / f"a02-{st}.png")
        tiles.append(out)
    sheet = np.concatenate([reg] + tiles, 1)
    Image.fromarray(sheet.clip(0, 255).astype(np.uint8)).resize((sheet.shape[1] * 8, sheet.shape[0] * 8), Image.NEAREST) \
        .save(HERE / "work" / "mouths-a02.png")
    print("a02 line x", xa, xb, "skin", skin.round(), "ink", ink.round())
    return {"a02": [x0, y0]}


def main():
    boxes = {}
    for k, v in OPEN.items():
        boxes.update(make_open(k, v))
    boxes.update(make_a02())
    (OUT / "boxes.json").write_text(json.dumps({k: {"xy": v, "plate": (OPEN[k]["plate"] if k in OPEN else "S5-02")}
                                                for k, v in boxes.items()}, indent=1))


if __name__ == "__main__":
    main()
