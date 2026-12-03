"""Fix 2 (HALF1-V2 VISUAL #2): fix 1's near fan read as a big dark slab turning slowly in the wrong plane (a blade
hung straight down under the housing). Now: the blade plane is flattened (seen from just under the ceiling: every
in-frame blade point stays above y 165, the housing bottom is 188), the fan turns FAST (3.3 rev/s, 40 degrees a frame)
with a full shutter (16 samples) so each frame is a soft smear and 12 frames average to a soft disc, and the blades
are 55 % opaque over the clean ceiling. Everything else as fix 1 (files in ../fix1).
Fix 1 (VISUAL #18, the still fans in S2-04): the big near fan turns. Board space, the top band of S2-04 (fan04-crop.png
= the S2-04 drawings' top 941x529, the same in every drawing).
- clean ceiling under the blades: Codex fanspin-a.png (blades removed), used ONLY inside the drawn blades' footprint
- the right blade (fully drawn) is cut out of the plate and repeated three times on the fan's plane: the plane is an
  affine fit (hub, right tip, lower-left blade direction); the camera is so close that this is approximate, the
  motion blur hides it
- same speed, direction and shutter as every other fan (motionfx: 0.7 rev/s, counter-clockwise, half shutter)
- the motor housing (plate pixels) is laid on top
layer(t) -> RGBA image (941x529): paste it over the drawing's top band."""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent.parent / "fix1"
FPS, RPS, SHUTTER, SAMPLES = 30, 3.3, 1.0, 16
OPACITY = 0.55
H = np.array([155.0, 125.0])                     # axis (blade plane, at the rim)
V1 = np.array([710.0, -100.0])                   # hub -> right tip
V2 = np.array([-330.0, 30.0])                    # hub -> left tip (off frame); fix 1 had (-260, 290): far too steep
U1 = np.array([1.0, 0.0])
U2 = np.array([math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)])
M = np.column_stack([V1, V2]) @ np.linalg.inv(np.column_stack([U1, U2]))
Mi = np.linalg.inv(M)

orig = np.asarray(Image.open(HERE / "fan04-crop.png").convert("RGB"), np.float32)
h, w = orig.shape[:2]
spin = np.asarray(Image.open(HERE / "fanspin-a.png").convert("RGB").resize((w, h), Image.LANCZOS), np.float32)
yy, xx = np.mgrid[0:h, 0:w]

# housing: rod and bell + the disc (plate pixels, always on top)
hm = Image.new("L", (w, h), 0)
d = ImageDraw.Draw(hm)
d.polygon([(62, 0), (250, 0), (262, 75), (258, 150), (52, 150), (48, 75)], fill=255)
d.ellipse([47, 70, 263, 188], fill=255)
HOUSING = ndi.gaussian_filter((np.asarray(hm) > 0).astype(np.float32), 1.5)[..., None]

# the drawn blades: where the plate differs from the blade-free ceiling (outside the housing)
diff = ndi.gaussian_filter(np.abs(orig - spin).max(2), 1.5)
blades = ndi.binary_opening(diff > 18, iterations=2) & (np.asarray(hm) == 0)
blades = ndi.binary_closing(blades, iterations=4)
lab, n = ndi.label(blades)
sizes = ndi.sum(blades, lab, range(1, n + 1))
blades = np.isin(lab, 1 + np.where(sizes > 1500)[0])
blades = ndi.binary_fill_holes(blades)
blades &= ~((xx > 215) & (xx < 600) & (yy > 190) & (yy < 275)) & (yy < 300)   # tube light, far fan, windows: not blades
# the template: the right blade only (to the right of the housing, along the hub -> tip line)
q = (Mi @ np.stack([xx - H[0], yy - H[1]]).reshape(2, -1)).reshape(2, h, w)     # plane coords (unit circle = tips)
ang = np.arctan2(q[1], q[0])
tmpl_m = blades & (xx > 240) & (yy < 110)        # fix 2: by position (the plane-angle test cut a thin line)
tmpl_a = ndi.gaussian_filter(ndi.binary_dilation(tmpl_m, iterations=1).astype(np.float32), 1.0)
TMPL = Image.fromarray(np.dstack([orig, tmpl_a * 255]).astype(np.uint8), "RGBA")
# the clean base: the Codex ceiling only on the drawn blades' footprint, colour matched on a ring round it
foot = ndi.binary_dilation(blades, iterations=6)
ring = ndi.binary_dilation(foot, iterations=14) & ~foot & (np.asarray(hm) == 0)
g = np.median(orig[ring], 0) / np.maximum(np.median(spin[ring], 0), 1)
clean = np.clip(spin * g, 0, 255)
fa = ndi.gaussian_filter(foot.astype(np.float32), 3)[..., None]
BASE = orig * (1 - fa) + clean * fa


