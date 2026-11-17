"""Thoda Waqt S3-01b mouths, v5 (Sourabh 2026-11-17 on v4: "the bottom has two lips").

v4's mouths were Codex cells pasted in a soft ellipse; each carried its own lower lip and the PLATE's lower lip (drawn
under the open mouth) still showed below it: lip + lip + chin. v5 makes all four mouths from the PLATE itself, so the
profile is the plate's own drawing (line weight, rim light, skin, the leaves behind):

  per column (face px, the 240 box at plate 210, 450): rows above the upper lip line stay; the plate's opening
  [yT, yB) (teeth, dark, tongue, lower line) is squeezed to g rows (the state's opening); the plate's ONE lower lip
  moves up as a block by G - g; the dip under it is stretched back down to the plate at yF (bg columns 203, above the
  grille rail; skin columns 236): the chin and everything below yF are the plate, untouched, in every state.

States: 0 closed (a dark line), 1 slight, 2 aa (the only one with a teeth hint), 3 o (shorter, rounder, no teeth).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/anim/S3/faces/lipsync/make_mouths_v5.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, binary_dilation, gaussian_filter

HERE = Path(__file__).resolve().parent
FACES = HERE.parent
PROJ = FACES.parents[2]
BOX = (210, 450, 240)
X0, X1, Y0, Y1 = 50, 162, 126, 239            # the region the remap may touch (face px)

# measured on the plate (face px): first row under the upper lip line, teeth rows under it, opening height
YT = ([100, 111, 112, 113, 120, 123, 126, 130, 135, 140, 144, 146], [142, 142, 139.5, 137, 137, 138, 139.5, 142, 145, 149, 150, 150])
TH = ([110, 111.5, 113, 121, 125, 127, 129], [0, 6, 6, 6, 3, 1.5, 0])


def gap(x):
    """the plate's opening height G at column x (18 at the front, 0 at the corner 144)."""
    u = np.clip((x - 120.0) / 24.0, 0, 1)
    return 18.0 * (1 - u ** 1.3)


YLE = 172.0                                   # the lower lip block [yB, YLE) moves rigidly; below it, the stretch
STATES = [  # name, front opening g0 (plate px), corner where the opening ends, teeth shown, source rows used (None: all)
    ("closed", 1.6, 144.0, False, 4.0),       # the black core only: a dark line
    ("slight", 3.2, 144.0, False, 8.0),
    ("aa", 7.5, 144.0, True, None),
    ("o", 5.5, 137.0, False, None),
]
RIM = ([111, 113.5, 130, 138], [0.0, 1.0, 1.0, 0.0])   # where the lower lip's lit top rim sits right under the opening
# its first 5 rows are shaded (it read as teeth on the closed mouth): see render()
LIP_FWD = (0.0, 14.0)    # (tried 4 px forward: a sharp spike at the lip top; off)
# the plate's upper lip overhangs: with the lower lip raised, a notch of leaves showed under the upper lip's line at the
# front (read as a hole on the closed mouth). The lower lip's FRONT rises E px more (x <= 109, fading out by x 117)
# so it meets the upper lip; open states keep the plate's own front gap.
E_FRONT = {"closed": 2.6, "slight": 1.0, "aa": 0.0, "o": 0.5}


def taper(x, xc):
    u = np.clip((x - 118.0) / (xc - 118.0), 0, 1)
    return 1 - u * u * (3 - 2 * u)


def _params(x, st):
    _, g0, xc, teeth, use = st
    yT = np.interp(x, *YT)
    side = np.clip((x - 58.0) / 47.0, 0, 1)                 # leaves left of the face: fade the move out slowly (no seam)
    side = side * side * (3 - 2 * side)
    G = gap(x) * side
    g = np.minimum(G, (0.45 + (g0 - 0.45) * taper(x, xc)) * (x < xc + 1)) * side
    g = np.where(x >= xc, np.minimum(G, 0.45 * np.clip((146 - x) / 2.0, 0, 1) * (xc > 140)), g)
    yB = yT + G
    th = 0.0 if teeth else np.interp(x, *TH)
    a = np.minimum(yT + th, yB)                             # opening source range [a, b)
    b = yB if use is None else np.minimum(a + use, yB)
    E = E_FRONT[st[0]] * (1 - np.clip((x - 109.0) / 8.0, 0, 1)) * side
    return yT, G, g, yB, a, b, E


