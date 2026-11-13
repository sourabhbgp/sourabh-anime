"""The night's wet ring on his mat, wall side of the plate: a tiny damp annulus darkened in code (two drawn tries failed)."""
import numpy as np, cv2
im = cv2.imread('MW-fix2-raw.png').astype(np.float32)
S = 8; cx, cy, rx, ry = 507.0, 737.0, 9.0, 3.0          # raw px: on the mat's far edge, just left of the plate's far rim
h, w = im.shape[:2]
x0, y0, x1, y1 = 490, 725, 535, 746
yy, xx = np.mgrid[y0 * S:y1 * S, x0 * S:x1 * S].astype(np.float32) / S
r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
a = np.exp(-((r - 1.0) / 0.22) ** 2) * 0.55 + (r < 1) * 0.16      # ring edge darker, a faint damp inside
a = cv2.resize(a.astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None]
im[y0:y1, x0:x1] *= (1 - a)
cv2.imwrite('END-M-mw2-raw.png', np.clip(im, 0, 255).astype(np.uint8))
z = cv2.imread('END-M-mw2-raw.png')[690:790, 420:700]
cv2.imwrite('chk-ring.png', cv2.resize(z, None, fx=6, fy=6, interpolation=cv2.INTER_LANCZOS4))
