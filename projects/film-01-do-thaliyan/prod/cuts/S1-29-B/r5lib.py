"""S1-29-B round 5: shared helpers (leaf warp, edges, paths) for r5a.py and r5b.py."""
import sys, os, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
from r1a import DR, T, D, A
R4 = T + 'r4/'; R5 = T + 'r5/'; os.makedirs(R5, exist_ok=True)
CR = [40, 6, 656, 930]; CW, CH = 416, 624; OFF = [(0, 3), (419, 3), (838, 3), (0, 627), (419, 627), (838, 627)]
SHUT, HINGE = 67.0, 625.0
def leaf(s): return np.asarray(Image.open(A + 'leaf-%s.png' % s), np.float32)
def edges(lf):
    a = lf[..., 3] > 128; e = np.full(a.shape[0], np.nan); hg = np.full(a.shape[0], np.nan)
    for y in range(a.shape[0]):
        xs = np.where(a[y])[0]
        if len(xs): e[y], hg[y] = xs.min(), xs.max()
    return e, hg
def warp(src, frac):
    """src leaf stretched so its free edge sits at SHUT + frac*(HINGE-SHUT), hinge fixed. ONE column map for all rows
    (planks stay vertical and parallel; the slope of the top and bottom edges scales with it). Round 5 first used a
    per-row map, which fanned the planks at the top (f14 to f19, f24)."""
    lf = leaf(src); e, hg = edges(lf); me, mh = np.nanmedian(e), np.nanmedian(hg) + 1; ne = SHUT + frac * (HINGE - SHUT)
    xs = np.arange(lf.shape[1], dtype=np.float32); sx = me + (xs - ne) * (mh - me) / (mh - ne); sx[xs > mh] = xs[xs > mh]
    out = cv2.remap(lf, sx.astype(np.float32)[None, :].repeat(lf.shape[0], 0), np.arange(lf.shape[0], dtype=np.float32)[:, None].repeat(lf.shape[1], 1),
                    cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    out[:, xs < ne - 1, 3] = np.where(sx[xs < ne - 1] < me - 1, 0, out[:, xs < ne - 1, 3]); return out