def src_xy(x, y, st):
    """source (row, column) for target (x, y); x, y arrays (face px, continuous)."""
    yT, G, g, yB, a, b, E = _params(x, st)
    D = G - g + E                                           # the lower lip moves up by D
    yF = np.where(x < 117.5, 203.0, 236.0)
    yl = YLE - D                                            # target row where the stretch starts
    out = np.where((y < yT) & (G > 0.5), np.minimum(y, yT - 1.0), y)   # no blend with the teeth row under the line
    m1 = (y >= yT) & (y < yT + g)
    out = np.where(m1, a + (y - yT) / np.maximum(g, 1e-6) * (b - a), out)
    m2 = (y >= yT + g - E) & (y < yl)
    out = np.where(m2, y + D, out)
    m3 = (y >= yl) & (y < yF)
    out = np.where(m3, YLE + (y - yl) * (yF - YLE) / np.maximum(yF - yl, 1e-6), out)
    # the lower lip's top comes forward (closed lips meet; no hole of leaves under the upper lip at the front)
    u = np.clip((y - (yT + g)) / LIP_FWD[1], 0, 1)
    xw = 1 - np.clip((x - 118.0) / 12.0, 0, 1)
    dx = np.where(y >= yT + g - E, LIP_FWD[0] * (1 - u * u * (3 - 2 * u)) * xw, 0.0)
    return out, x + dx


def render(F, st, ss=16):
    """F: float face crop (240, 240, 3). Returns the remapped crop and the changed-pixel mask."""
    out = F.copy()
    ys, xs = np.mgrid[Y0:Y1, X0:X1].astype(np.float64)
    # single centre sample (cubic, crisp) where the mapping is a shift or stretch; box average of ss samples where it
    # squeezes (the opening)
    sy, sx = src_xy(xs, ys, st)
    centre = np.stack([map_coordinates(F[..., c], [sy, sx], order=3, mode="nearest") for c in range(3)], -1)
    acc = np.zeros_like(centre)
    cover = np.zeros(xs.shape)                              # share of the pixel inside the opening rows
    yT, G, g, *_, E = _params(xs, st)
    lo, hi = np.full(xs.shape, np.inf), np.full(xs.shape, -np.inf)
    for k in range(ss):
        yk = ys - 0.5 + (k + 0.5) / ss
        syk, sxk = src_xy(xs, yk, st)
        lo, hi = np.minimum(lo, syk), np.maximum(hi, syk)
        cover += ((yk >= yT) & (yk < yT + g)) / ss
        acc += np.stack([map_coordinates(F[..., c], [syk, sxk], order=1, mode="nearest") for c in range(3)], -1)
    acc /= ss
    squeeze = (hi - lo) > 1.6
    reg = np.where(squeeze[..., None], acc, centre)
    # shade the lower lip's lit top rim where it sits right under the opening (under the upper lip when closed)
    # (only where it is brighter than the shaded skin: the lower lip's dark edge line stays)
    tgt = F[200, 150] * 0.86
    lum = reg @ np.array([0.3, 0.59, 0.11])
    excess = np.clip((lum - tgt @ np.array([0.3, 0.59, 0.11])) / 30.0, 0, 1)
    w = np.interp(ys - (yT + g - E), [-0.5, 0, 1, 2, 3, 4, 5, 6], [0, 1, 1, 0.95, 0.8, 0.55, 0.25, 0]) * np.interp(xs, *RIM)
    reg += (tgt - reg) * (w * excess)[..., None]
    if st[0] == "closed":                                   # the closed mouth's opening is a line: no grey or teeth
        line = np.array([58.0, 28.0, 20.0])
        inside = np.clip((xs - 108.0) / 3.0, 0, 1)        # only inside the face, never over the leaves
        reg += (line - reg) * (np.clip(cover * 1.3, 0, 1) * (G > 2) * 0.85 * inside)[..., None]
    # the leaves left of the lips: rows were taken out under the upper lip, so the blurred leaves jump there (a faint
    # horizontal seam). Bridge it: each column is a straight blend from just under the upper lip's line to below.
    bridged = np.zeros(xs.shape, bool)
    for j in range(reg.shape[1]):
        x = X0 + j
        if x >= 104:
            break
        if G[0, j] < 0.3:
            continue
        top = max(yT[0, j] - 5.0, 133.0 + (x - 94.0) * 0.75 + 2.0 if x >= 94 else 0.0)
        bot = yT[0, j] + g[0, j] + 7.0
        r0, r1 = int(np.ceil(top)) - Y0, int(np.floor(bot)) - Y0
        if r1 - r0 < 2:
            continue
        k = np.linspace(0, 1, r1 - r0 + 1)[1:-1, None]
        fade = 1.0 if x < 101 else (104 - x) / 3.0
        reg[r0 + 1:r1, j] += ((reg[r0, j] * (1 - k) + reg[r1, j] * k) - reg[r0 + 1:r1, j]) * fade
        bridged[r0 + 1:r1, j] = True
    moved = (np.abs(sy - ys) > 1e-3) | (np.abs(sx - xs) > 1e-3) | bridged
    # the moved leaves (already blurred bokeh) get a light blur so the per-column move leaves no streaks; it fades out
    # before the lip outline (x 101 to 104) and at the edge of the moved area
    soft = np.stack([gaussian_filter(reg[..., c], 1.6) for c in range(3)], -1)
    wl = np.clip((104.0 - xs) / 3.0, 0, 1) * gaussian_filter(moved.astype(float), 1.5)
    wl = wl * (ys > 133.0 + (xs - 94.0) * 0.75 + 2.0)          # below the upper lip's outline only
    reg += (soft - reg) * wl[..., None]
    mask = np.zeros(F.shape[:2], bool)
    mask[Y0:Y1, X0:X1] = binary_dilation(moved, iterations=2)
    out[Y0:Y1, X0:X1] = np.where(moved[..., None] | squeeze[..., None], reg, F[Y0:Y1, X0:X1])
    return out, mask


