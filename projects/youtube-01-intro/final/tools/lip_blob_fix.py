import sys, numpy as np
from PIL import Image
from scipy import ndimage
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert("RGB")).astype(float)
    y0, y1, x0, x1 = 700, 760, 980, 1090
    reg = a[y0:y1, x0:x1]
    ref = a[692, 1000]
    m = np.abs(reg - ref).sum(-1) > 18
    m = ndimage.binary_dilation(m, iterations=3)
    out = reg.copy()
    for r in range(reg.shape[0]):  # fill each row by linear interpolation between the skin on both sides
        row = m[r]
        if row.any() and (~row).sum() > 1:
            xs = np.arange(reg.shape[1])
            for c in range(3):
                out[r, row, c] = np.interp(xs[row], xs[~row], reg[r, ~row, c])
    a[y0:y1, x0:x1] = out
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f)
    print(f, int(m.sum()))
