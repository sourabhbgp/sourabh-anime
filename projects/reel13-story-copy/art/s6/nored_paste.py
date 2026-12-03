"""No-red fix (Sourabh 2026-12-02): pastes the Codex no-red face edits (edits/pre-nored/out) back onto the untouched
originals (edits/pre-nored) ONLY where the original was redder than the edit (red rims, red under the eyes, cheek and
nose blush), feathered; every other pixel stays the original's, so lines, eyes and tears stay pixel-identical.
S6 frames: direct paste of the colour-matched edit inside that mask. S3-04b and its drawings (s3anim/shots/04/b-*):
the same smooth colour-ratio field applied to the plate and every b drawing, so plate and drawings stay identical
outside their eye and mouth zones. Run with .venv-parler/bin/python. Writes masks to edits/pre-nored/masks."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, "edits/pre-nored")
R = os.path.abspath(os.path.join(H, "../.."))
sys.path.insert(0, H)
from nored_crops import BOX
os.makedirs(os.path.join(P, "masks"), exist_ok=True)
LIMIT = {"S6-01b": (300, 712, 640, 885), "S6-01c": (300, 712, 640, 885), "S6-01d": (300, 712, 640, 925),
         "S6-02a": (212, 726, 368, 812), "S6-02b": (358, 735, 442, 806)}


def load(p): return np.asarray(Image.open(p).convert("RGB"), dtype=np.float32)


def red(a): return (a[..., 0] - a[..., 1]) - (a[..., 1] - a[..., 2])


def fix(k):
    O = load(os.path.join(P, k + ".png")); x0, y0, x1, y1 = BOX[k]; w, h = x1 - x0, y1 - y0
    E = np.asarray(Image.open(os.path.join(P, "out", k + ".png")).convert("RGB").resize((w, h), Image.LANCZOS),
                   dtype=np.float32)
    C = O[y0:y1, x0:x1]
    # register (integer shift of the edit on the crop, on luminance)
    lo, le = C.mean(2), E.mean(2); m = max(2, w // 40); best = None
    for dy in range(-m, m + 1):
        for dx in range(-m, m + 1):
            d = np.abs(lo[m:-m, m:-m] - le[m + dy:h - m + dy, m + dx:w - m + dx]).mean()
            if best is None or d < best[0]: best = (d, dx, dy)
    _, dx, dy = best; E = np.roll(E, (-dy, -dx), (0, 1))
    raw = red(C) - red(E)
    core = raw > 18
    # colour-match the edit to the original on pixels that were not red (per channel gain)
    keep = ~ndi.binary_dilation(core, iterations=4)
    g = (C[keep].mean(0) + 1) / (E[keep].mean(0) + 1); E = np.clip(E * g, 0, 255)
    raw = red(C) - red(E); core = raw > 14
    core = ndi.binary_opening(core, iterations=1)
    # keep only blobs of real size (not stray line pixels)
    lab, n = ndi.label(core); sizes = ndi.sum(core, lab, range(1, n + 1))
    core = np.isin(lab, 1 + np.flatnonzero(sizes >= max(6, (w * h) // 20000)))
    fe = max(1.5, w / 160)
    a = ndi.gaussian_filter(ndi.binary_dilation(core, iterations=max(2, int(fe * 1.5))).astype(np.float32), fe)
    a = np.clip(a * 1.6, 0, 1)
    if k in LIMIT:
        lx0, ly0, lx1, ly1 = LIMIT[k]; L = np.zeros_like(a)
        L[ly0 - y0:ly1 - y0, lx0 - x0:lx1 - x0] = 1; a *= ndi.gaussian_filter(L, 3)
    Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(P, "masks", k + ".png"))
    print(k, "shift", dx, dy, "gain", np.round(g, 3), "mask px", int((a > .5).sum()))
    return O, E, a, (x0, y0, x1, y1)


def save(arr, path):
    Image.fromarray(np.clip(arr + .5, 0, 255).astype(np.uint8)).save(path); print(" ->", os.path.relpath(path, R))


for k in ("S6-01b", "S6-01c", "S6-01d", "S6-02a", "S6-02b"):
    O, E, a, (x0, y0, x1, y1) = fix(k); N = O.copy()
    N[y0:y1, x0:x1] = O[y0:y1, x0:x1] * (1 - a[..., None]) + E * a[..., None]
    save(N, os.path.join(R, "board/frames", k + ".png"))
    if k in LIMIT and k.startswith("S6-01"):        # the apply_tears.py sources (registered on 01a at 0,0), so a re-run stays no-red
        Q = load(os.path.join(P, k + "-edit.png"))
        Q[y0:y1, x0:x1] = Q[y0:y1, x0:x1] * (1 - a[..., None]) + E * a[..., None]
        save(Q, os.path.join(H, "edits", k + "-edit.png"))

# S3-04b: its blush is faint and soft, so the red-difference mask is patchy there. Instead: a smooth colour-ratio field
# (edit / original, skin pixels only, blurred) inside hand-placed cheek and nose-bridge ellipses, applied to the SKIN
# pixels of the plate and of every b drawing (each drawing's own skin test, so lids, lashes, whites and tears stay).
O, E, a, (x0, y0, x1, y1) = fix("S3-04b"); C = O[y0:y1, x0:x1]


def skin(A):
    import colorsys  # noqa
    r, g, b = A[..., 0], A[..., 1], A[..., 2]
    mx = A.max(2); mn = A.min(2); sat = (mx - mn) / (mx + 1)
    return ((r > 150) & (r >= g) & (g >= b) & (sat > .3) & (sat < .75) & (r - g > 50)).astype(np.float32)


yy, xx = np.mgrid[y0:y1, x0:x1]
def ell(cx, cy, rx, ry): return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
REG = ell(305, 1000, 85, 48) | ell(525, 982, 72, 48) | ell(415, 985, 45, 30)
REG &= ~ell(420, 1046, 72, 34)                                  # the mouth zone (mouths change in the drawings)
W = ndi.gaussian_filter(REG.astype(np.float32), 10)
sk = skin(C) * skin(E)
s = 8
num = ndi.gaussian_filter(E * sk[..., None], (s, s, 0)); den = ndi.gaussian_filter(C * sk[..., None], (s, s, 0))
ratio = np.where(den > 5, (num + 1) / (den + 1), 1.0)
ratio = 1 + (np.clip(ratio, .8, 1.25) - 1) * W[..., None]
Image.fromarray((W * 255).astype(np.uint8)).save(os.path.join(P, "masks", "S3-04b.png"))
np.save(os.path.join(P, "masks", "S3-04b-ratio.npy"), ratio)
print("S3-04b ratio range", np.round(ratio.reshape(-1, 3).min(0), 3), np.round(ratio.reshape(-1, 3).max(0), 3))


def apply(src, dst):
    A = load(src); Z = A[y0:y1, x0:x1]; k = ndi.gaussian_filter(skin(Z), 1.0)[..., None]
    A[y0:y1, x0:x1] = Z * (1 + (ratio - 1) * k); save(A, dst)


apply(os.path.join(P, "S3-04b.png"), os.path.join(R, "board/frames/S3-04b.png"))
for f in sorted(os.listdir(os.path.join(P, "s3anim-shots-04"))):
    apply(os.path.join(P, "s3anim-shots-04", f), os.path.join(R, "s3anim/shots/04", f))

# the Scene 3 builder's eye-zone crop edits for 04b (s3anim/work-b/out04, crop CB = 220,760,620,1160 at 1254 px): the
# same ratio, resampled to the crop, so a rebuild of shot 04 (work-b/tools/s04.py build) stays free of red too
CB = (220, 760, 620, 1160)
sub = ratio[CB[1] - y0:CB[3] - y0, CB[0] - x0:CB[2] - x0]
for f in ("b-half", "b-closed"):
    A = load(os.path.join(P, "s3anim-work-b-out04", f + ".png")); n = A.shape[0]
    rr = np.stack([np.asarray(Image.fromarray(sub[..., c].astype(np.float32)).resize((n, n), Image.BILINEAR))
                   for c in range(3)], 2)
    k = ndi.gaussian_filter(skin(A), 2.0)[..., None]
    save(A * (1 + (rr - 1) * k), os.path.join(R, "s3anim/work-b/out04", f + ".png"))