def main():
    plate = Image.open(PROJ / "board/frames/S3-01b.png").convert("RGB")
    x, y, s = BOX
    F = np.asarray(plate.crop((x, y, x + s, y + s)), np.float64)
    outs, masks = [], []
    for st in STATES:
        o, m = render(F, st)
        outs.append(o)
        masks.append(m)
    mask = np.logical_or.reduce(masks)
    alpha = np.clip(gaussian_filter(binary_dilation(mask, iterations=2).astype(float), 1.0) * 1.6, 0, 1)
    alpha[mask] = 1.0
    info = []
    for i, (st, o) in enumerate(zip(STATES, outs)):
        rgba = np.dstack([np.clip(o + 0.5, 0, 255), alpha * 255]).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").save(FACES / "mouths" / f"mouth{i}.png")
        info.append(dict(mouth=i, name=st[0], opening_front_px=st[1], corner_x=st[2], teeth=st[3], rows=st[4]))
    (FACES / "mouths" / "box.json").write_text(json.dumps(dict(
        panel="S3-01b.png", box=list(BOX), method="v5: remap of the plate (make_mouths_v5.py), one lower lip, "
        "chin rows >= 203 (leaves) / 236 (skin) untouched", region=[X0, Y0, X1, Y1], mouths=info), indent=1))
    # check sheet: plate + 4 mouths, 4x around the mouth
    k, cx0, cy0, cx1, cy1 = 4, 78, 110, 168, 230
    tiles = [F] + outs
    sheet = Image.new("RGB", ((cx1 - cx0) * k * len(tiles) + 8 * (len(tiles) - 1), (cy1 - cy0) * k), (255, 255, 255))
    for j, t in enumerate(tiles):
        im = Image.fromarray(np.clip(t + 0.5, 0, 255).astype(np.uint8)).crop((cx0, cy0, cx1, cy1))
        sheet.paste(im.resize(((cx1 - cx0) * k, (cy1 - cy0) * k), Image.LANCZOS), (j * ((cx1 - cx0) * k + 8), 0))
    sheet.save(FACES / "work" / "mouth-v5-check.png")
    d = np.max([np.abs(outs[i] - outs[0]).max(-1) for i in range(1, 4)], axis=0)
    print("rows that differ between states:", np.where(d.max(1) > 2)[0].min(), "to", np.where(d.max(1) > 2)[0].max())
    print("rows >= 203 differ from plate (cols < 117):", float(np.abs(np.array(outs)[:, 203:, :117] - F[203:, :117]).max()))
    print("rows >= 236 differ from plate:", float(np.abs(np.array(outs)[:, 236:] - F[236:]).max()))


if __name__ == "__main__":
    main()
