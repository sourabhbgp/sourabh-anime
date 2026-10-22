"""align_patch.py <face.png> <cell.png> <out.png> <ref x0 y0 x1 y1 (unused, kept for the old CLI)> <ellipse cx cy rx ry>

Align a redrawn face cell (expression, blink, mouth) to face.png on everything OUTSIDE the edit ellipse, skin-match it,
save a feathered RGBA patch. Fast version (2026-10-22): the cell is resized once per scale, offsets are numpy slices.
The old scratch version resized inside the offset loops (54k LANCZOS resizes) and took 15+ minutes per patch."""
import sys
import numpy as np
from PIL import Image


def g(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def shifted(R, Wt, dx, dy):
    """R (w x w gray or rgb array) pasted centred on a Wt x Wt black canvas, offset by dx, dy (ints)."""
    w = R.shape[0]
    out = np.zeros((Wt, Wt) + R.shape[2:], np.float32)
    ox, oy = round((Wt - w) / 2 + dx), round((Wt - w) / 2 + dy)
    sx0, sy0 = max(0, -ox), max(0, -oy)
    dx0, dy0 = max(0, ox), max(0, oy)
    ww, hh = min(w - sx0, Wt - dx0), min(w - sy0, Wt - dy0)
    if ww > 0 and hh > 0:
        out[dy0:dy0 + hh, dx0:dx0 + ww] = R[sy0:sy0 + hh, sx0:sx0 + ww]
    return out


def mask(Wt, cx, cy, rx, ry, k):
    yy, xx = np.mgrid[0:Wt, 0:Wt]
    m = ((xx - cx * k) / (rx * k * 1.25)) ** 2 + ((yy - cy * k) / (ry * k * 1.25)) ** 2 > 1
    b = int(Wt * .08)
    m[:b] = m[-b:] = False
    m[:, :b] = m[:, -b:] = False
    return m


def search(cell, face, W, Wt, cx, cy, rx, ry, scales, offs):
    k = Wt / W
    m = mask(Wt, cx, cy, rx, ry, k)
    F = g(np.asarray(face.resize((Wt, Wt), Image.LANCZOS), np.float32))[m]
    best = None
    for s in scales:
        R = g(np.asarray(cell.resize((round(Wt * s),) * 2, Image.LANCZOS), np.float32))
        for dx, dy in offs:
            e = np.abs(shifted(R, Wt, dx * k, dy * k)[m] - F).mean()
            if best is None or e < best[0]:
                best = (e, s, dx, dy)
    return best


def main():
    face = Image.open(sys.argv[1]).convert('RGB')
    W = face.size[0]
    F = np.asarray(face, np.float32)
    cell = Image.open(sys.argv[2]).convert('RGB')
    cx, cy, rx, ry = map(float, sys.argv[8:12])
    coarse = [(dx, dy) for dx in range(-30 * 4, 31 * 4, 8) for dy in range(-30 * 4, 31 * 4, 8)]  # face px
    e, s, dx, dy = search(cell, face, W, 256, cx, cy, rx, ry, np.arange(0.75, 1.31, 0.01), coarse)
    fine = [(dx + a, dy + b) for a in range(-6, 7, 2) for b in range(-6, 7, 2)]
    e, s, dx, dy = search(cell, face, W, W, cx, cy, rx, ry, np.arange(s - 0.01, s + 0.011, 0.0025), fine)
    A = shifted(np.asarray(cell.resize((round(W * s),) * 2, Image.LANCZOS), np.float32), W, dx, dy)
    yy, xx = np.mgrid[0:W, 0:W]
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    ring = (d > 1.0) & (d < 1.6)
    A = A + (F[ring].mean(0) - A[ring].mean(0))
    alpha = np.clip((1.0 - d) / 0.3, 0, 1)
    Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha * 255]).astype(np.uint8), 'RGBA').save(sys.argv[3])
    print(f'scale {s:.4f} shift {dx:.0f},{dy:.0f} err {e:.2f}')


if __name__ == '__main__':
    main()
