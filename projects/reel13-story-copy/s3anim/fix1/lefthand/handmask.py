"""Hand masks inside the cheek box for shot 06 (left hand). The hand sits skin-on-skin on his cheek, so the difference
test misses it: the hand is found by its outline instead (flood fill over non-line skin pixels, seeded where the
forearm enters the box). Used by build06.py."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

BOX = (190, 760, 400, 1000)        # x0, y0, x1, y1 (941x1672 board space)
EYE = (235, 735, 325, 816)


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def hand_mask(img, seed_alpha, palm=None, opening=1):
    """img float RGB; seed_alpha: the arm's diff matte (0..1) from comp.patch, used only on the box border."""
    H, W = img.shape[:2]
    x0, y0, x1, y1 = BOX
    lum = img @ np.array([0.299, 0.587, 0.114], np.float32)
    r, b = img[..., 0], img[..., 2]
    skin = (lum > 95) & (r - b > 45)
    box = np.zeros((H, W), bool)
    box[y0:y1, x0:x1] = True
    ex0, ey0, ex1, ey1 = EYE
    box[ey0:ey1, ex0:ex1] = False
    region = ndi.binary_opening(skin & box, iterations=opening)
    border = box & ~ndi.binary_erosion(box, iterations=4)
    border[:, :x0 + 4] = False                      # the left border is his hair and ear, never the forearm
    seed = region & border & (seed_alpha > 0.5)
    if palm:
        seed[palm[1] - 2:palm[1] + 3, palm[0] - 2:palm[0] + 3] = True
        seed &= region
    lab, n = ndi.label(region)
    ids = np.unique(lab[seed])
    ids = ids[ids > 0]
    m = np.isin(lab, ids)
    m = ndi.binary_dilation(m, iterations=opening - 1) if opening > 1 else m
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=2)) & box
    return ndi.binary_dilation(m, iterations=2) & box
