"""Scene 2: ONE outside view through every window (Sourabh 2026-11-17). A build-time layer: the board frames are not
edited; the slideshow reads plates/win/<frame>.png instead.

Reference = S2-14a's view (muted morning green, pale blue sky): S2-14b/c already have it (mean difference 1), and
S2-11 and S2-12b are drawn close to it; S2-16 was the saturated outlier.
- S2-16a/b/c (the same front window, closer): everything seen through the window is replaced by S2-14a's view, mapped
  through the grille (bar positions: x14 = 41.4 + 0.945 x16, y14 = -15.0 + 0.940 y16), so 14a's bars fall under
  16's own bars. Where 14a shows no outside at the mapped point (its heads, bars, curtain, above its top edge) the
  frame's own pixel is colour-graded to the reference instead.
- S2-11a/b/c (the side window, another angle) and S2-12b/12a (the window behind him): their own view is colour-graded
  to the reference (per channel mean and spread, leaves and sky separately, blended by how sky-blue a pixel is).
What stays the frame's own: the window bars and frame (dark brown), the curtain (traced outline), the people (anime-seg
person matte, soft at the hair) and everything outside the hand-set window area.
Run (.venv-parler): python build_window.py  -> ../../plates/win/S2-xx.png, masks and checks in this folder.
"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from common import load, outside, bars, poly, OUTDIR

REF = load("S2-14a")
H, W = REF.shape[:2]
YY, XX = np.mgrid[0:H, 0:W]


def person(n):
    return np.asarray(Image.open(f"seg/{n}.png").convert("L"), np.float32) / 255.0


def skyness(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return np.clip((b - np.maximum(r, g) + 10) / 30, 0, 1)   # 0 = leaf, 1 = sky


def class_stats(a, w):
    s = skyness(a)
    out = []
    for cw in (1 - s, s):
        ww = (cw * w)[..., None]
        mu = (a * ww).sum((0, 1)) / ww.sum()
        sd = np.sqrt(((a - mu) ** 2 * ww).sum((0, 1)) / ww.sum())
        out.append((mu, sd))
    return out


def grade_with(a, st, ref_st):
    s = skyness(a)[..., None]
    g = np.zeros_like(a)
    for k, cw in ((0, 1 - s), (1, s)):
        (mu, sd), (rmu, rsd) = st[k], ref_st[k]
        g += cw * ((a - mu) / np.maximum(sd, 1) * rsd + rmu)
    return np.clip(g, 0, 255)


def view_weight(a, name, win, curtain=None):
    """0..1: how much of each pixel is the view outside (inside the window, not bars, curtain or people)."""
    w = poly((H, W), win).astype(np.float32)
    if curtain is not None:
        w *= ~poly((H, W), curtain)
    w *= ~nd.binary_dilation(bars(a), iterations=1)
    w = nd.gaussian_filter(w, 0.7)
    w *= np.clip(1.0 - person(name) * 1.15, 0, 1)
    return w


def save(name, a):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(OUTDIR / f"{name}.png")


WIN16 = [(255, 0), (930, 0), (930, 588), (255, 588)]
CURTAIN16 = [(250, 0), (362, 0), (356, 150), (336, 230), (284, 300), (274, 400), (282, 600), (250, 600)]
WIN14 = [(int(41.4 + 0.945 * x), max(0, int(-15 + 0.94 * y))) for x, y in WIN16]
CURTAIN14 = [(int(41.4 + 0.945 * x) + 6, max(0, int(-15 + 0.94 * y))) for x, y in CURTAIN16]
ref_w = view_weight(REF, "S2-14a", WIN14, CURTAIN14)
REF_ST = class_stats(REF, ref_w * (YY < 360))
rows = []
for n in ("S2-16a", "S2-16b", "S2-16c"):
    a = load(n)
    w = view_weight(a, n, WIN16, CURTAIN16)
    x14, y14 = 41.4 + 0.945 * XX, -15.0 + 0.940 * YY
    src = np.stack([nd.map_coordinates(REF[..., c], [y14, x14], order=1, mode="nearest") for c in range(3)], -1)
    ok = nd.map_coordinates(ref_w, [y14, x14], order=1, mode="constant", cval=0) * (y14 >= 0)
    own = grade_with(a, class_stats(a, w), REF_ST)
    fill = src * ok[..., None] + own * (1 - ok[..., None])
    out = a * (1 - w[..., None]) + fill * w[..., None]
    save(n, out)
    Image.fromarray((np.stack([w * ok, w * (1 - ok), np.zeros_like(w)], -1) * 255).astype(np.uint8)).save(f"mask-{n}.png")
    rows.append(n)
    print(n, "from 14a %.1f%%, own graded %.1f%% (of the window area)" % (100 * (w * ok).sum() / poly((H, W), WIN16).sum(),
                                                                          100 * (w * (1 - ok)).sum() / poly((H, W), WIN16).sum()))

WIN11 = [(110, 270), (222, 320), (222, 830), (78, 830), (96, 640)]
for n in ("S2-11a", "S2-11b", "S2-11c"):
    a = load(n)
    w = view_weight(a, n, WIN11)
    save(n, a * (1 - w[..., None]) + grade_with(a, class_stats(a, w), REF_ST) * w[..., None])
    Image.fromarray((w * 255).astype(np.uint8)).save(f"mask-{n}.png")

WIN12 = [(212, 0), (872, 0), (872, 640), (212, 640)]
a = load("S2-12b")
w12 = view_weight(a, "S2-12b", WIN12)
ST12 = class_stats(a, w12)
save("S2-12b", a * (1 - w12[..., None]) + grade_with(a, ST12, REF_ST) * w12[..., None])
Image.fromarray((w12 * 255).astype(np.uint8)).save("mask-S2-12b.png")
# S2-12a is the sharp crop of 12b at box (43.04, 22.73, 34.98) %: its window part (12b y < 640) gets 12b's same grade
a2 = load("S2-12a")
h2, w2_ = a2.shape[:2]
y2g, x2g = np.mgrid[0:h2, 0:w2_]
x12 = 405.0 + x2g * (329.0 / w2_)
y12 = 380.0 + y2g * (585.0 / h2)
w2 = nd.map_coordinates(w12, [y12, x12], order=1) * np.clip(1.0 - person("S2-12a") * 1.15, 0, 1)
save("S2-12a", a2 * (1 - w2[..., None]) + grade_with(a2, ST12, REF_ST) * w2[..., None])
Image.fromarray((w2 * 255).astype(np.uint8)).save("mask-S2-12a.png")
print("done")
