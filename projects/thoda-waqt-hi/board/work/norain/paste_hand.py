"""Paste the door edge (hand removed) from the Codex edit into the window-pasted frame: a small feathered box only."""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
BOX = (735, 755, 822, 850)  # x0, y0, x1, y1 around the hand on the door edge
for f in ["S2-11b", "S2-11c"]:
    T = np.asarray(Image.open("work/norain/out/%s.png" % f).convert("RGB")).astype(np.float32)
    E = np.asarray(Image.open("work/norain/%s-nohand.png" % f).convert("RGB").resize((941, 1672), Image.LANCZOS)).astype(np.float32)
    x0, y0, x1, y1 = BOX
    # register on a ring around the box (door, saree, frame) so the patch sits exactly
    ring = np.zeros(T.shape[:2], bool); ring[y0 - 40:y1 + 40, x0 - 40:x1 + 40] = True; ring[y0:y1, x0:x1] = False
    best = None
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            Es = ndi.shift(E, (dy, dx, 0), order=0, mode="nearest")
            c = np.abs(Es - T)[ring].mean()
            if best is None or c < best[0]:
                best = (c, dx, dy)
    c, dx, dy = best
    Es = ndi.shift(E, (dy, dx, 0), order=0, mode="nearest")
    m = Image.new("L", (941, 1672), 0); m.paste(255, (x0 + 6, y0 + 6, x1 - 6, y1 - 6))
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(4))).astype(np.float32)[..., None] / 255
    out = T * (1 - a) + Es * a
    Image.fromarray(out.round().clip(0, 255).astype(np.uint8)).save("work/norain/out/%s.png" % f)
    print(f, "shift", dx, dy, "ring diff %.1f" % c)
