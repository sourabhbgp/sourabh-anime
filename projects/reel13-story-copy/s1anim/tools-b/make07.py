"""Shot 07 made patches (fix round 1): h-down / h-mid cut against the fixed base (shots/07/base.png); inside the
boy's dabba the base's food is kept everywhere except under the hand (skin colour, dilated)."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
import armpatch  # noqa: E402

D = "projects/reel13-story-copy/s1anim/shots/07"
base = f"{D}/base.png"
FOOD = [[95, 878, 215, 912]]     # the dabba's inside and the gamchha around it
for k in ["h-down", "h-mid"]:
    comp.patch(base, f"{D}/raw/{k}2.png", [[60, 760, 270, 930]], f"{D}/p/{k}.png", thr=20, grow=4, feather=2)
    q = np.array(Image.open(f"{D}/p/{k}.png"))
    E = q[..., :3].astype(np.float32)
    hand = ndi.binary_dilation(armpatch.skin(E), iterations=3)
    lock = comp.zone_mask(E.shape, FOOD) & ~hand
    q[..., 3] = (q[..., 3] * (1 - ndi.gaussian_filter(lock.astype(np.float32), 1.0))).astype(np.uint8)
    Image.fromarray(q, "RGBA").save(f"{D}/p/{k}.png")
    print(k, "matte px", int((q[..., 3] > 128).sum()))
