"""S3-07b eyes: lids, lashes, brows, eye outline = S3-07a exactly; only the iris + pupil + highlight slide to
picture right (toward Friend A) inside the unchanged opening.

Method (per eye, per row inside the opening span [xl, xr] of 07a): the left white [xl, il) is stretched to
[xl, il+dx) (keeps its row shading), the iris and what follows it is copied dx px right, and anything pushed past
xr is clipped by the outer corner (the lid line pixels themselves are never written).
07b is 07a with only the eye band changed (checked: identical outside y 753-840, x 185-364), so the base is
07b with 07a's band pasted back, i.e. 07a.

Run: python iris_slide.py <07a.png> <07b.png> <out.png> <workdir>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

# rows: y -> (xl, il, ir, xr)  opening left edge, iris first px, iris last px, opening right edge (inclusive).
# Measured from 07a luminance/saturation grids (gold eye = picture-left = his right eye).
# Per row: left white [xl, il) stretched to [xl, il+dx); iris [il, ir] copied dx right; right white [ir+1, xr]
# squeezed into [ir+dx+1, xr], or clipped by the corner when the iris reaches it. Pixels outside [xl, xr]
# (lid lines, lashes, skin) are never written.
GOLD = dict(dx=4, rows={
    801: (212, 222, 242, 242), 802: (213, 222, 242, 242), 803: (213, 222, 242, 242), 804: (214, 222, 242, 242),
    805: (214, 222, 239, 242), 806: (215, 222, 239, 242), 807: (217, 222, 239, 242), 808: (219, 222, 238, 242),
    809: (221, 223, 238, 242),
})
BROWN = dict(dx=6, rows={
    802: (293, 293, 315, 316), 803: (287, 293, 310, 316), 804: (287, 293, 310, 316), 805: (287, 293, 309, 315), 806: (287, 293, 309, 314),
    807: (286, 293, 308, 313), 808: (287, 293, 307, 312), 809: (288, 293, 306, 310), 810: (291, 293, 306, 308),
})


def resample(row, s0, s1, n):
    """n samples spread linearly over src [s0, s1] (inclusive)."""
    if n <= 0:
        return np.zeros((0, 3))
    if s1 <= s0:
        return np.repeat(row[s0:s0 + 1], n, axis=0)
    xs = np.linspace(s0, s1, n)
    i0 = np.floor(xs).astype(int); f = (xs - i0)[:, None]; i1 = np.minimum(i0 + 1, s1)
    return row[i0] * (1 - f) + row[i1] * f


def slide(img, eye):
    out = img.copy()
    dx = eye["dx"]
    for y, (xl, il, ir, xr) in eye["rows"].items():
        row = img[y].astype(float)
        out[y, xl:il + dx] = resample(row, xl, il - 1, il + dx - xl)          # left white, stretched
        for x in range(il + dx, min(ir + dx, xr) + 1):                        # iris, moved (clipped at xr)
            out[y, x] = row[x - dx]
        if ir + dx < xr:                                                       # right white, squeezed
            out[y, ir + dx + 1:xr + 1] = resample(row, ir + 1, xr, xr - ir - dx)
    return out


def main():
    a_p, b_p, out_p, work = map(Path, sys.argv[1:5])
    a = np.asarray(Image.open(a_p).convert("RGB")).astype(float)
    b = np.asarray(Image.open(b_p).convert("RGB")).astype(float)
    base = b.copy()
    y0, y1, x0, x1 = 753, 841, 185, 365          # 07b's changed band: put 07a's pixels back
    base[y0:y1, x0:x1] = a[y0:y1, x0:x1]
    assert np.abs(base - a).max() == 0, "07b differs from 07a outside the eye band"
    res = slide(slide(base, GOLD), BROWN)
    res8 = np.clip(np.round(res), 0, 255).astype(np.uint8)
    Image.fromarray(res8).save(out_p)
    # iris-only eye band for the builder (07b plate px), plus its mask of changed pixels
    band = (740, 860, 180, 380)                   # y0, y1, x0, x1
    Image.fromarray(res8[band[0]:band[1], band[2]:band[3]]).save(work / "eyeband_07b_y740_x180.png")
    changed = (np.abs(res8.astype(int) - a.astype(int)).max(2) > 0)
    Image.fromarray((changed[band[0]:band[1], band[2]:band[3]] * 255).astype(np.uint8)).save(
        work / "eyeband_07b_mask_y740_x180.png")
    ys, xs = np.nonzero(changed)
    print("changed px", changed.sum(), "y", ys.min(), ys.max(), "x", xs.min(), xs.max())


if __name__ == "__main__":
    main()
