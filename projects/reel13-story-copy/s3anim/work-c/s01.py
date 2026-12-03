"""Shot 01 patches (flame, knob, door, head) on S3-01a."""
import sys
sys.path.insert(0, "projects/reel13-story-copy/s3anim/work-c")
from c import patch, FR, WC  # noqa: E402
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

PL = FR("01a")
ZD = [[0, 420, 340, 1390]]
ZF = [[665, 728, 862, 860], [700, 860, 862, 876]]
ZH = [[590, 860, 700, 965]]
ZHD = [[470, 600, 660, 850]]
pp = f"{WC}/p01"


def build():
    import os
    os.makedirs(pp, exist_ok=True)
    for n in ["f2", "f3", "d1", "d2", "l1", "l2"]:
        patch(PL, f"{WC}/raw/{n}.png", ZF, f"{pp}/{n}.png", key="01flame", thr=14)
    for n in ["k1", "k2"]:
        patch(PL, f"{WC}/raw/{n}.png", ZH, f"{pp}/{n}.png", key="01hand")
    for n in ["h1", "h2"]:
        patch(PL, f"{WC}/raw/{n}.png", ZHD, f"{pp}/{n}.png", key="01head")
    for n in ["crack", "half"]:
        patch(PL, f"{WC}/raw/{n}.png", ZD, f"{pp}/{n}.png", key="01door", thr=14)
    # the open door = S3-01b's own pixels where it differs from 01a (feathered)
    a = np.asarray(Image.open(PL).convert("RGB"), np.float32)
    b = np.asarray(Image.open(FR("01b")).convert("RGB"), np.float32)
    m = ndi.gaussian_filter(np.abs(a - b).max(2), 1.2) > 4
    m = ndi.binary_dilation(ndi.binary_fill_holes(ndi.binary_closing(m, iterations=3)), iterations=4)
    al = ndi.gaussian_filter(m.astype(np.float32), 3)
    z = np.zeros(m.shape, bool)
    z[420:1390, 0:340] = True
    al[~z] = 0
    Image.fromarray(np.dstack([b, al * 255]).astype(np.uint8), "RGBA").save(f"{pp}/open.png")


if __name__ == "__main__":
    build()
