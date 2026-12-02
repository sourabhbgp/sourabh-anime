"""Shot 07 group (fix round 2): the 3 moving heads from head-only Codex edits (raw/gbob3a, raw/glaugh3a), cut by
difference inside 3 head boxes, minus the kids IN FRONT of them (the curly-haired boy, the headband girl), which
always stay the base's pixels."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402

D = "projects/reel13-story-copy/s1anim/shots/07"
base = f"{D}/raw/base-warm.png"
HEADS = [[638, 676, 752, 805], [698, 686, 872, 895], [828, 682, 941, 835]]
FRONT = [[(858, 790), (880, 776), (941, 775), (941, 1012), (860, 1012), (855, 850), (862, 815)],
         [(590, 790), (640, 775), (675, 780), (700, 800), (708, 905), (590, 905)]]
m = Image.new("L", (941, 1672), 0)
for poly in FRONT:
    ImageDraw.Draw(m).polygon(poly, fill=255)
poly = np.asarray(m) > 0
# the curly-haired boy: his real silhouette (dark hair, then everything of him below y 830), not the polygon top,
# so the turban boy's old forehead above the curls never shows
B = np.asarray(Image.open(base).convert("RGB"), np.float32)
curly = np.zeros_like(poly)
ImageDraw.Draw(m2 := Image.new("L", (941, 1672), 0)).polygon(FRONT[0], fill=255)
cp = np.asarray(m2) > 0
hair = cp & (B.mean(2) < 72)
hair = ndi.binary_fill_holes(ndi.binary_closing(hair, iterations=3))
yy = np.arange(1672)[:, None]
curly = hair | (cp & (yy >= 830))
front = (poly & ~cp) | curly
front = ndi.gaussian_filter(front.astype(np.float32), 1.2)
for name, src in [("g-bob", "gbob3a"), ("g-laugh", "glaugh3a")]:
    comp.patch(base, f"{D}/raw/{src}.png", HEADS, f"{D}/p/{name}.png", thr=16, grow=5, feather=3)
    q = np.array(Image.open(f"{D}/p/{name}.png"))
    q[..., 3] = (q[..., 3] * (1 - front)).astype(np.uint8)
    Image.fromarray(q, "RGBA").save(f"{D}/p/{name}.png")
