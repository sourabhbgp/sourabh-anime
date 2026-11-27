"""Shot 17 blink patch: per-eye skin tone matched to the plate (Codex filled the open eyes a shade darker)."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = "../shots/17/p/mb.png"
P = np.asarray(Image.open("../../board/frames/S1-17.png").convert("RGB"), np.float32)
q = np.asarray(Image.open(D), np.float32)
E, a = q[..., :3], q[..., 3] / 255
lum = lambda x: x[..., 0] * .3 + x[..., 1] * .59 + x[..., 2] * .11
for x0, y0, x1, y1 in ((400, 620, 470, 690), (466, 636, 560, 708)):
    sl = (slice(y0, y1), slice(x0, x1))
    skinE = (lum(E[sl]) > 150) & (E[sl][..., 0] > 200)
    skinP = (lum(P[sl]) > 150) & (P[sl][..., 0] > 200)
    ring = skinE & skinP & (a[sl] > 0.05)
    off = (P[sl][ring] - E[sl][ring]).mean(0)
    print("offset", off.round(1), ring.sum())
    w = (skinE[..., None]).astype(np.float32)
    w = ndi.gaussian_filter(w, (1, 1, 0))
    E[sl] = E[sl] + off * w
q[..., :3] = np.clip(E, 0, 255)
Image.fromarray(np.uint8(q), "RGBA").save(D)
