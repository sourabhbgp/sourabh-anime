"""Draft 10: cut Papa's approved film-style head (media/art/v3/papa-end/K6-head.png) out of its flat warm wall.
Wall = quadratic colour field fitted on the wall (iterated from the border). Background = wall-like pixels
(residual < 14) connected to the top/left/right border, plus enclosed wall pockets between hair curls (wall-like
components not ringed by skin). Lower boundary: the K6 neck, collar and shirt are dropped (the K4 body keeps its own
neck and collar, see k6_compose.py): flood fill from the bottom edge over non-line pixels stops at the jaw line and
the cheek outlines; collar line art left over (dark pixels next to the dropped part and away from the skin) goes too.
Alpha is soft in a 1 px band at the wall boundary (residual 6..22) with the wall unmixed from the edge colour.
Writes video/build/k6/K6-rgba.png (straight alpha), K6-wall.npy, K6-masks.npz (fg)."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

PROJ = Path(__file__).resolve().parents[2]
SRC = PROJ / "media/art/v3/papa-end/K6-head.png"
OUT = PROJ / "video/build/k6"; OUT.mkdir(parents=True, exist_ok=True)

def basis(x, y): return np.stack([np.ones_like(x), x, y, x * x, x * y, y * y], -1)

def wall_fit(k, cut=1000):
    H, W = k.shape[:2]; yy, xx = np.mgrid[0:H, 0:W] / float(W)
    m = np.zeros((H, W), bool); m[:10] = 1; m[:cut, :10] = 1; m[:cut, -10:] = 1
    for _ in range(3):
        coef = np.linalg.lstsq(basis(xx[m], yy[m]), k[m], rcond=None)[0]
        bg = basis(xx, yy) @ coef; res = np.abs(k - bg).max(2)
        cand = res < 14; cand[cut:] = False
        lab, _ = ndimage.label(cand); bl = set(np.unique(np.r_[lab[0], lab[:cut, 0], lab[:cut, -1]])) - {0}
        m = ndimage.binary_erosion(np.isin(lab, list(bl)), iterations=2)
    return bg, res

def main():
    k = np.asarray(Image.open(SRC).convert("RGB")).astype(np.float32)
    H, W = k.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    bg, res = wall_fit(k)
    R, G, B = k[..., 0], k[..., 1], k[..., 2]; L = k.mean(2)
    skin = (R > 200) & (B < 62) & (R - B > 150) & (G < 152)
    dark = L < 75                                         # line art and dark hair (the chin shadow is lighter)
    cand = res < 14; cand[1150:] = False
    lab, _ = ndimage.label(cand); bl = set(np.unique(np.r_[lab[0], lab[:1150, 0], lab[:1150, -1]])) - {0}
    wall = np.isin(lab, list(bl))
    # enclosed wall pockets between hair curls: wall-coloured components (mean residual < 10.5) outside the face core
    pk, n = ndimage.label((res < 14) & ~wall & (yy < 1000))
    sz = ndimage.sum(np.ones_like(res), pk, range(1, n + 1)); mr = ndimage.mean(res, pk, range(1, n + 1))
    cm = ndimage.center_of_mass(np.ones_like(res), pk, range(1, n + 1))
    ids = [i + 1 for i in range(n) if sz[i] >= 10 and mr[i] < 10.5 and ((cm[i][1] - 650) / 250) ** 2 + ((cm[i][0] - 790) / 240) ** 2 > 1]
    wall |= np.isin(pk, ids); npk = len(ids)
    fg = ~wall
    # below the jaw: flood from the bottom edge over non-line pixels
    passable = ~dark & (yy > 880)
    lb, _ = ndimage.label(passable)
    low = np.isin(lb, list(set(np.unique(lb[-1])) - {0}))
    low |= ndimage.binary_dilation(low, iterations=1) & ~dark          # anti-aliased fringe
    fg &= ~low
    # leftover collar/shirt line art: dark pixels near the dropped part, farther than a line width from the skin
    dk = ndimage.distance_transform_edt(~(skin & ~low))
    dl = ndimage.distance_transform_edt(~(low | (wall & (yy > 900))))
    fg &= ~(dark & (dl < 30) & (dk > 9) & (yy > 900))
    fg &= ~((yy > 1000) & (np.abs(xx - 660) > 280))         # shirt shoulders
    for y in range(952, H):                                  # below the ears: only the run through the chin
        if not fg[y, 660]: fg[y] = False; continue
        l = 660
        while l > 0 and fg[y, l - 1]: l -= 1
        r = 660
        while r < W - 1 and fg[y, r + 1]: r += 1
        fg[y, :l] = False; fg[y, r + 1:] = False
    # largest component, plus separate hair curls above the jaw
    lab2, n = ndimage.label(fg, structure=np.ones((3, 3)))
    sz = ndimage.sum(fg, lab2, range(1, n + 1))
    big = 1 + int(np.argmax(sz)); keep = lab2 == big
    for i, s_ in enumerate(sz):
        if i + 1 != big and s_ >= 30 and np.nonzero(lab2 == i + 1)[0].max() < 900: keep |= lab2 == i + 1
    fg = keep
    # soft alpha (1 px band at the wall), wall unmixed
    a = fg.astype(np.float32)
    edge = fg & ~ndimage.binary_erosion(fg, iterations=1) & ndimage.binary_dilation(wall, iterations=1)
    a[edge] = np.clip((res[edge] - 6) / 16, 0, 1)
    lowedge = fg & ndimage.binary_dilation(low, iterations=1)
    a[lowedge] = np.minimum(a[lowedge], 0.85)
    al = np.clip(a, 1e-3, 1)[..., None]
    F = np.where(edge[..., None], (k - (1 - al) * bg) / al, k)
    F = np.clip(F, 0, 255)
    rgba = np.dstack([F, a * 255])
    Image.fromarray(np.clip(rgba + .5, 0, 255).astype(np.uint8), "RGBA").save(OUT / "K6-rgba.png")
    np.save(OUT / "K6-wall.npy", bg.astype(np.float32))
    np.savez_compressed(OUT / "K6-masks.npz", fg=fg, skin=skin)
    ys, xs = np.nonzero(fg)
    bot = [int(np.nonzero(fg[:, x])[0].max()) for x in (450, 560, 660, 760, 850)]
    print("fg bbox x %d-%d y %d-%d, %.1f %%, %d pockets; bottom at x 450/560/660/760/850: %s" % (
        xs.min(), xs.max(), ys.min(), ys.max(), 100 * fg.mean(), npk, bot))

if __name__ == "__main__":
    main()
