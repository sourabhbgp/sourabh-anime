"""Step 9 (walk_v2B, venv python): plate_v2b.png = plate.png with a better fill where he now uncovers more.

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/cutout/09_plate_v2b.py   (from final/)
v2B walks away (shrinks to about 0.7), so the area beside his right hip and leg is uncovered. plate.png has an
inpaint smear there (kid's chair). Here that band comes from plate_raw (tone matched), which draws the chair
back, and only plate_raw's invented plant leaf above the chair is inpainted. plate.png itself is left as is
(the flipbook version A uses it).
"""
import os
import numpy as np, cv2
from PIL import Image

FINAL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CUT = FINAL + "/art/wip/cutout"
SRC = np.array(Image.open(FINAL + "/art/graded3/S1-02i.png").convert("RGB")).astype(np.float32)
PLATE = np.array(Image.open(CUT + "/plate.png").convert("RGB")).astype(np.float32)
pr = cv2.resize(np.array(Image.open(CUT + "/plate_raw.png").convert("RGB")), (720, 1080),
                interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
raw = SRC.copy(); raw[:, 600:1320] = pr
# tone match plate_raw to the original around the box (same gain/offset idea as step 1)
box = np.zeros(SRC.shape[:2], bool); box[600:850, 1015:1160] = True
filled = np.abs(PLATE - SRC).max(2) > 3
ring = cv2.dilate(box.astype(np.uint8), np.ones((41, 41), np.uint8)).astype(bool) & ~box & ~filled
ring[:, :600] = False
m = raw.copy()
for c in range(3):
    x, y = raw[..., c][ring], SRC[..., c][ring]
    keep = np.abs(x - y) < np.percentile(np.abs(x - y), 80)
    g, o = np.polyfit(x[keep], y[keep], 1)
    m[..., c] = raw[..., c] * g + o
use = box & filled
out = PLATE.copy()
out[use] = m[use]
# the invented leaf and its speckles beside the chair back: plain wall there (each column takes its own wall
# tone from just above, y 590..620); an inpaint dragged the dark chair into the wall
leaf = np.zeros(SRC.shape[:2], bool); leaf[622:672, 1018:1078] = True; leaf[660:748, 1018:1041] = True
leaf &= use
wall = np.median(out[590:620], axis=0)  # (W, 3)
fillw = np.broadcast_to(wall[None], out.shape)
soft = cv2.GaussianBlur(leaf.astype(np.float32), (0, 0), 1.5)[..., None]
out = out * (1 - soft) + fillw * soft
# soften the seam between the two fills
seam = cv2.GaussianBlur(use.astype(np.float32), (0, 0), 2)[..., None]
out = PLATE * (1 - seam) + out * seam
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(CUT + "/plate_v2b.png")
print("plate_v2b.png written; pixels from plate_raw:", int(use.sum()))
