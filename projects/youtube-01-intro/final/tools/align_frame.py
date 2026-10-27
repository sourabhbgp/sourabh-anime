"""Scale and shift a frame so its background lines up with a reference frame (search on the lower half, where the
pot and stove are; the hand area above changes on purpose). Usage: align_frame.py <ref> <moving> <out>"""
import sys
import numpy as np
from PIL import Image

ref, mov, out = sys.argv[1:4]
R = Image.open(ref).convert("RGB")
M = Image.open(mov).convert("RGB")
W, H = R.size
s = 0.25
r = np.asarray(R.convert("L").resize((int(W * s), int(H * s)))).astype(float)


def warp(img, z, dx, dy):
    w, h = W / z, H / z
    l, t = (W - w) / 2 - dx, (H - h) / 2 - dy
    return img.transform((W, H), Image.EXTENT, (l, t, l + w, t + h), Image.BICUBIC)


Ms = M.resize((int(W * s), int(H * s)))


def warp_small(z, dx, dy):
    w, h = W * s / z, H * s / z
    l, t = (W * s - w) / 2 - dx * s, (H * s - h) / 2 - dy * s
    return np.asarray(Ms.transform(Ms.size, Image.EXTENT, (l, t, l + w, t + h), Image.BILINEAR).convert("L")).astype(float)


best = None
for z in np.arange(0.85, 1.18, 0.01):
    for dx in range(-160, 161, 8):
        for dy in range(-160, 161, 8):
            m = warp_small(z, dx, dy)
            e = np.abs(m[r.shape[0] // 2:] - r[r.shape[0] // 2:]).mean()
            if best is None or e < best[0]:
                best = (e, z, dx, dy)
e, z, dx, dy = best
for ddx in range(dx - 6, dx + 7, 2):
    for ddy in range(dy - 6, dy + 7, 2):
        m = warp_small(z, ddx, ddy)
        ee = np.abs(m[r.shape[0] // 2:] - r[r.shape[0] // 2:]).mean()
        if ee < best[0]:
            best = (ee, z, ddx, ddy)
e, z, dx, dy = best
warp(M, z, dx, dy).save(out)
print(f"zoom {z:.2f} shift {dx},{dy} err {e:.1f}")
