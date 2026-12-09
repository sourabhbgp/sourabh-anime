"""r14p: remove the 2 px ink speck left under her lower lip on the Codex mid mouth (family A); only frames where the
box is plain skin (median > 140, no ink darker than 80), only specks of 14 px or less."""
import sys, glob
import numpy as np, cv2
from PIL import Image
n = 0
for p in sorted(glob.glob(sys.argv[1] + '/f*.png')):
    fm = int(p[-8:-4])
    if fm >= 3659:            # family B (r14m clock) has no speck
        continue
    im = np.asarray(Image.open(p)).copy()
    x0, x1, y0, y1 = 560, 596, 816, 842
    sub = np.ascontiguousarray(im[y0:y1, x0:x1]); g = cv2.cvtColor(sub, cv2.COLOR_RGB2GRAY).astype(int)
    if np.median(g) <= 140:
        continue
    dark = (g < np.median(g) - 18).astype(np.uint8)
    k, lab, st, _ = cv2.connectedComponentsWithStats(dark)
    m = np.zeros_like(dark)
    for i in range(1, k):
        if st[i, 4] <= 14:
            m[lab == i] = 255
    if m.any():
        m = cv2.dilate(m, np.ones((3, 3), np.uint8))
        im[y0:y1, x0:x1] = cv2.inpaint(sub, m, 3, cv2.INPAINT_TELEA); Image.fromarray(im).save(p, compress_level=1); n += 1
print('cleaned', n)
