#!/usr/bin/env python3
"""phones: find a drawn blank phone screen in a plate, fit its 4 corners (line fits on the region edge, rounded corners
ignored), and cut the front layer (the plate with the screen made transparent, fingers kept).
Run with .venv-parler/bin/python (numpy + scipy).
  fit(plate, seed, out_front) -> dict(corners_art, corners_frame, color)"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
from scipy.spatial import ConvexHull

def frame_k(w, h):
    K = max(1920 / w, 1080 / h); return K, (w * K - 1920) / 2, (h * K - 1080) / 2

def homography(src, dst):
    A = []; b = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    h = np.linalg.solve(np.array(A, float), np.array(b, float))
    return np.append(h, 1).reshape(3, 3)

def matrix3d(H):
    N = H / H[2, 2]
    v = [N[0, 0], N[1, 0], 0, N[2, 0], N[0, 1], N[1, 1], 0, N[2, 1], 0, 0, 1, 0, N[0, 2], N[1, 2], 0, 1]
    return "matrix3d(" + ",".join(f"{x:.9g}" for x in v) + ")"

def ui_matrix(corners_frame, W, H):
    """UI box W x H (css px, origin 0 0) onto the 4 frame corners TL TR BR BL."""
    return matrix3d(homography([(0, 0), (W, 0), (W, H), (0, H)], corners_frame))

def _line(pts):
    c = pts.mean(0); u, s, vt = np.linalg.svd(pts - c); d = vt[0]; n = np.array([-d[1], d[0]])
    return c, d, n

def _isect(l1, l2):
    (c1, d1, _), (c2, d2, _) = l1, l2
    A = np.array([d1, -d2]).T; t = np.linalg.solve(A, c2 - c1); return c1 + t[0] * d1

def region(img, seed, tol):
    a = np.asarray(img.convert("RGB")).astype(float)
    col = a[max(seed[1]-3,0):seed[1]+4, max(seed[0]-3,0):seed[0]+4].reshape(-1, 3).mean(0)
    d = np.sqrt(((a - col) ** 2).sum(2))
    lab, _ = ndi.label(d < tol)
    m = lab == lab[seed[1], seed[0]]
    return m, d, col

def fit(plate, seed, out_front=None, tol=34, soft=(26, 60), grow=2, trim=0.18, extra_holes=None, tl_hint=None):
    img = Image.open(plate).convert("RGBA"); w, h = img.size
    m, d, col = region(img, seed, tol)
    m = ndi.binary_fill_holes(m)
    ys, xs = np.nonzero(m ^ ndi.binary_erosion(m))
    Pall = np.c_[xs, ys].astype(float)
    hull = Pall[ConvexHull(Pall).vertices]
    # keep only edge points whose outside neighbour is the dark bezel (not a finger): sample 5 px along the outward normal
    lum = np.asarray(img.convert("L")).astype(float)
    sm = ndi.gaussian_filter(m.astype(float), 2.0); gy, gx = np.gradient(sm)
    g = np.hypot(gx[ys, xs], gy[ys, xs]) + 1e-9; nx, ny = -gx[ys, xs] / g, -gy[ys, xs] / g
    ox_ = np.clip((xs + 5 * nx).round().astype(int), 0, w - 1); oy_ = np.clip((ys + 5 * ny).round().astype(int), 0, h - 1)
    lscr = float(np.median(lum[m])); lo_ = lum[oy_, ox_]
    bez = (lo_ < min(lscr - 15, 90))
    P = Pall[bez] if bez.sum() > 100 else Pall
    # initial corners: shrink the convex hull to 4 vertices, each time dropping the vertex that loses the least area
    c = Pall.mean(0); H = [tuple(p) for p in hull]
    while len(H) > 4:
        best = None
        for i in range(len(H)):
            p0, p1, p2 = np.array(H[i - 1]), np.array(H[i]), np.array(H[(i + 1) % len(H)])
            area = abs((p1 - p0)[0] * (p2 - p0)[1] - (p1 - p0)[1] * (p2 - p0)[0]) / 2
            if best is None or area < best[0]: best = (area, i)
        H.pop(best[1])
    C0 = np.array(H, float)
    # order clockwise in image coords (y down), starting top-left (smallest x+y) unless a hint is given
    ang = np.arctan2(C0[:, 1] - c[1], C0[:, 0] - c[0]); C0 = C0[np.argsort(ang)]
    k = int(np.argmin(C0.sum(1))); C0 = np.roll(C0, -k, axis=0)
    C = C0
    for it in range(3):
        lines = []
        for i in range(4):
            a_, b_ = C[i], C[(i + 1) % 4]; e = b_ - a_; L = np.linalg.norm(e); e = e / L; n = np.array([-e[1], e[0]])
            if (c - a_) @ n > 0: n = -n                          # n points outward
            t = (P - a_) @ e; r = (P - a_) @ n
            sel = (t > trim * L) & (t < (1 - trim) * L) & (np.abs(r) < 0.12 * L)
            if sel.sum() < 10: sel = (t > 0.05 * L) & (t < 0.95 * L) & (np.abs(r) < 0.3 * L)
            pts, rr = P[sel], r[sel]
            pts = pts[rr > np.percentile(rr, 92) - 3.0]          # outermost edge only (fingers, notch lie inward)
            for _ in range(3):
                cc, dd, nn = _line(pts); res = (pts - cc) @ nn
                keep = np.abs(res - np.median(res)) < 2.0
                if keep.sum() < 8: break
                pts = pts[keep]
            lines.append(_line(pts))
        C = np.array([_isect(lines[(i - 1) % 4], lines[i]) for i in range(4)])
    if tl_hint is not None:                               # rotate the cyclic order so UI top-left is nearest the hint
        k = int(np.argmin(((C - np.array(tl_hint)) ** 2).sum(1))); C = np.roll(C, -k, axis=0)
    corners = list(C)
    K, ox, oy = frame_k(w, h)
    cf = [(float(x * K - ox), float(y * K - oy)) for x, y in corners]
    if out_front:
        lo, hi = soft
        alpha = np.clip((d - lo) / (hi - lo), 0, 1)
        inside = ndi.binary_dilation(m, iterations=grow)
        if extra_holes is not None: inside |= extra_holes
        A = np.where(inside, alpha, 1.0)
        A = np.where(ndi.binary_erosion(m, iterations=3), alpha, A)
        A = np.asarray(Image.fromarray((A * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)))
        arr = np.asarray(img).copy(); arr[..., 3] = A
        Image.fromarray(arr).save(out_front)
    return {"corners_art": [list(map(float, p)) for p in corners], "corners_frame": cf, "color": [float(x) for x in col], "size": [w, h]}

if __name__ == "__main__":
    plate, sx, sy = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print(json.dumps(fit(plate, (sx, sy), sys.argv[4] if len(sys.argv) > 4 else None), indent=1))
