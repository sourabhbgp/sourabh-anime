"""One outside plate for all of Scene 2, from S2-16a's window view (bars, curtain and heads filled with its own
outside texture). Out: plates/win/outside.png (in S2-16a pixel coordinates; RGB), plates/win/outside-fill.png (mask of
filled pixels, for checks)."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from common import load, outside, bars, poly, OUTDIR
a = load("S2-16a")
H, W = a.shape[:2]
R = np.zeros((H, W), bool)
R[0:578, 255:925] = True                   # the glass area of the front window (S2-16a)
CURTAIN = [(255, 0), (360, 0), (354, 150), (334, 230), (282, 300), (272, 400), (280, 578), (255, 578)]
yy = np.arange(H)[:, None].repeat(W, 1)
people = (yy > 370) & ~outside(a)
fill = R & (nd.binary_dilation(bars(a), iterations=2) | poly((H, W), CURTAIN) | nd.binary_dilation(people, iterations=3))
keep = R & ~fill
img = a.copy()
known = keep.copy()
offs = []
for d in (14, 18, 24, 32, 48, 65, 97, 130, 195, 260):
    offs += [(0, -d), (d, 0), (-d, 0), (0, d)]
for it in range(40):
    todo = fill & ~known
    if not todo.any():
        break
    for dx, dy in offs:
        todo = fill & ~known
        if not todo.any():
            break
        ys, xs = np.nonzero(todo)
        sy, sx = ys + dy, xs + dx
        ok = (sy >= 0) & (sy < H) & (sx >= 0) & (sx < W)
        ys, xs, sy, sx = ys[ok], xs[ok], sy[ok], sx[ok]
        good = known[sy, sx] & R[sy, sx]
        img[ys[good], xs[good]] = img[sy[good], sx[good]]
        known[ys[good], xs[good]] = True
# soften the copy seams a little inside the filled areas only
soft = np.stack([nd.gaussian_filter(img[..., c], 0.5) for c in range(3)], -1)
f = fill.astype(np.float32)[..., None]
img = img * (1 - f) + soft * f
out = np.zeros_like(a)
out[R] = img[R]
Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(OUTDIR / "outside.png")
Image.fromarray((fill * 255).astype(np.uint8)).save(OUTDIR / "outside-fill.png")
print("filled share of the window: %.1f%%" % (100 * fill.sum() / R.sum()))
