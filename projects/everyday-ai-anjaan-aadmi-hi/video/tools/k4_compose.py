"""Draft 9: Papa's ending poses composited onto K4-base, so the room never moves between poses.
For each pose: register the pose plate to K4-base on Papa's legs (similarity fit, k4_register.fit; the legs are the
part of Papa that never changes), find Papa's changed area (residual after registration, inside a zone), fill and
feather it, and paste only that onto K4-base. Head: palm and namaste keep the base head (their heads land within ~3 px
of it after the fit; the mouth patches are made for it). Tilt: the tilted head is cut out by its silhouette (the warm
wall is flood-filled from the border), rotated back by TILT_REDUCE degrees about its collar, put on the base collar,
and the base head it no longer covers is filled from the surrounding wall (diffusion fill). Then the shirt is shifted
toward F-v1's lighter lavender (mask: bluish shirt pixels in the torso zone, head and line art excluded).
Writes video/build/k4/K4c-<pose>.png (K4-base size), K4c-<pose>-area.png (where it differs from K4c-base), face.json
(per pose: affine crop px -> plate px for the mouth and eye patches)."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))
from k4_register import load, warp, OUT

CROP_XY = (310, 295)                       # K4-face-crop.png = K4-base (310, 295, 590, 585)
LEGS_FIT = {"palm": (0.114, 0.083, 1.0, -0.004), "namaste": (19.054, 38.321, 1.032, 0.406),
            "paperup": (18.509, 36.82, 1.033, 0.416), "tilt": (25.121, -6.531, 1.02, 0.619)}
ZONE = {"palm": (130, 600, 480, 1020), "namaste": (150, 470, 790, 1040), "paperup": (80, 240, 830, 1060)}
TILT_REDUCE = 10.0                         # degrees taken off K4-tilt's ~18 deg head tilt (leaves ~8)
# landmarks (plate px, read off zoomed grids): pupils L, R, nose tip, mouth centre, chin
LM_BASE = np.array([(419, 451), (483, 444), (455, 479), (456, 506), (457, 547)], float)
LM_TILT = np.array([(382, 493), (432, 467), (427, 508), (425, 530), (437, 565)], float)   # raw K4-tilt
COLLAR_BASE = np.array([462.0, 590.0])
COLLAR_TILT_RAW = np.array([420.0, 590.0])

def pad(p, H, W):
    P = np.zeros((H, W, 3), np.float32); h, w = min(H, p.shape[0]), min(W, p.shape[1]); P[:h, :w] = p[:h, :w]
    if h < H: P[h:, :w] = p[h - 1:h, :w]
    return P

def fwd(p, xy, H, W):
    """where raw pose pixel xy lands after warp(.., p): dst = s R (src - c) + c + t."""
    tx, ty, s, r = p; a = np.deg2rad(r); c = np.array([W / 2, H / 2])
    v = np.asarray(xy, float) - c
    R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])      # x, y order (y down)
    return (s * (R @ v.T)).T + c + np.array([tx, ty])

def feather(m, grow, sigma):
    m = ndimage.binary_dilation(m, iterations=grow) if grow > 0 else m
    return np.clip(ndimage.gaussian_filter(m.astype(np.float32), sigma) * 1.0, 0, 1)

def changed_area(base, reg, zone, thr=24):
    d = ndimage.gaussian_filter(np.abs(reg - base).mean(2), 2.0)
    x0, y0, x1, y1 = zone; m = np.zeros(d.shape, bool); m[y0:y1, x0:x1] = d[y0:y1, x0:x1] > thr
    m = ndimage.binary_closing(m, iterations=6); m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > 800])
    return m

def head_mask(img, box, xmin=0):
    """Head + neck silhouette in img (plate px): everything inside box not reachable from the box's top/left/right
    edges over warm, bright wall pixels; the component at the box centre, holes filled."""
    x0, y0, x1, y1 = box; c = img[y0:y1, x0:x1]; R, G, B = c[..., 0], c[..., 1], c[..., 2]; L = c.mean(2)
    bgc = (R > 150) & (R - B > 70) & (L > 115)
    if xmin > x0: bgc[:, :xmin - x0] = True
    lab, _ = ndimage.label(bgc)
    border = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}
    bg = ndimage.binary_opening(np.isin(lab, list(border)), iterations=1)
    fg = ndimage.binary_opening(~bg, iterations=2)
    lab2, _ = ndimage.label(fg)
    k = lab2[(y1 - y0) // 2, (x1 - x0) // 2]
    out = np.zeros(img.shape[:2], bool); out[y0:y1, x0:x1] = ndimage.binary_fill_holes(lab2 == k)
    return out

def diffuse_fill(img, hole, iters=1500):
    """Fill hole pixels from their surroundings (multi-scale diffusion, coarse first)."""
    out = img.copy()
    ys, xs = np.nonzero(hole); y0, y1, x0, x1 = ys.min() - 20, ys.max() + 21, xs.min() - 20, xs.max() + 21
    sub, hm = out[y0:y1, x0:x1], hole[y0:y1, x0:x1]
    known = ~hm
    est = sub.copy(); est[hm] = sub[known].mean(0)
    for s in (16, 8, 4, 2, 1):                       # coarse to fine: normalised convolution
        w = ndimage.gaussian_filter(known.astype(np.float32), s)
        for k in range(3):
            v = ndimage.gaussian_filter(np.where(known, sub[..., k], 0), s) / np.maximum(w, 1e-4)
            est[..., k] = np.where(hm & (w > 0.02), v, est[..., k])
    for _ in range(iters // 10):
        for k in range(3):
            sm = ndimage.uniform_filter(est[..., k], 3)
            est[..., k] = np.where(hm, sm, sub[..., k])
    out[y0:y1, x0:x1] = est
    return out

def sim_from_points(src, dst):
    """least-squares similarity (x, y): dst = A src + t, A = [[a, -b], [b, a]]. Returns 2x3."""
    n = len(src); M = np.zeros((2 * n, 4)); v = np.zeros(2 * n)
    M[0::2] = np.c_[src[:, 0], -src[:, 1], np.ones(n), np.zeros(n)]; v[0::2] = dst[:, 0]
    M[1::2] = np.c_[src[:, 1], src[:, 0], np.zeros(n), np.ones(n)]; v[1::2] = dst[:, 1]
    a, b, tx, ty = np.linalg.lstsq(M, v, rcond=None)[0]
    return np.array([[a, -b, tx], [b, a, ty]])

def rot_about(theta_deg, piv_src, piv_dst):
    a = np.deg2rad(theta_deg); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    return np.c_[R, np.asarray(piv_dst) - R @ np.asarray(piv_src)]

def compose(A2, B2):          # (A2 o B2): first B2 then A2
    A = np.vstack([A2, [0, 0, 1]]); B = np.vstack([B2, [0, 0, 1]]); return (A @ B)[:2]

def apply_affine(img, A2, shape, order=1):
    """out(dst) = img(A^-1 dst); A2 maps src (x, y) -> dst (x, y)."""
    Ai = np.linalg.inv(np.vstack([A2, [0, 0, 1]]))
    M = np.array([[Ai[1, 1], Ai[1, 0]], [Ai[0, 1], Ai[0, 0]]]); off = np.array([Ai[1, 2], Ai[0, 2]])
    ch = img if img.ndim == 3 else img[..., None]
    o = np.stack([ndimage.affine_transform(ch[..., k], M, offset=off, output_shape=shape, order=order, mode="nearest")
                  for k in range(ch.shape[2])], -1)
    return o if img.ndim == 3 else o[..., 0]

def shirt_shift(img, head, strength=0.9):
    """Shift the bluish shirt toward F-v1's lighter lavender: per-channel piecewise-linear map through the shirt's
    5/50/95 % levels (K4 -> F-v1, measured), weighted by how bluish the pixel is and faded out on dark line art."""
    k4 = np.array([[43, 42, 69], [79, 74, 105], [88, 83, 112]], np.float32)
    fv = np.array([[78, 75, 108], [160, 147, 190], [168, 155, 197]], np.float32)   # F-v1 levels, nudged bluer and ~8 % lighter
    R, G, B = img[..., 0], img[..., 1], img[..., 2]; L = img.mean(2)
    blu = np.clip(((B - np.maximum(R, G)) - 8) / 14, 0, 1) * np.clip((L - 32) / 14, 0, 1) * np.clip((R - 25) / 10, 0, 1)
    zone = np.zeros(L.shape, np.float32); zone[480:1060, 120:800] = 1
    zone = ndimage.gaussian_filter(zone, 6) * (1 - feather(head, 4, 2.0))
    w = ndimage.gaussian_filter(blu, 0.8) * zone * strength
    out = img.copy()
    for k in range(3):
        xs = np.r_[0, k4[:, k], 255]; ys = np.r_[0, fv[:, k], 255]
        mapped = np.interp(img[..., k], xs, ys)
        out[..., k] = img[..., k] + w * (mapped - img[..., k])
    return out, w

def base_head_mask(base):
    """K4-base head + hair + chin + neck to the collar (plate px). Flood fill of the room from the box border, blocked
    by line art (L < 90); the chin and neck below the mouth line are added as ellipses."""
    x0, y0, x1, y1 = 300, 280, 620, 640
    c = base[y0:y1, x0:x1]; line = c.mean(2) < 90; line = ndimage.binary_closing(line, iterations=1) | line
    lab, _ = ndimage.label(~line)
    border = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ndimage.binary_fill_holes(~np.isin(lab, list(border)))
    lab2, _ = ndimage.label(fg); fg = lab2 == lab2[480 - y0, 450 - x0]
    m = np.zeros(base.shape[:2], bool); m[y0:y1, x0:x1] = fg
    yy, xx = np.mgrid[0:base.shape[0], 0:base.shape[1]]
    m |= (((xx - 457) / 58.0) ** 2 + ((yy - 520) / 34.0) ** 2) <= 1          # jaw and chin
    m |= (((xx - 460) / 44.0) ** 2 + ((yy - 568) / 30.0) ** 2) <= 1          # neck
    m = ndimage.binary_dilation(m, iterations=1)
    # convex hull per row band: the line-art flood loses the cheeks at mouth height (gaps in the outline)
    from scipy.spatial import ConvexHull
    from matplotlib.path import Path as MPath
    ys, xs = np.nonzero(m[:560]); pts = np.c_[xs, ys]
    hull = MPath(pts[ConvexHull(pts).vertices])
    yy, xx = np.mgrid[280:560, 300:620]
    inside = hull.contains_points(np.c_[xx.ravel(), yy.ravel()]).reshape(yy.shape)
    m[280:560, 300:620] |= inside
    return m

TILT_DEG = 12.0                            # crown toward screen right (K4-tilt's own head is off-model: black hair,
                                           # bigger eyes, and does not cut out cleanly; see the report)
PIVOT = (455.0, 430.0)                     # head centre: the head turns in place, so almost nothing behind it is uncovered
BEND = (470.0, 566.0)                      # full rotation above y 470 (cheeks), none from the neck down: jaw and neck bend

def bend_head(img, theta, shape):
    """Rotate about PIVOT by theta * f(y), f = 1 above BEND[0], 0 below BEND[1] (smooth). Inverse-mapped per pixel."""
    H, W = shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    f = np.clip((BEND[1] - yy) / (BEND[1] - BEND[0]), 0, 1); f = f * f * (3 - 2 * f)
    a = -np.deg2rad(theta) * f
    dx, dy = xx - PIVOT[0], yy - PIVOT[1]
    sx = PIVOT[0] + dx * np.cos(a) - dy * np.sin(a); sy = PIVOT[1] + dx * np.sin(a) + dy * np.cos(a)
    ch = img if img.ndim == 3 else img[..., None]
    o = np.stack([ndimage.map_coordinates(ch[..., k], [sy, sx], order=1, mode="nearest") for k in range(ch.shape[2])], -1)
    return o if img.ndim == 3 else o[..., 0]

def make_tilt(img, head_b, deg=None):
    """Tilt pose from a base-like plate (any mouth/eye patch already pasted): the head bent about its centre."""
    H, W = img.shape[:2]
    yy = np.arange(H)[:, None]
    hole = ndimage.binary_dilation(head_b, iterations=6); hole[578:] = False
    nohead = diffuse_fill(img, hole)                                          # head-less wall, sampled outside the head only
    # beside the jaw and neck (y 460-578) the reveals are thin slivers between line art and the collar: extend the
    # nearest outside pixel sideways instead (diffusion would mix the dark jaw line in as a grey smudge)
    cx = int(PIVOT[0])
    for y in range(460, 578):
        xs = np.nonzero(hole[y])[0]
        if not len(xs): continue
        L, R = xs.min(), xs.max()
        lv, rv = img[y, max(L - 2, 0)], img[y, min(R + 2, W - 1)]
        nohead[y, L:cx] = lv; nohead[y, cx:R + 1] = rv
    hm = ndimage.binary_dilation(head_b, iterations=2); hm[590:] = False       # outline included
    deg = TILT_DEG if deg is None else deg
    rh = bend_head(img, deg, (H, W)); rm = bend_head(hm.astype(np.float32), deg, (H, W))
    a = np.clip(ndimage.gaussian_filter(rm, 0.8), 0, 1)[..., None]
    under = np.where((yy >= 578)[..., None], img, nohead)
    return under * (1 - a) + rh * a

def main():
    base = load("base"); H, W = base.shape[:2]
    head_b = base_head_mask(base)
    hole = ndimage.binary_dilation(head_b, iterations=6); hole[578:] = False
    nohead = diffuse_fill(base, hole)
    np.save(OUT / "base-headmask.npy", head_b)
    crop2plate = np.array([[1, 0, CROP_XY[0]], [0, 1, CROP_XY[1]]], float)
    face = {"base": crop2plate, "palm": crop2plate, "namaste": crop2plate}
    comps, heads = {"base": base}, {"base": head_b, "palm": head_b, "namaste": head_b}
    yy, xx = np.mgrid[0:H, 0:W]
    # palm
    reg = warp(pad(load("palm"), H, W), LEGS_FIT["palm"], (H, W))
    m = changed_area(base, reg, ZONE["palm"]) & ~ndimage.binary_dilation(head_b, iterations=2)
    a = feather(m, 4, 2.5)[..., None]; comps["palm"] = base * (1 - a) + reg * a
    # namaste: body only (y >= 575, plus the hands' column up to the chin); never the lamp, cabinet or window
    reg = warp(pad(load("namaste"), H, W), LEGS_FIT["namaste"], (H, W))
    allow = (yy >= 575) | ((xx >= 380) & (xx <= 545) & (yy >= 540))
    m = changed_area(base, reg, ZONE["namaste"]) & allow & ~ndimage.binary_dilation(head_b, iterations=2)
    a = feather(m, 3, 2.0) * np.clip((yy - 570) / 6.0, 0, 1).astype(np.float32)
    a = np.maximum(a, feather(m & (yy < 580), 2, 1.5) * ((xx >= 378) & (xx <= 547)))[..., None]
    comps["namaste"] = base * (1 - a) + reg * a
    # paperup: paper, hands and lap from the pose, inside an envelope a few px around the paper; the base head above
    # the paper is replaced by the head-less wall fill
    reg = warp(pad(load("paperup"), H, W), LEGS_FIT["paperup"], (H, W))
    env = np.zeros((H, W), bool); env[328:1070, 95:840] = True
    m = changed_area(base, reg, (95, 328, 840, 1070), thr=20) & env
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=10))
    a = feather(m, 2, 1.5)[..., None]
    comps["paperup"] = nohead * (1 - a) + reg * a
    heads["paperup"] = np.zeros_like(head_b)
    # tilt: the base head (and its mouth/eye patches) rotated about the neck
    A = rot_about(TILT_DEG, PIVOT, PIVOT)
    comps["tilt"] = make_tilt(base, head_b)
    heads["tilt"] = bend_head(head_b.astype(np.float32), TILT_DEG, (H, W)) > 0.5
    face["tilt"] = crop2plate          # the build pastes on K4c-base and bends (make_tilt): patches follow the head exactly
    final = {}
    for n, im in comps.items():
        sh, w = shirt_shift(im, heads[n] | head_b)
        final[n] = sh
        Image.fromarray(np.clip(sh + .5, 0, 255).astype(np.uint8)).save(OUT / f"K4c-{n}.png")
    for n in final:
        if n == "base": continue
        d = np.abs(final[n] - final["base"]).max(2) > 0.5
        Image.fromarray((d * 255).astype(np.uint8)).save(OUT / f"K4c-{n}-area.png")
        ys, xs = np.nonzero(d); print(n, "differs from base in x %d-%d y %d-%d (%.1f %%)" % (xs.min(), xs.max(), ys.min(), ys.max(), 100 * d.mean()))
    (OUT / "face.json").write_text(json.dumps({k: np.asarray(v).tolist() for k, v in face.items()}, indent=1))

if __name__ == "__main__":
    main()
