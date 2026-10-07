# S5 v2 art (CARD REWORK): bakes every card face and the camera view into STATIC panels and copies every S5 panel into
# video/assets/img/p2/. Nothing here moves: the montage is hard swaps between baked states. Run from the P2 project root:
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s5/make_art.py
# Card assets (LETTER=1): media/art/card/ (video-p2/card/make_card.py, ../CARD-ASSETS.md). Quads are hd panel px
# [TL, TR, BR, BL], measured by eye on 40 px gridded full-size crops (2026-10-07).
#  - Ink goes on by MULTIPLY through a paper mask (bright, not orange skin, not dark line), with the hand blobs' holes
#    filled (nails), so his drawn hands and pens stay on top of the card for free.
#  - copy / copy-b: the right paper is the open wedding card's cream page (wider than the old card, about 1.6 : 1 real),
#    so his copy sits on it at the OLD card's proportions, left of centre (under the yellow pen), blank page beside it.
#  - camview: the image sent in the real run (media/runs/2026-10-06-camera-things.png) with the OLD CARD (aged, lettered)
#    laid OVER the run's card (alpha over with a soft contact shadow, a little wider so it covers the run's squarer
#    card), the run's warm light carried onto it, then a cool night white balance on the whole feed.
#  - hpon: the edit's figure on whisper's room (polygon, feathered): the edit redrew bed and desk lines inside its box,
#    which would shimmer on the hard cut into whisper.
import sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ART = ROOT / "media/art"; CARD = ART / "card"; OUT = ROOT / "video/assets/img/p2"
RUN = ROOT / "media/runs/2026-10-06-camera-things.png"
POSTER = "--poster" in sys.argv          # producer decision 0 (style risk): posterize the feed. Off by default.

# ---- quads (hd px)
COPY_L = [(27, 925), (600, 843), (688, 1271), (80, 1360)]            # the old card (white), its BR corner under his hand (extrapolated)
COPY_R = [(665, 937), (1350, 878), (1410, 1237), (709, 1348)]        # the wedding card's cream page (TR under his hand, estimated)
COPY_U = (0.03, 0.75, 0.05, 0.95)                                    # his copy on the page: u0 u1 v0 v1 (old card's apparent 1.32 : 1)
SIDE_L = [(100, 923), (698, 925), (685, 1395), (80, 1370)]
SIDE_R = [(735, 935), (1368, 958), (1360, 1425), (720, 1398)]
CAM_CARD = [(387, 775), (898, 895), (818, 1497), (218, 1312)]        # the card in the run image (941 x 1672)
HPON_POLY = [(390, 585), (905, 585), (1030, 800), (1110, 1050), (1150, 1300), (1150, 1470), (1305, 1500), (1305, 1870), (135, 1870),
             (135, 1500), (215, 1250), (300, 1000), (365, 820)]

def load(p): return np.asarray(Image.open(p).convert("RGB")).astype(float)
def save(a, name): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / f"{name}.png"); print("wrote", name)

def persp_coeffs(src, dst):
    """PIL PERSPECTIVE coefficients: output (dst) point -> input (src) point"""
    A, b = [], []
    for (x, y), (X, Y) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); b.append(X)
        A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y]); b.append(Y)
    return np.linalg.solve(np.array(A, float), np.array(b, float))

def warp(im, quad, size):
    """an RGBA image onto quad (TL TR BR BL) in an RGBA canvas of size"""
    w, h = im.size
    c = persp_coeffs([(0, 0), (w, 0), (w, h), (0, h)], quad)
    return im.transform(size, Image.PERSPECTIVE, tuple(c), Image.BICUBIC, fillcolor=(0, 0, 0, 0))

def sub(quad, u0, u1, v0, v1):
    """a sub-quad of quad by bilinear (u, v)"""
    TL, TR, BR, BL = [np.array(p, float) for p in quad]
    P = lambda u, v: tuple((1 - v) * ((1 - u) * TL + u * TR) + v * ((1 - u) * BL + u * BR))
    return [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]

def quad_mask(size, quad, inset=3):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon([tuple(p) for p in quad], fill=255)
    m = np.asarray(m) > 0
    return ndimage.binary_erosion(m, iterations=inset)