def blades_at(th):
    """the three blades at plane angle th: picture p <- template at H + M R(-th_k) Mi (p - H)."""
    lay = np.zeros((h, w, 4), np.float32)
    for k in range(3):
        a = th + k * 2 * math.pi / 3
        R = np.array([[math.cos(-a), -math.sin(-a)], [math.sin(-a), math.cos(-a)]])
        A = M @ R @ Mi                                   # picture offset -> template offset
        off = H - A @ H
        coef = (A[0, 0], A[0, 1], off[0], A[1, 0], A[1, 1], off[1])
        r = np.asarray(TMPL.transform((w, h), Image.AFFINE, coef, resample=Image.BILINEAR), np.float32)
        ra = r[..., 3:4] / 255
        lay[..., :3] = lay[..., :3] * (1 - ra) + r[..., :3] * ra
        lay[..., 3:4] = lay[..., 3:4] + (1 - lay[..., 3:4]) * ra
    return lay


def layer(t, phase=0.0):
    step = 2 * math.pi * RPS / FPS
    acc = np.zeros((h, w, 4), np.float32)
    for s in range(SAMPLES):
        th = -(2 * math.pi * RPS * t + phase + step * SHUTTER * s / max(SAMPLES - 1, 1))   # counter-clockwise
        lay = blades_at(th)
        acc[..., :3] += lay[..., :3] * lay[..., 3:4]
        acc[..., 3:4] += lay[..., 3:4]
    acc /= SAMPLES
    col = acc[..., :3] / np.maximum(acc[..., 3:4], 1e-4)
    al = acc[..., 3:4] * OPACITY
    out = BASE * (1 - al) + col * al
    out = out * (1 - HOUSING) + orig * HOUSING
    # alpha: only where this layer differs from the drawing (the sweep), soft edge
    ch = ndi.gaussian_filter((np.abs(out - orig).max(2) > 2).astype(np.float32), 2)
    ch = np.maximum(ch, fa[..., 0])
    return Image.fromarray(np.dstack([np.clip(out, 0, 255), np.clip(ch, 0, 1) * 255]).astype(np.uint8), "RGBA")


if __name__ == "__main__":
    import sys
    outp = Path(sys.argv[1])
    tiles = [layer(t).convert("RGB") for t in (0.0, 1 / 30, 2 / 30, 0.2, 0.3, 0.4)]
    avg = np.mean([np.asarray(layer(i / 30).convert("RGB"), np.float32) for i in range(12)], 0)
    tiles[-1] = Image.fromarray(avg.astype(np.uint8))                                  # 12-frame average
    m = Image.fromarray((np.dstack([blades, tmpl_m, np.zeros_like(blades)]) * 255).astype(np.uint8))
    sheet = Image.new("RGB", (w * 2, h * 4))
    for i, t_ in enumerate([Image.fromarray(orig.astype(np.uint8)), m] + tiles):
        sheet.paste(t_, ((i % 2) * w, (i // 2) * h))
    sheet.resize((w, h * 2)).save(outp)
