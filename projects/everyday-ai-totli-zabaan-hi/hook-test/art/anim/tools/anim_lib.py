"""In-between helpers: cut grids, register cells to keys, matte the moving part, QA.

Run with /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python (numpy, scipy, PIL; no cv2).
"""
import json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.optimize import minimize

ROOT = '/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/hook-test/art'


def load(p, mode='RGB'):
    return np.asarray(Image.open(p).convert(mode)).astype(np.float32)


def save(a, p):
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)


def cut_grid(path, cols, rows, white=235):
    """Split a ChatGPT grid on its white gutters. Returns list of RGB arrays, row-major."""
    g = load(path)
    H, W = g.shape[:2]
    bright = (g.min(-1) > white)

    def spans(prof, n, length):
        # gutters = runs where nearly the whole line is white
        is_gut = prof > 0.9
        cuts = []
        for k in range(1, n):
            c = int(round(k * length / n))
            lo, hi = c, c
            win = range(max(0, c - length // (3 * n)), min(length, c + length // (3 * n)))
            cand = [i for i in win if is_gut[i]]
            if cand:
                lo, hi = min(cand), max(cand) + 1
            cuts.append((lo, hi))
        edges = [0]
        for lo, hi in cuts:
            edges += [lo, hi]
        edges.append(length)
        out = [(edges[2 * i], edges[2 * i + 1]) for i in range(n)]
        return out

    xs = spans(bright.mean(0), cols, W)
    ys = spans(bright.mean(1), rows, H)
    cells = []
    for (y0, y1) in ys:
        for (x0, x1) in xs:
            c = g[y0:y1, x0:x1]
            # trim outer white border
            m = c.min(-1) < white
            rr = np.nonzero(m.mean(1) > 0.5)[0]
            cc = np.nonzero(m.mean(0) > 0.5)[0]
            if len(rr) and len(cc):
                c = c[rr[0]:rr[-1] + 1, cc[0]:cc[-1] + 1]
            cells.append(c)
    return cells


def resize(a, size):
    return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize(size, Image.LANCZOS)).astype(np.float32)


def gray(a):
    return a @ np.array([0.299, 0.587, 0.114], np.float32)


def edges(a, sigma=1.5):
    g = ndi.gaussian_filter(gray(a), sigma)
    return np.hypot(ndi.sobel(g, 0), ndi.sobel(g, 1))


def warp(a, s, tx, ty, out_shape, order=1):
    """out(y,x) = a((y-ty)/s, (x-tx)/s): scale about origin then translate."""
    H, W = out_shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sy = (yy - ty) / s
    sx = (xx - tx) / s
    if a.ndim == 2:
        return ndi.map_coordinates(a, [sy, sx], order=order, mode='nearest')
    return np.stack([ndi.map_coordinates(a[..., c], [sy, sx], order=order, mode='nearest') for c in range(a.shape[2])], -1)


def register(cell, key, static_mask, s0=None, step=4, t0=(0, 0)):
    """Fit scale+translation so warp(cell) matches key on static_mask (edge images). Coarse grid then Nelder-Mead.
    Returns (s, tx, ty, residual)."""
    H, W = key.shape[:2]
    ek = edges(key)
    ec = edges(cell)
    if s0 is None:
        s0 = W / cell.shape[1]
    sm = ndi.binary_erosion(static_mask, iterations=3)
    ek_s = ek[::step, ::step]
    m_s = sm[::step, ::step]

    def cost(p):
        s, tx, ty = p
        w = warp(ec, s / step, tx / step, ty / step, ek_s.shape)
        d = (w - ek_s)[m_s]
        return float(np.mean(np.abs(d)))

    best = None
    for ds in np.linspace(-0.08, 0.08, 9):
        for tx in range(t0[0] - 80, t0[0] + 81, 10):
            for ty in range(t0[1] - 80, t0[1] + 81, 10):
                c = cost((s0 * (1 + ds), tx, ty))
                if best is None or c < best[0]:
                    best = (c, s0 * (1 + ds), tx, ty)
    r = minimize(cost, best[1:], method='Nelder-Mead',
                 options={'xatol': 0.2, 'fatol': 1e-3, 'initial_simplex': np.array([
                     best[1:], [best[1] * 1.01, best[2], best[3]], [best[1], best[2] + 6, best[3]], [best[1], best[2], best[3] + 6]])})
    # refine at full res
    def cost_full(p):
        s, tx, ty = p
        w = warp(ec, s, tx, ty, ek.shape)
        return float(np.mean(np.abs((w - ek)[sm])))
    r2 = minimize(cost_full, r.x, method='Nelder-Mead',
                  options={'xatol': 0.1, 'fatol': 1e-4, 'initial_simplex': np.array([
                      r.x, [r.x[0] * 1.003, r.x[1], r.x[2]], [r.x[0], r.x[1] + 1.5, r.x[2]], [r.x[0], r.x[1], r.x[2] + 1.5]])})
    s, tx, ty = r2.x
    return float(s), float(tx), float(ty), float(r2.fun)


def color_match(src, ref, mask):
    """Gentle per-channel gain (median ratio on mask, clipped to +-10 %)."""
    out = src.copy()
    for c in range(3):
        a = src[..., c][mask]
        b = ref[..., c][mask]
        g = float(np.clip(np.median(b) / max(np.median(a), 1), 0.9, 1.1))
        out[..., c] = src[..., c] * g
    return np.clip(out, 0, 255)


def matte(frame, plate, roi, thr=38, close=6, min_area=1500, keep=None):
    """Moving-part matte: where frame differs from plate, inside roi. Returns float alpha 0..1."""
    d = np.abs(frame - plate).sum(-1)
    d = ndi.gaussian_filter(d, 1.0)
    m = (d > thr) & roi
    m = ndi.binary_closing(m, iterations=close)
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        ok = [i + 1 for i, s in enumerate(sizes) if s >= min_area]
        m = np.isin(lab, ok)
    m = ndi.binary_fill_holes(m)
    if keep is not None:
        m |= keep
    a = ndi.gaussian_filter(m.astype(np.float32), 1.2)
    a = np.clip((a - 0.15) / 0.7, 0, 1)
    return a


def comp(plate, layers):
    out = plate.copy()
    for rgba in layers:
        a = rgba[..., 3:4] / 255.0
        out = out * (1 - a) + rgba[..., :3] * a
    return out


def to_rgba(frame, alpha):
    return np.dstack([frame, alpha * 255])


def pair_stats(a_alpha, b_alpha, a_img, b_img, frame_w=1024):
    """Centroid shift (% of frame width), mask overlap (IoU), area change, changed-pixel fraction."""
    ma = a_alpha > 0.5
    mb = b_alpha > 0.5
    ca = np.array(ndi.center_of_mass(ma)) if ma.any() else np.zeros(2)
    cb = np.array(ndi.center_of_mass(mb)) if mb.any() else np.zeros(2)
    shift = float(np.hypot(*(ca - cb))) / frame_w * 100
    inter = (ma & mb).sum()
    union = (ma | mb).sum()
    iou = float(inter / union) if union else 1.0
    area = float(abs(ma.sum() - mb.sum()) / max(ma.sum(), 1))
    changed = float((np.abs(a_img - b_img).sum(-1) > 40).mean() * 100)
    return dict(shift_pct=round(shift, 2), iou=round(iou, 3), area_change=round(area, 3), changed_pct=round(changed, 2))


def warp_rs(a, s, rot, tx, ty, center, out_shape, order=1):
    """Rotate (deg) and scale about center, then translate."""
    H, W = out_shape
    cy, cx = center
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    th = np.deg2rad(rot)
    X = (xx - tx - cx) / s
    Y = (yy - ty - cy) / s
    sx = np.cos(th) * X + np.sin(th) * Y + cx
    sy = -np.sin(th) * X + np.cos(th) * Y + cy
    if a.ndim == 2:
        return ndi.map_coordinates(a, [sy, sx], order=order, mode='constant')
    return np.stack([ndi.map_coordinates(a[..., c], [sy, sx], order=order, mode='constant') for c in range(a.shape[2])], -1)


def fit_layer(src, dst, center, region=None, step=3):
    """Fit scale/rot/translation of RGBA layer src onto dst (alpha-weighted edges + alpha). Returns params, cost."""
    def feat(L):
        a = L[..., 3] / 255.0
        e = edges(L[..., :3] * a[..., None])
        return np.dstack([e / 40.0, a * 3])
    fs = feat(src)[::step, ::step]
    fd = feat(dst)[::step, ::step]
    c = (center[0] / step, center[1] / step)

    def cost(p):
        s, r, tx, ty = p
        w = warp_rs(fs, s, r, tx / step, ty / step, c, fd.shape[:2])
        return float(np.mean(np.abs(w - fd)))
    best = None
    for tx in range(-200, 201, 25):
        for ty in range(-200, 201, 25):
            v = cost((1, 0, tx, ty))
            if best is None or v < best[0]:
                best = (v, tx, ty)
    x0 = np.array([1.0, 0.0, best[1], best[2]])
    simplex = np.array([x0, x0 + [0.05, 0, 0, 0], x0 + [0, 4, 0, 0], x0 + [0, 0, 12, 0], x0 + [0, 0, 0, 12]])
    r = minimize(cost, x0, method='Nelder-Mead', options={'initial_simplex': simplex, 'xatol': 0.3, 'fatol': 1e-4, 'maxiter': 400})
    return r.x, r.fun


def skin_like(f):
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    return (r > 150) & (r - b > 50) & (g > 85) & (r > g) & (g > 0.58 * r)


def matte_skin(frame, plate, roi, thr=30, min_area=3000, extra=None):
    """Matte for hands: diff vs plate AND skin colour, grown over the outline, holes filled.
    extra: optional bool mask of non-skin parts that also belong to the layer (handset, cord)."""
    d = ndi.gaussian_filter(np.abs(frame - plate).sum(-1), 1.0)
    core = (d > thr) & skin_like(frame) & roi
    if extra is not None:
        core |= extra & roi
    core = ndi.binary_opening(core, iterations=1)
    lab, n = ndi.label(core)
    if n:
        sizes = ndi.sum(core, lab, range(1, n + 1))
        core = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= min_area])
    grown = ndi.binary_dilation(core, iterations=4) & (d > 18)
    m = ndi.binary_closing(core | grown, iterations=4)
    m = ndi.binary_fill_holes(m)
    a = ndi.gaussian_filter(m.astype(np.float32), 1.0)
    return np.clip((a - 0.2) / 0.6, 0, 1)


