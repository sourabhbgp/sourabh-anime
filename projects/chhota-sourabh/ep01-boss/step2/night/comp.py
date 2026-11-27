"""Register a Codex in-place edit to its plate and cut a feathered patch of ONLY the changed region inside a zone.

patch(plate, edit, zone, out_rgba)  zone = list of boxes (x0,y0,x1,y1) in plate pixels where change is allowed.
 1. registration: scale + shift search on grayscale OUTSIDE the zone (coarse at 1/4, then full-res refine)
 2. colour: per-channel gain/offset fitted on a ring around the zone (edit -> plate)
 3. matte: |edit - plate| inside the zone, thresholded, closed, holes filled, dilated, feathered; zero outside the zone
compose(plate, [patch...]) -> RGB image; outside every matte the plate's pixels are untouched (exact).
Run with python from .venv-parler (numpy, scipy, PIL)."""
import json
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi


def gray(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def zone_mask(shape, zone, pad=0):
    m = np.zeros(shape[:2], bool)
    for x0, y0, x1, y1 in zone:
        m[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad] = True
    return m


def warp(img, s, dx, dy, size):
    """img scaled by s about the centre then shifted by dx, dy; output size = plate size."""
    W, H = size
    # inverse map: output (x,y) <- input ((x - cx - dx)/s + cx, ...)
    cx, cy = W / 2, H / 2
    a = 1 / s
    return img.transform(size, Image.AFFINE, (a, 0, cx - (cx + dx) * a, 0, a, cy - (cy + dy) * a), Image.BICUBIC)


def register(P, E, Z):
    """P, E float arrays (H,W,3) same size; Z bool zone. Returns (s, dx, dy)."""
    H, W = P.shape[:2]
    keepf = ~ndi.binary_dilation(Z, iterations=12)
    best = None

    def level(k, scales, dxs, dys, best):
        w, h = W // k, H // k
        Ps = gray(np.asarray(Image.fromarray(np.uint8(P)).resize((w, h), Image.BILINEAR), np.float32))
        Es = Image.fromarray(np.uint8(np.clip(E, 0, 255))).resize((w, h), Image.BILINEAR)
        keep = np.asarray(Image.fromarray(keepf).resize((w, h), Image.NEAREST))
        b = max(4, 32 // k)
        keep = keep.copy()
        keep[:b] = keep[-b:] = False
        keep[:, :b] = keep[:, -b:] = False
        for s in scales:
            for dx in dxs:
                for dy in dys:
                    e = gray(np.asarray(warp(Es, s, dx / k, dy / k, (w, h)), np.float32))
                    err = float(np.mean(np.abs(e - Ps)[keep]))
                    if best is None or err < best[0]:
                        best = (err, s, dx, dy)
        return best

    best = level(2, [1.0], [0], [0], None)
    if best[0] > 6:  # Codex moved the picture: full search
        best = level(4, np.arange(0.97, 1.0301, 0.005), range(-24, 25, 4), range(-24, 25, 4), None)
    _, s0, dx0, dy0 = best
    best = (1e9,) + best[1:]
    best = level(2, np.arange(s0 - 0.004, s0 + 0.0041, 0.001), np.arange(dx0 - 4, dx0 + 4.1, 1),
                 np.arange(dy0 - 4, dy0 + 4.1, 1), best)
    _, s0, dx0, dy0 = best
    best = (1e9,) + best[1:]
    best = level(1, np.arange(s0 - 0.001, s0 + 0.0011, 0.0005), np.arange(dx0 - 1, dx0 + 1.1, 0.5),
                 np.arange(dy0 - 1, dy0 + 1.1, 0.5), best)
    return best


def patch(plate_path, edit_path, zone, out, thr=22, grow=6, feather=4, ring=30, full=False, report=True, edge=False):
    """edge=True: a zone touching the picture border is not feathered off at that border (no plate leak there)."""
    P = np.asarray(Image.open(plate_path).convert("RGB"), np.float32)
    H, W = P.shape[:2]
    Ei = Image.open(edit_path).convert("RGB")
    if Ei.size != (W, H):
        Ei = Ei.resize((W, H), Image.LANCZOS)
    Z = zone_mask(P.shape, zone)
    err, s, dx, dy = register(P, np.asarray(Ei, np.float32), Z)
    E = np.asarray(warp(Ei, s, dx, dy, (W, H)), np.float32)
    # colour match on a ring just outside the zone
    R = ndi.binary_dilation(Z, iterations=ring) & ~ndi.binary_dilation(Z, iterations=4)
    for c in range(3):
        x, y = E[..., c][R], P[..., c][R]
        A = np.vstack([x, np.ones_like(x)]).T
        g, o = np.linalg.lstsq(A, y, rcond=None)[0]
        g = float(np.clip(g, 0.85, 1.15))
        E[..., c] = E[..., c] * g + (np.mean(y) - g * np.mean(x))
    E = np.clip(E, 0, 255)
    d = np.abs(E - P).max(axis=2)
    d = ndi.gaussian_filter(d, 1.2)
    m = (d > thr) & Z
    if full:
        m = Z.copy()
    m = ndi.binary_closing(m, iterations=3)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_opening(m, iterations=1)
    # drop specks
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sizes >= 60)[0])
    m = ndi.binary_dilation(m, iterations=grow)
    a = ndi.gaussian_filter(m.astype(np.float32), feather)
    # hard zero outside the zone with a soft edge inside it
    zsoft = ndi.gaussian_filter(ndi.binary_erosion(Z, iterations=feather, border_value=1 if edge else 0)
                                .astype(np.float32), feather / 2, mode="nearest")
    a = np.minimum(a, zsoft)
    a[~Z] = 0
    rgba = np.dstack([E, a * 255]).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(out)
    if report:
        ys, xs = np.nonzero(a > 0.02)
        bb = (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None
        print(f"{out}: reg err {err:.2f} s {s:.3f} d ({dx:+.0f},{dy:+.0f}) matte px {int((a>0.5).sum())} bbox {bb}")
    return out


def compose(plate_path, patches, out=None):
    P = np.asarray(Image.open(plate_path).convert("RGB"), np.float32)
    for p in patches:
        q = np.asarray(Image.open(p).convert("RGBA"), np.float32)
        a = q[..., 3:4] / 255
        P = P * (1 - a) + q[..., :3] * a
    im = Image.fromarray(np.uint8(np.clip(P + 0.5, 0, 255)))
    if out:
        im.save(out)
    return im


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "patch":
        plate, edit, zone, out = sys.argv[2], sys.argv[3], json.loads(sys.argv[4]), sys.argv[5]
        kw = json.loads(sys.argv[6]) if len(sys.argv) > 6 else {}
        patch(plate, edit, zone, out, **kw)
    elif cmd == "compose":
        compose(sys.argv[2], sys.argv[4:], sys.argv[3])
