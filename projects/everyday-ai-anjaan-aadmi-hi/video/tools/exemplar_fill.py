"""Exemplar-based inpainting (Criminisi et al. 2004, simplified) for the room behind Papa's old head.
fill(img, hole, source) -> img with hole filled by copying whole patches from source pixels; fill order by
confidence x data term (isophotes reaching the front first, so edges like the curtain's continue)."""
import numpy as np
from scipy import ndimage
from numpy.lib.stride_tricks import sliding_window_view

def fill(img, hole, source, P=9, search=70, seed=0, xsearch=None):
    img = img.astype(np.float32).copy(); H, W = hole.shape; r = P // 2
    hole = hole.copy(); conf = (~hole).astype(np.float32)
    g = ndimage.gaussian_filter(img.mean(2), 1.0)
    # candidate patch centres: whole patch inside source
    src_ok = ndimage.binary_erosion(source & ~hole, structure=np.ones((P, P)))
    while hole.any():
        front = hole & ndimage.binary_dilation(~hole)
        ys, xs = np.nonzero(front)
        # confidence term
        cs = ndimage.uniform_filter(conf, P)[ys, xs]
        # data term: isophote (perpendicular to gradient of known image) dot front normal
        gk = np.where(hole, 0, g)
        gy, gx = np.gradient(ndimage.gaussian_filter(gk, 1.0))
        ny, nx = np.gradient(ndimage.gaussian_filter((~hole).astype(np.float32), 1.5))
        nn = np.hypot(nx, ny) + 1e-6
        data = np.abs(-gy[ys, xs] * nx[ys, xs] / nn[ys, xs] + gx[ys, xs] * ny[ys, xs] / nn[ys, xs]) / 255.0 + 1e-3
        i = int(np.argmax(cs * data)); y, x = ys[i], xs[i]
        y0, y1, x0, x1 = max(y - r, 0), min(y + r + 1, H), max(x - r, 0), min(x + r + 1, W)
        tgt = img[y0:y1, x0:x1]; known = ~hole[y0:y1, x0:x1]
        # search window
        xs_ = search if xsearch is None else xsearch
        Y0, Y1 = max(y - search, r), min(y + search, H - r - 1); X0, X1 = max(x - xs_, r), min(x + xs_, W - r - 1)
        ph, pw = y1 - y0, x1 - x0; oy, ox = y - y0, x - x0
        sub = img[Y0 - oy:Y1 + (ph - oy), X0 - ox:X1 + (pw - ox)]
        win = sliding_window_view(sub, (ph, pw, 3))[:, :, 0]          # (ny, nx, ph, pw, 3)
        ok = src_ok[Y0:Y1 + 1, X0:X1 + 1][:win.shape[0], :win.shape[1]]
        if not ok.any():
            search *= 2
            if xsearch is not None: xsearch *= 2
            continue
        d = ((win - tgt[None, None]) ** 2 * known[None, None, :, :, None]).sum((2, 3, 4))
        d[~ok] = np.inf
        # small preference for nearby patches (keeps structure local)
        jy, jx = np.mgrid[0:d.shape[0], 0:d.shape[1]]
        d = d + 0.002 * ((jy + Y0 - y) ** 2 + (jx + X0 - x) ** 2) * known.sum()
        by, bx = np.unravel_index(np.argmin(d), d.shape)
        best = win[by, bx]
        m = hole[y0:y1, x0:x1]
        img[y0:y1, x0:x1][m] = best[m]
        conf[y0:y1, x0:x1][m] = cs[i]
        hole[y0:y1, x0:x1] = False
        g[y0:y1, x0:x1] = ndimage.gaussian_filter(img[y0:y1, x0:x1].mean(2), 1.0) if False else img[y0:y1, x0:x1].mean(2)
    return img
