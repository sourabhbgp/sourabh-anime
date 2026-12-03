"""Extend a shot's counter downward with its own wood: reflect-tile a clean patch of counter, then crossfade the seam."""
import numpy as np
from scipy import ndimage as ndi


def wood_pad(img, pad, patch, seam=28):
    """img: HxWx3 float array. patch = (x0, x1, y0): clean counter columns x0..x1, rows y0..H. Returns (H+pad)xWx3."""
    H, W = img.shape[:2]
    x0, x1, y0 = patch
    p = img[y0:H, x0:x1]
    # tile with reflection in x and y until it covers W x pad (start with the bottom row mirrored: continuous at the seam)
    ph, pw = p.shape[:2]
    ny = pad // ph + 2; nx = W // pw + 2
    rows = []
    for j in range(ny):
        q = p[::-1] if j % 2 == 0 else p
        rows.append(q)
    col = np.concatenate(rows)[:pad]
    cols = []
    for i in range(nx):
        cols.append(col[:, ::-1] if i % 2 else col)
    tile = np.concatenate(cols, axis=1)[:, :W]
    tile = ndi.gaussian_filter(tile, (0.7, 0.7, 0))
    # seam: first rows follow the real last row's colour, fading into the tile (kills any step in the grain)
    last = ndi.gaussian_filter(img[H - 3:H].mean(0, keepdims=True), (0, 4, 0))
    a = np.clip(1 - np.arange(pad) / seam, 0, 1)[:, None, None]
    tile = tile * (1 - a * 0.7) + last * a * 0.7
    return np.concatenate([img, tile])
