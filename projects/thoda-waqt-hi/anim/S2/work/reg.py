"""Find frame A as a sub-box of frame B (scale + offset), by normalised cross-correlation. Prints box % of B."""
import sys, numpy as np
from PIL import Image
from scipy import signal, ndimage as nd
def prep(x):
    x = nd.gaussian_filter(x, 1.0); return x - x.mean()
def find(a_path, b_path, s_lo, s_hi, step, f=0.5, region=None):
    A = Image.open(a_path).convert('L'); B = Image.open(b_path).convert('L')
    bw, bh = B.size
    Bs = np.asarray(B.resize((int(bw * f), int(bh * f))), float)
    best = None
    for s in np.arange(s_lo, s_hi + 1e-9, step):
        w, h = int(A.size[0] * f * s), int(A.size[1] * f * s)
        a = np.asarray(A.resize((w, h), Image.LANCZOS), float)
        if region is not None:  # only rows/cols fraction of A (e.g. background top)
            y0, y1, x0, x1 = region
            a = a[int(h*y0):int(h*y1), int(w*x0):int(w*x1)]
        a = prep(a); Bp = prep(Bs)
        if a.shape[0] > Bp.shape[0] or a.shape[1] > Bp.shape[1]: continue
        num = signal.fftconvolve(Bp, a[::-1, ::-1], mode='valid')
        e = signal.fftconvolve(Bp ** 2, np.ones_like(a), mode='valid')
        ncc = num / np.sqrt(e * (a ** 2).sum() + 1e-9)
        i = np.unravel_index(np.argmax(ncc), ncc.shape)
        if best is None or ncc[i] > best[0]:
            y, x = i
            if region is not None:
                y -= int(h * region[0]); x -= int(w * region[2])
            best = (float(ncc[i]), s, x / (bw * f) * 100, y / (bh * f) * 100)
    return best
if __name__ == '__main__':
    a, b, lo, hi, st = sys.argv[1:6]
    reg = tuple(map(float, sys.argv[6].split(','))) if len(sys.argv) > 6 else None
    print(find(a, b, float(lo), float(hi), float(st), region=reg))
