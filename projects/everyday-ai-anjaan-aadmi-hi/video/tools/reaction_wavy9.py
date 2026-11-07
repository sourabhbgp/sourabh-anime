"""Draft 9 (QA-D8 item 6): R3-b-wavy9.png = R3-b-wavy.png with the wavy-lips stroke thinned to the jaw line's weight
(about 2 px: the ink is shrunk by 1 px on each side) and its thin tail (left/bottom end) and grey anti-alias halo
painted out with the local skin. Only pixels inside R3-b-wavy-mask (and the tail just outside it) change. R3-b-wavy.png itself is left as it was."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

RX = Path(__file__).resolve().parents[2] / "media/art/v3/reaction"
w = np.asarray(Image.open(RX / "R3-b-wavy.png").convert("RGB")).astype(np.float32)
m = np.asarray(Image.open(RX / "R3-b-wavy-mask.png")).astype(np.float32) / 255
ys, xs = np.nonzero(m > 0); y0, y1, x0, x1 = ys.min() - 8, ys.max() + 9, xs.min() - 8, xs.max() + 9
sub = w[y0:y1, x0:x1]; g = sub.mean(2)
skin = np.stack([ndimage.median_filter(sub[..., c], size=31) for c in range(3)], -1)
jaw = sub[g < np.percentile(g, 3)]; ink = jaw.mean(0)
t = np.clip((skin.mean(2) - g) / np.maximum(skin.mean(2) - ink.mean(), 1), 0, 1)
core = t > 0.5
thin = ndimage.binary_erosion(core, structure=ndimage.generate_binary_structure(2, 1))      # 1 px off each side
lab, n = ndimage.label(thin, structure=np.ones((3, 3)))
sizes = ndimage.sum(thin, lab, range(1, n + 1))
keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 0.5 * sizes.max()])        # the stroke, no tail bits
inkmask = ndimage.gaussian_filter(keep.astype(np.float32), 0.6) * 1.3                       # 1 px anti-alias edge
inkmask = np.clip(inkmask, 0, 1)[..., None]
new = skin * (1 - inkmask) + ink * inkmask
mm = m[y0:y1, x0:x1]
# the tail: the plate's own faint mouth corner just outside / on the soft edge of the patch mask (QA-D8: "a faint thin
# tail sits to the left of the stroke"): painted with skin within 6 px of the mask, away from the kept stroke
near = ndimage.binary_dilation(mm > 0, iterations=6) & ~ndimage.binary_dilation(keep, iterations=3) & (t > 0.10)
mm = np.maximum(mm, np.clip(ndimage.gaussian_filter(ndimage.binary_dilation(near, iterations=1).astype(np.float32), 0.8) * 1.5, 0, 1))
mm = mm[..., None]
out = w.copy(); out[y0:y1, x0:x1] = sub * (1 - mm) + new * mm
Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(RX / "R3-b-wavy9.png")
# report: stroke thickness (dark px per column through the stroke) before and after, and the jaw line
def thick(img):
    gg = img.mean(2); d = gg < (skin.mean(2) + ink.mean()) / 2
    return np.median([c.sum() for c in d.T if c.sum() > 0])
print("stroke px per column before %.1f after %.1f; components %d kept %d" % (thick(sub), thick(out[y0:y1, x0:x1]), n, len(np.unique(lab[keep]))))
gg = out[y0:y1, x0:x1].mean(2)
for r in range(gg.shape[0]): print("%4d " % (y0 + r) + "".join(" .:-=+*#%@"[min(9, max(0, int((200 - v) / 16)))] for v in gg[r]))
