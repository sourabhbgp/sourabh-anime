"""Shot 13 shadow lean (fix round 2): the shadow is a darkening map over the floor. ratio = plate / clean floor
(Codex removed the shadow, registered). A forward lean lengthens the shadow up the corridor: the head and shoulders
move up by D, the torso band stretches, legs stay. new = plate outside the shadow zone; inside: clean * warped ratio.
Room pixels never move; in-betweens are exact fractions of D."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import comp  # noqa: E402

EP = HERE.parent.parent
D13 = EP / "step2/shots/13"
PL = EP / "board/frames/S1-13.png"
ZONE = (280, 820, 700, 1672)


def load_clean():
    P = np.asarray(Image.open(PL).convert("RGB"), np.float32)
    Ei = Image.open(D13 / "raw/clean.png").convert("RGB").resize((941, 1672), Image.LANCZOS)
    Z = comp.zone_mask(P.shape, [ZONE])
    err, s, dx, dy = comp.register(P, np.asarray(Ei, np.float32), Z)
    E = np.asarray(comp.warp(Ei, s, dx, dy, (941, 1672)), np.float32)
    R = ndi.binary_dilation(Z, iterations=30) & ~ndi.binary_dilation(Z, iterations=4)
    for c in range(3):
        x, y = E[..., c][R], P[..., c][R]
        g = float(np.clip(np.linalg.lstsq(np.vstack([x, np.ones_like(x)]).T, y, rcond=None)[0][0], .85, 1.15))
        E[..., c] = E[..., c] * g + (y.mean() - g * x.mean())
    print("clean reg", round(err, 2), s, dx, dy)
    return P, np.clip(E, 1, 255)


def main(D=72, waist=None, shoulder=None, show=False):
    P, C = load_clean()
    x0, y0, x1, y1 = ZONE
    ratio = np.clip(P / C, 0, 1.0)
    rl = ratio.mean(2)
    sh = np.zeros(rl.shape, bool)
    sh[y0:y1, x0:x1] = rl[y0:y1, x0:x1] < 0.93
    sh = ndi.binary_opening(sh, iterations=2)
    lab, n = ndi.label(sh)
    sizes = ndi.sum(sh, lab, range(1, n + 1))
    sh = lab == (1 + int(np.argmax(sizes)))          # the boy's shadow only
    sh = ndi.binary_fill_holes(ndi.binary_closing(sh, iterations=3))
    ys, xs = np.nonzero(sh)
    top, bot = ys.min(), ys.max()
    print("shadow rows", top, bot, "cols", xs.min(), xs.max())
    if show:
        rows = sh.sum(1)
        for y in range(top, bot, 10):
            print(y, rows[y])
        return
    # ratio = 1 outside the shadow so warping drags no floor
    # median kills the 1-2 px tile lines inside the ratio (lines come from the static clean floor instead)
    cl = C.mean(2)
    lines = ndi.black_tophat(cl, size=7) > 6                     # thin dark tile lines in the clean floor
    pl_ = P.mean(2)
    pass
    lines = ndi.binary_dilation(lines, iterations=1) & ~ndi.binary_erosion(~sh, iterations=0)
    med = np.stack([ndi.median_filter(ratio[..., c], 9) for c in range(3)], -1)
    ratio = np.where(lines[..., None], med, ratio)
    soft = ndi.gaussian_filter(ndi.binary_dilation(sh, iterations=16).astype(np.float32), 3)[..., None]
    rmap = ratio * soft + (1 - soft)
    rmap = ndi.gaussian_filter(rmap, (0.6, 0.6, 0))
    H, W = rl.shape
    out = {}
    res = {}
    for k, frac in (("l0", 0.0), ("l1", 1 / 3), ("l2", 2 / 3), ("l3", 1.0)):
        d = D * frac
        yo = np.arange(H, dtype=np.float32)
        src = yo.copy()
        band = (yo >= shoulder - d) & (yo < waist)
        src[band] = waist - (waist - yo[band]) * (waist - shoulder) / (waist - shoulder + d)
        above = yo < shoulder - d
        src[above] = yo[above] + d
        Y = np.repeat(src[:, None], W, 1)
        X = np.repeat(np.arange(W, dtype=np.float32)[None], H, 0)
        warped = np.stack([ndi.map_coordinates(rmap[..., c], [Y, X], order=1, mode="nearest") for c in range(3)], -1)
        res[k] = (C * warped, warped)
    m = ndi.binary_dilation((res["l3"][1].mean(2) < 0.99) | (rmap.mean(2) < 0.99), iterations=10)
    a = ndi.gaussian_filter(m.astype(np.float32), 5)[..., None]
    for k, (new, _) in res.items():
        rgba = np.dstack([np.clip(new + .5, 0, 255), a[..., 0] * 255])
        Image.fromarray(np.uint8(rgba), "RGBA").save(D13 / "p" / f"{k}.png")
        print(k, "saved")


if __name__ == "__main__":
    if sys.argv[1:] == ["show"]:
        main(show=True)
    else:
        main(D=float(sys.argv[1]), waist=int(sys.argv[2]), shoulder=int(sys.argv[3]))
