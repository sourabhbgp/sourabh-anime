"""Shot 05 background kids laugh (fix round 2): each chosen kid's own silhouette (from the plate's colours: black
hair, grey shirt, skin of neck and ears) shifts DOWN a few px as one piece inside that silhouette, so the kid bobs
with the laugh; every pixel outside the silhouettes is the plate's (no wall, board or desk ever moves)."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

POLY = {"A": [(350, 610), (405, 608), (415, 650), (410, 675), (440, 692), (447, 748), (352, 748), (346, 700)],
        "B": [(490, 608), (570, 606), (574, 650), (571, 688), (598, 700), (598, 735), (560, 742), (520, 752),
              (470, 770), (455, 770), (458, 700), (488, 688), (484, 650)],
        "C": [(810, 626), (862, 626), (870, 660), (866, 688), (880, 700), (880, 735), (795, 735), (792, 700),
              (806, 688), (802, 660)]}


def masks(P):
    """hand-drawn silhouettes (the soft background kids have the wall's colours, so colour keys fail); kid A
    drops the small boy's crisp black hair in front of it."""
    from PIL import ImageDraw
    out = {}
    lum = P.mean(2)
    for k, pts in POLY.items():
        m = Image.new("L", (P.shape[1], P.shape[0]), 0)
        ImageDraw.Draw(m).polygon(pts, fill=255)
        m = np.asarray(m) > 0
        if k == "A":
            xx = np.arange(P.shape[1])[None, :]
            m &= ~ndi.binary_dilation((lum < 24) & (xx < 362), iterations=2)
        sat = P.max(2) - P.min(2)
        front = (sat > 55) | (lum > 175)          # the bully's crisp orange skin and white shirt stay in front
        m &= ~ndi.binary_dilation(front, iterations=4)
        out[k] = m
    return out


def bob(P, M, dy):
    """the kid's pixels taken from dy px above, inside its silhouette only; returns RGBA patch"""
    S = np.roll(P, dy, axis=0)
    a = ndi.gaussian_filter(ndi.binary_erosion(M, iterations=2).astype(np.float32), 2.0)
    a[~M] = 0
    return np.dstack([S, a * 255]).astype(np.uint8)


def make(plate, out_dir, sets):
    """sets: {name: {kid: dy}} -> out_dir/name.png (one patch per set)"""
    P = np.asarray(Image.open(plate).convert("RGB"), np.float32)
    M = masks(P)
    for name, kd in sets.items():
        acc = np.zeros(P.shape[:2] + (4,), np.float32)
        for k, dy in kd.items():
            q = bob(P, M[k], dy).astype(np.float32)
            a = q[..., 3:4] / 255
            acc[..., :3] = acc[..., :3] * (1 - a) + q[..., :3] * a
            acc[..., 3:4] = np.maximum(acc[..., 3:4], q[..., 3:4])
        Image.fromarray(acc.astype(np.uint8), "RGBA").save(f"{out_dir}/{name}.png")
    return M