def paper(a, quad):
    """paper pixels inside the quad: bright, not saturated orange skin or pen, not a dark line; hand holes filled"""
    mx, mn = a.max(2), a.min(2); sat = (mx - mn) / np.maximum(mx, 1)
    inq = quad_mask((a.shape[1], a.shape[0]), quad)
    p = inq & (mx > 105) & (sat < 0.50)
    hand = inq & ~p
    hand = ndimage.binary_closing(hand, iterations=2)
    hand = ndimage.binary_fill_holes(hand)
    hand = ndimage.binary_opening(hand, iterations=1)
    hand = ndimage.binary_dilation(hand, iterations=2)
    m = (inq & ~hand).astype(float)
    return ndimage.gaussian_filter(m, 0.8)

def ink_layers(names):
    """card-new part layers -> one RGBA (ink only), colours divided by the new card's paper light (multiply-ready)"""
    acc = None
    for n in names:
        im = Image.open(CARD / f"card-new-{n}.png").convert("RGBA")
        acc = im if acc is None else Image.alpha_composite(acc, im)
    return acc

def multiply(a, rgba_canvas, pm, paper_rgb):
    """multiply an RGBA canvas (warped) onto panel a through the paper mask; colours normalised by paper_rgb's luma"""
    c = np.asarray(rgba_canvas).astype(float); al = c[..., 3:4] / 255 * pm[..., None]
    lum = (0.299 * paper_rgb[0] + 0.587 * paper_rgb[1] + 0.114 * paper_rgb[2])
    f = np.clip(c[..., :3] / lum, 0, 1.08)
    return a * (1 - al) + a * f * al

def old_on(a, quad):
    """the OLD CARD (aged, lettered) multiplied onto a drawn blank card: its yellowing kept, its paper at the panel's light"""
    im = Image.open(CARD / "card-old-aged.png").convert("RGBA")
    cv = warp(im, quad, (a.shape[1], a.shape[0]))
    return multiply(a, cv, paper(a, quad), (251, 238, 215))       # a little under its paper median: aged tone shows

def new_on(a, quad, parts):
    cv = warp(ink_layers(parts), quad, (a.shape[1], a.shape[0]))
    return multiply(a, cv, paper(a, quad), (250, 221, 177))

def dp_seam(cost):
    """min-cost left-to-right path through a (rows, cols) cost band, steps of at most 1 row per column: row per column"""
    R, C = cost.shape; acc = cost.copy(); back = np.zeros((R, C), int)
    for x in range(1, C):
        prev = acc[:, x - 1]
        cand = np.stack([np.r_[np.inf, prev[:-1]], prev, np.r_[prev[1:], np.inf]])
        k = cand.argmin(0); acc[:, x] += cand[k, np.arange(R)]; back[:, x] = np.arange(R) + k - 1
    path = np.zeros(C, int); path[-1] = acc[:, -1].argmin()
    for x in range(C - 1, 0, -1): path[x - 1] = back[path[x], x]
    return path

def copy_bases():
    """copy and copy-b bases rebuilt from the same pieces as media/art/edits/copypair.py (grid panel + the aligned raw
    square at y 560, size 1440), but with the two seams cut along a MIN-DIFFERENCE path (raw vs grid, smoothed) in a
    band inside the square, feathered 6 px. The straight 30 px feathers of copypair.py showed as blurred bands with
    a step (the pens at the top, his forearm at the bottom): the raw does not line up with the grid (mad 43)."""
    E = ART / "edits"; y0, S = 560, 1440
    g = load(E / "p2s5-copy-grid-hd.png")
    a = np.asarray(Image.open(E / "cr-p2s5-copy-yel-raw2.png").convert("RGB").resize((S, S), Image.LANCZOS)).astype(float)
    b = np.asarray(Image.open(E / "cr-p2s5-copy-b-raw4.png").convert("RGB").resize((S, S), Image.LANCZOS)).astype(float)
    d = ndimage.gaussian_filter(np.abs(a - g[y0:y0 + S]).mean(2), 2)
    m = np.zeros((S, S))
    top = dp_seam(d[8:260]) + 8; bot = dp_seam(d[S - 330:S - 8]) + S - 330
    rows = np.arange(S)[:, None]
    m[(rows >= top[None, :]) & (rows <= bot[None, :])] = 1
    m = ndimage.gaussian_filter(m, 3)
    P = g.copy(); P[y0:y0 + S] = g[y0:y0 + S] * (1 - m[..., None]) + a * m[..., None]
    hm = Image.new("L", (S, S), 0)
    ImageDraw.Draw(hm).polygon([(700, 0), (1440, 0), (1440, 950), (1180, 950), (1000, 700), (700, 430)], fill=255)
    mk = (np.asarray(hm.filter(ImageFilter.GaussianBlur(6))).astype(float) / 255 * m)[..., None]
    Q = P.copy(); Q[y0:y0 + S] = P[y0:y0 + S] * (1 - mk) + b * mk
    print(f"copy seams: top rows {y0 + top.min()}..{y0 + top.max()}, bottom rows {y0 + bot.min()}..{y0 + bot.max()}")
    return {"p2s5-copy": P, "p2s5-copy-b": Q}