def chamfer(a_alpha, b_alpha, frame_w=1024):
    """Symmetric outline distance between two mattes: mean and 90th pct, in % of frame width."""
    ma = a_alpha > 0.5
    mb = b_alpha > 0.5
    if not ma.any() or not mb.any():
        return 0.0, 0.0
    ea = ma ^ ndi.binary_erosion(ma)
    eb = mb ^ ndi.binary_erosion(mb)
    da = ndi.distance_transform_edt(~eb)[ea]
    db = ndi.distance_transform_edt(~ea)[eb]
    d = np.concatenate([da, db])
    return float(d.mean() / frame_w * 100), float(np.percentile(d, 90) / frame_w * 100)


def split_components(alpha, seeds):
    """Split a matte into named parts by nearest seed point (y, x) of connected components."""
    m = alpha > 0.05
    lab, n = ndi.label(m)
    out = {k: np.zeros_like(alpha) for k in seeds}
    for i in range(1, n + 1):
        comp_ = lab == i
        cy, cx = ndi.center_of_mass(comp_)
        k = min(seeds, key=lambda k: (seeds[k][0] - cy) ** 2 + (seeds[k][1] - cx) ** 2)
        out[k][comp_] = alpha[comp_]
    return out


def local_color_match(src, ref, mask, sigma=25):
    """Low-frequency colour correction of src toward ref, estimated on mask (pixels that are background in both)."""
    m = mask.astype(np.float32)
    gm = ndi.gaussian_filter(m, sigma) + 1e-3
    out = src.copy()
    for c in range(3):
        rs = ndi.gaussian_filter(ref[..., c] * m, sigma) / gm
        ss = ndi.gaussian_filter(src[..., c] * m, sigma) / gm
        g = np.clip(rs / np.maximum(ss, 1), 0.8, 1.25)
        out[..., c] = src[..., c] * g
    return np.clip(out, 0, 255)