def copy_states():
    bases = copy_bases()
    for base, tag, steps in [("p2s5-copy", "copy", [["sun"], ["sun", "heart"]]),
                             ("p2s5-copy-b", "copy-b", [["sun", "heart", "boy"], ["sun", "heart", "boy", "mummy"]])]:
        a0 = old_on(bases[base], COPY_L)
        for k, parts in enumerate(steps):
            save(new_on(a0, sub(COPY_R, *COPY_U), parts), f"p2s5-{tag}-{k}")
    a = old_on(load(ART / "p2s5-side-hd.png"), SIDE_L)
    save(new_on(a, SIDE_R, ["sun", "heart", "boy", "mummy"]), "p2s5-side-v2")

def camview():
    base = Image.open(RUN).convert("RGB"); W, H = base.size
    TL, TR, BR, BL = [np.array(p, float) for p in CAM_CARD]
    # widen to the old card's 1.15 : 1 (the run's card reads about 0.98 : 1), a hair taller to cover its edges
    def grow(p, q, d):  # move p away from q by d px along q->p
        v = p - q; return p + v / np.linalg.norm(v) * d
    tl, tr = grow(TL, TR, 42), grow(TR, TL, 42); br, bl = grow(BR, BL, 52), grow(BL, BR, 52)
    tl, bl = grow(tl, bl, 8), grow(bl, tl, 8); tr, br = grow(tr, br, 8), grow(br, tr, 8)
    quad = [tuple(tl), tuple(tr), tuple(br), tuple(bl)]
    old = Image.open(CARD / "card-old-aged.png").convert("RGBA")
    cv = warp(old, quad, (W, H)); al = np.asarray(cv)[..., 3].astype(float) / 255
    a = np.asarray(base).astype(float)
    # contact shadow: the card's alpha, blurred and nudged down-right
    sh = ndimage.shift(ndimage.gaussian_filter(al, 9), (7, 5), order=1)
    a = a * (1 - 0.45 * np.clip(sh - al, 0, 1)[..., None])
    # the run's light on the card: the run card's own PAPER brightness (bright, low-saturation pixels inside its quad),
    # smoothed, over the old card's paper brightness: the new card sits in exactly the light the old one had
    lum = a.mean(2); mx, mn = a.max(2), a.min(2)
    pm = quad_mask((W, H), CAM_CARD, 6) & (lum > np.percentile(lum[quad_mask((W, H), CAM_CARD, 6)], 45)) & ((mx - mn) / np.maximum(mx, 1) < 0.45)
    num = ndimage.gaussian_filter(lum * pm, 40); den = ndimage.gaussian_filter(pm.astype(float), 40)
    local = num / np.maximum(den, 1e-3)
    far = den < 0.02; local[far] = np.median(lum[pm])                 # outside the run card (the overhang): its median
    light = np.clip(ndimage.gaussian_filter(local, 20) / 208.0, 0.35, 1.05)   # 208 = card-old-aged paper luma
    rgb = np.asarray(cv)[..., :3].astype(float) * light[..., None] * np.array([1.0, 0.96, 0.88])   # the lamp's warmth on paper
    rgb = ndimage.gaussian_filter(rgb, (0.6, 0.6, 0))                 # the run image's softness
    a = a * (1 - al[..., None]) + rgb * al[..., None]
    # cool night white balance (a phone camera under a lamp at night, read through blue UI): R down, B up, a touch darker
    a = a * np.array([0.93, 0.97, 1.05])[None, None, :] * 0.94
    if POSTER:
        a = np.round(a / 21) * 21
    save(a, "p2s5-camview")

def hpon():
    on = load(ART / "p2s5-hpon-hd.png"); room = load(ART / "p2s5-whisper-hd.png")
    m = Image.new("L", (on.shape[1], on.shape[0]), 0); ImageDraw.Draw(m).polygon(HPON_POLY, fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(10))).astype(float)[..., None] / 255
    save(room * (1 - m) + on * m, "p2s5-hpon")

def plain():
    for n in ["whisper", "listen", "cut-land"]:
        Image.open(ART / f"p2s5-{n}-hd.png").convert("RGB").save(OUT / f"p2s5-{n}.png"); print("copied", n)

if __name__ == "__main__":
    plain(); hpon(); camview(); copy_states()
