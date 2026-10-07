"""Card rework assets (CARD-ASSETS.md): the old card, the aged old card, the print front and back, the new card.

Run from the repo root with the parler venv:
  LETTER=1 .venv-parler/bin/python projects/everyday-ai-mummy-birthday-2-hi/video-p2/card/make_card.py old
  LETTER=1 .venv-parler/bin/python .../make_card.py print
  LETTER=1 .venv-parler/bin/python .../make_card.py new      # needs card/card-new-raw.png (the one ChatGPT edit)

Out (local, not in git): P2/media/art/card/
  card-old-blank.png  the rectified card from beta-class2-photo.png, hands repainted, NO lettering (the edit upload)
  card-old.png        the same from P1 s6-photo.png (LETTER=1: P1's crayon "Happy Birthday Mummy") or = blank (LETTER=0)
  card-old-aged.png   card-old + 15 years: faint yellow, softened corners, one soft crease (RGBA)
  print-front.png     2:3 print, 4 percent white border (LETTER=1: s6-photo; LETTER=0: beta-class2-photo)
  print-back.png      off-white photo paper, her two lines in ball-pen blue
  card-new.png        his sketch-pen copy, levels matched to the old paper, lettering copied in his hand (LETTER=1)
  card-new-{sun,heart,boy,mummy}.png   soft-masked part layers for the S5 montage (RGBA)

The card is BENT in the photo (its top and bottom edges curve), so the rectification is a Coons patch over the
measured outline (hd px on the 1440x2564 photo), not a plain homography.
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

ROOT = "/Users/sourabh/Desktop/instagram-brand/"
P1 = ROOT + "projects/everyday-ai-mummy-birthday-hi/"
P2 = ROOT + "projects/everyday-ai-mummy-birthday-2-hi/"
BASE = ROOT + "brand/characters/beta-class2-photo.png"
LETTERED = P1 + "video/assets/img/v8/s6-photo.png"       # P1 make_photo.py output (the posted lettering)
FONT = P2 + "video/assets/fonts/gaegu-700.ttf"
OUT = P2 + "media/art/card/"
LETTER = int(os.environ.get("LETTER", "1"))

W, H = 1380, 1200          # 1.15 : 1 (CARD-ASSETS); the outline measures about 1.12 in the photo (bent, tilted)

# measured outline (hd photo px). Corners, then points along the bent top and bottom edges.
TL, TR, BR, BL = (264, 1086), (1349, 1207), (1256, 2221), (87, 2085)
TOP = [(264, 1086), (280, 1088), (340, 1099), (400, 1110), (460, 1122), (520, 1134), (580, 1146), (640, 1158),
       (700, 1169), (880, 1196), (940, 1200), (1000, 1203), (1060, 1204), (1120, 1205), (1180, 1205),
       (1240, 1205), (1300, 1207), (1349, 1207)]
BOT = [(87, 2085), (100, 2090), (140, 2098), (220, 2111), (300, 2123), (420, 2141), (460, 2147), (500, 2152),
       (540, 2157), (580, 2163), (660, 2172), (700, 2175), (860, 2191), (900, 2195), (1020, 2206), (1060, 2209),
       (1140, 2215), (1180, 2217), (1220, 2220), (1256, 2221)]
INSET = 6                  # px inside the drawn outline


def coons_map():
    """For every output pixel (W x H) the source (x, y) on the photo."""
    s = (np.arange(W) + 0.5) / W
    t = (np.arange(H) + 0.5) / H
    S, T = np.meshgrid(s, t)
    tx, ty = np.array(TOP, float).T
    bx, by = np.array(BOT, float).T
    ty = ty + INSET
    by = by - INSET
    tl = np.array([TL[0] + INSET, TL[1] + INSET]); tr = np.array([TR[0] - INSET, TR[1] + INSET])
    br = np.array([BR[0] - INSET, BR[1] - INSET]); bl = np.array([BL[0] + INSET, BL[1] - INSET])
    # top / bottom curves as functions of s (x lerped between the corners)
    Tx = tl[0] + (tr[0] - tl[0]) * S; Ty = np.interp(Tx, tx, ty)
    Bx = bl[0] + (br[0] - bl[0]) * S; By = np.interp(Bx, bx, by)
    Lx = tl[0] + (bl[0] - tl[0]) * T; Ly = tl[1] + (bl[1] - tl[1]) * T
    Rx = tr[0] + (br[0] - tr[0]) * T; Ry = tr[1] + (br[1] - tr[1]) * T
    cx = (1 - S) * (1 - T) * tl[0] + S * (1 - T) * tr[0] + (1 - S) * T * bl[0] + S * T * br[0]
    cy = (1 - S) * (1 - T) * tl[1] + S * (1 - T) * tr[1] + (1 - S) * T * bl[1] + S * T * br[1]
    X = (1 - T) * Tx + T * Bx + (1 - S) * Lx + S * Rx - cx
    Y = (1 - T) * Ty + T * By + (1 - S) * Ly + S * Ry - cy
    return X, Y


def warp(path, X, Y):
    a = np.asarray(Image.open(path).convert("RGB"), np.float32)
    ch = [ndimage.map_coordinates(a[..., c], [Y - 0.5, X - 0.5], order=3, mode="nearest") for c in range(3)]
    return np.clip(np.stack(ch, -1), 0, 255)


def hand_mask(r):
    """Skin and the hand outlines in the left and right edge strips of the rectified card."""
    R, G, B = r[..., 0], r[..., 1], r[..., 2]
    skin = (G < 205) & ((R - B) > 110)
    dark = (R + G + B) / 3 < 150
    m = np.zeros(R.shape, bool)
    for x0, x1 in ((0, 170), (W - 170, W)):
        m[:, x0:x1] = (skin | dark)[:, x0:x1]
    # keep only big blobs touching the outer edge (the hands), not crayon strokes
    lab, n = ndimage.label(m)
    keep = np.zeros_like(m)
    for i in range(1, n + 1):
        blob = lab == i
        ys, xs = np.nonzero(blob)
        if blob.sum() > 3000 and (xs.min() == 0 or xs.max() == W - 1):
            keep |= blob
    keep = ndimage.binary_closing(keep, iterations=6)
    keep = ndimage.binary_fill_holes(keep)
    return ndimage.binary_dilation(keep, iterations=24)


def paper_fill(r, mask, seed=11):
    """Repaint the masked area with paper: a smooth tone fitted on the nearby paper plus the card's own grain."""
    out = r.copy()
    lab, n = ndimage.label(mask)
    rng = np.random.default_rng(seed)
    # grain level of a blank patch of the card (under the band, right of the heart): synthesized, not tiled
    patch = r[230:320, 700:850]
    gstd = float((patch - ndimage.gaussian_filter(patch, (6, 6, 0))).std())
    for i in range(1, n + 1):
        blob = lab == i
        ys, xs = np.nonzero(blob)
        y0, y1, x0, x1 = max(0, ys.min() - 60), min(H, ys.max() + 61), max(0, xs.min() - 60), min(W, xs.max() + 61)
        sub = r[y0:y1, x0:x1]
        bm = blob[y0:y1, x0:x1]
        ring = ndimage.binary_dilation(bm, iterations=40) & ~bm
        R, G, B = sub[..., 0], sub[..., 1], sub[..., 2]
        ring &= (R > 235) & (G > 210) & (B > 165) & ((R - B) < 90)    # paper only (no crayon in the fit)
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(float)
        A = np.stack([np.ones_like(xx), xx, yy, xx * yy, xx * xx, yy * yy], -1)
        fill = np.zeros_like(sub)
        for c in range(3):
            coef, *_ = np.linalg.lstsq(A[ring], sub[..., c][ring], rcond=None)
            fill[..., c] = A @ coef
        noise = ndimage.gaussian_filter(rng.standard_normal((y1 - y0, x1 - x0)), 0.8)
        fill += (noise / noise.std() * gstd)[..., None]
        a = ndimage.gaussian_filter(bm.astype(float), 4)
        a = np.clip(a * 1.6, 0, 1)[..., None]
        out[y0:y1, x0:x1] = sub * (1 - a) + fill * a
    return out


def save(a, path):
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path)
    print("->", path)


def age(rgb, seed=3):
    """15 years: a faint yellow tint, softened (rounded, a little darker) corners, one soft crease. RGBA out."""
    a = rgb.astype(np.float32).copy()
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    # yellowing, a little stronger toward the edges
    edge = np.minimum.reduce([xx, W - 1 - xx, yy, H - 1 - yy])
    e = np.exp(-edge / 90.0)
    tint = np.array([1.0, 0.975, 0.90])
    a = a * (tint + (1 - tint) * 0.0)[None, None, :]
    a = a * (1 - 0.07 * e[..., None]) + np.array([200, 170, 110]) * 0.07 * e[..., None]
    # one soft crease: a thin light/dark pair along a gentle diagonal in the lower left quarter
    x0, y0, x1, y1 = 40, 760, 640, 1180
    d = ((xx - x0) * (y1 - y0) - (yy - y0) * (x1 - x0)) / np.hypot(x1 - x0, y1 - y0)
    along = ((xx - x0) * (x1 - x0) + (yy - y0) * (y1 - y0)) / np.hypot(x1 - x0, y1 - y0) ** 2
    fade = np.clip(np.minimum(along, 1 - along) * 6, 0, 1)
    crease = (np.exp(-((d - 1.5) / 1.6) ** 2) * -10 + np.exp(-((d + 2.5) / 2.5) ** 2) * 6) * fade
    a = a + crease[..., None]
    # rounded corners (radius 22) with a soft 1.5 px edge
    rad = 22
    alpha = np.ones((H, W))
    for cx, cy in ((rad, rad), (W - 1 - rad, rad), (rad, H - 1 - rad), (W - 1 - rad, H - 1 - rad)):
        inx = (xx < rad) if cx == rad else (xx > W - 1 - rad)
        iny = (yy < rad) if cy == rad else (yy > H - 1 - rad)
        dist = np.hypot(xx - cx, yy - cy)
        alpha = np.where(inx & iny, np.clip(rad + 0.75 - dist, 0, 1) * 1.0, alpha)
    alpha = np.minimum(alpha, np.clip(edge + 0.5, 0, 1))
    return np.dstack([np.clip(a, 0, 255), alpha * 255])


def stage_old():
    os.makedirs(OUT, exist_ok=True)
    X, Y = coons_map()
    blank = warp(BASE, X, Y)
    m = hand_mask(blank)
    Image.fromarray((m * 255).astype(np.uint8)).save(OUT + "hand-mask.png")
    blank_f = paper_fill(blank, m)
    save(blank_f, OUT + "card-old-blank.png")
    if LETTER:
        let = warp(LETTERED, X, Y)
        # the lettering lies far from the hands: take the repaired strips from the blank, everything else lettered
        mm = ndimage.gaussian_filter(m.astype(float), 4)[..., None]
        let_f = let * (1 - np.clip(mm * 1.6, 0, 1)) + blank_f * np.clip(mm * 1.6, 0, 1)
        save(let_f, OUT + "card-old.png")
    else:
        save(blank_f, OUT + "card-old.png")
    old = np.asarray(Image.open(OUT + "card-old.png").convert("RGB"), np.float32)
    save(age(old), OUT + "card-old-aged.png")


# ---------------------------------------------------------------- prints
PW, PH, PB = 1600, 2400, 64           # 2:3 outer, 4 percent white border


def stage_print():
    os.makedirs(OUT, exist_ok=True)
    src = Image.open(LETTERED if LETTER else BASE).convert("RGB")
    iw, ih = PW - 2 * PB, PH - 2 * PB      # 1472 x 2272 picture area
    crop_h = round(1440 * ih / iw)         # 2222 px of the photo from y 140: the hair to the grass
    pic = src.crop((0, 140, 1440, 140 + crop_h)).resize((iw, ih), Image.LANCZOS)
    a = np.asarray(pic, np.float32)
    lum = a.mean(2, keepdims=True)
    a = lum + (a - lum) * 0.85                               # saturation down 15 percent
    a = a * np.array([1.02, 1.0, 0.95]) + np.array([4, 2, 0])  # faint warm paper tint
    # soft matte sheen: a broad diagonal lift, very faint
    yy, xx = np.mgrid[0:ih, 0:iw].astype(float)
    sheen = np.exp(-(((xx / iw) - (yy / ih) * 0.6 - 0.25) / 0.35) ** 2) * 7
    a = a * 0.97 + 255 * 0.03 * 0.3 + sheen[..., None]
    out = np.full((PH, PW, 3), [246, 244, 238], np.float32)
    out[PB:PB + ih, PB:PB + iw] = np.clip(a, 0, 255)
    rng = np.random.default_rng(5)
    out += ndimage.gaussian_filter(rng.standard_normal((PH, PW)), 0.8)[..., None] * 1.2
    save(out, OUT + "print-front.png")
    save(print_back(), OUT + "print-back.png")


def jitter_line(text, size, seed, jit_rot=4.0, jit_dy=4.0, jit_sc=(0.96, 1.05)):
    """A line of Gaegu letters with a small per-letter rotation, scale and baseline jitter (fixed seed). L mask."""
    rng = np.random.default_rng(seed)
    font = ImageFont.truetype(FONT, size)
    cw, ch = int(font.getlength(text) * 1.2) + 200, size * 3
    canvas = Image.new("L", (cw, ch), 0)
    x = 60.0
    for c in text:
        adv = font.getlength(c)
        if c != " ":
            g = Image.new("L", (size * 2, size * 2), 0)
            ImageDraw.Draw(g).text((size // 2, size // 3), c, font=font, fill=255)
            sc = rng.uniform(*jit_sc)
            g = g.resize((int(g.width * sc), int(g.height * sc)), Image.LANCZOS).rotate(rng.uniform(-jit_rot, jit_rot),
                                                                                     Image.BICUBIC)
            canvas.paste(Image.new("L", g.size, 255), (int(x - size // 2), int(size * 0.6 + rng.uniform(-jit_dy, jit_dy))), g)
        x += adv * 0.99 + (rng.uniform(0, 3) if c != " " else 4)
    return canvas.crop(canvas.getbbox())


def print_back():
    rng = np.random.default_rng(21)
    base = np.array([243, 240, 231], np.float32)
    a = np.ones((PH, PW, 3), np.float32) * base
    a += ndimage.gaussian_filter(rng.standard_normal((PH, PW)), 1.0)[..., None] * 2.2      # light grain
    a += ndimage.gaussian_filter(rng.standard_normal((PH, PW)), 40)[..., None] * 40        # faint uneven tone
    yy, xx = np.mgrid[0:PH, 0:PW].astype(float)
    edge = np.minimum.reduce([xx, PW - 1 - xx, yy, PH - 1 - yy])
    e = np.exp(-edge / 70.0)[..., None]
    a = a * (1 - 0.10 * e) + np.array([222, 200, 150]) * 0.10 * e                          # faint yellowed edge
    ink = np.zeros((PH, PW), np.float32)
    lines = ["Mera Sourabh, Class 2.", "Pehla card."]
    y = int(PH * 0.40)
    for i, t in enumerate(lines):
        m = jitter_line(t, 150, 31 + i)
        target = 0.70 * PW if i == 0 else 0.70 * PW * len(t) / len(lines[0]) * 1.25
        target = min(target, 0.70 * PW)
        s = target / m.width
        m = m.resize((int(m.width * s), int(m.height * s)), Image.LANCZOS)
        mm = np.asarray(m, np.float32) / 255
        mm = np.clip(mm * (0.85 + 0.15 * ndimage.gaussian_filter(rng.standard_normal(mm.shape), 2)), 0, 1)
        x0 = int((PW - m.width) / 2 + (-30 if i == 0 else 10))
        ink[y:y + mm.shape[0], x0:x0 + mm.shape[1]] = np.maximum(ink[y:y + mm.shape[0], x0:x0 + mm.shape[1]], mm)
        y += int(mm.shape[0] + 110)
    inkimg = Image.fromarray((ink * 255).astype(np.uint8)).rotate(2, Image.BICUBIC, center=(PW / 2, PH * 0.47))
    ink = np.asarray(inkimg, np.float32)[..., None] / 255 * 0.92
    blue = np.array([0x23, 0x36, 0x7A], np.float32)
    a = a * (1 - ink) + (a * blue / 255) * ink                                              # multiply
    return a


# ---------------------------------------------------------------- the new card (after the ChatGPT edit)
def stage_new():
    raw = Image.open(OUT + "card-new-raw.png").convert("RGB")
    # the edit was asked on a square cream canvas with the card centred at a known size (see ART-MAP Card rework)
    cfg = [int(v) for v in open(OUT + "card-new-raw.box").read().split()]   # x0 y0 x1 y1 of the card on the raw
    card = raw.crop(tuple(cfg)).resize((W, H), Image.LANCZOS)
    a = np.asarray(card, np.float32)
    old = np.asarray(Image.open(OUT + "card-old-blank.png").convert("RGB"), np.float32)
    # levels: match the paper (median of the light pixels) per channel, keep the darks
    def paper(x):
        l = x.mean(2); return np.array([np.median(x[..., c][l > np.percentile(l, 60)]) for c in range(3)])
    po, pn = paper(old), paper(a)
    a = a * (po / pn)[None, None, :]
    a = np.clip(a, 0, 255)
    save(a, OUT + "card-new-nolet.png")
    if LETTER:
        a = marker_letters(a)
    save(a, OUT + "card-new.png")
    parts(a)


def marker_letters(a):
    """P1's words in his sketch-pen hand on the band: the same layout as the old card, a little more jitter, solid ink."""
    old = np.asarray(Image.open(OUT + "card-old.png").convert("RGB"), np.float32)
    blank = np.asarray(Image.open(OUT + "card-old-blank.png").convert("RGB"), np.float32)
    diff = np.abs(old - blank).sum(2) > 60
    diff[230:] = False                      # the band only (the lettering sits in the top 230 px)
    diff = ndimage.binary_opening(diff, iterations=1)
    ys, xs = np.nonzero(diff)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    # tilt of the old lettering on the rectified card (fit a line through the letter mass)
    k = np.polyfit(xs, ys, 1)[0]
    ang = np.degrees(np.arctan(k))
    m = jitter_line("Happy Birthday Mummy", 104, 7, jit_rot=5.0, jit_dy=3.5, jit_sc=(0.95, 1.07))
    tw = x1 - x0
    s = tw / m.width
    m = m.resize((int(m.width * s), int(m.height * s)), Image.LANCZOS).rotate(-ang, Image.BICUBIC, expand=True)
    mm = np.asarray(m, np.float32) / 255
    mm = ndimage.grey_dilation(mm, size=(2, 2))
    mm = np.clip(ndimage.gaussian_filter(mm, 0.7) * 1.3, 0, 1) * 0.95
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    px, py = int(cx - mm.shape[1] / 2), int(cy - mm.shape[0] / 2)
    lay = np.zeros((H, W), np.float32)
    lay[py:py + mm.shape[0], px:px + mm.shape[1]] = mm
    red = np.array([214, 34, 44], np.float32)
    L = lay[..., None]
    return a * (1 - L) + (a * red / 255) * L


def parts(a):
    """Soft-masked part layers for the S5 montage, by REGION of the card (pixel based: the held hands join the boy
    and Mummy into one ink blob, so they are split at x SPLIT). Regions (card px, first match wins):
    sun x < 500 and 200 <= y < 560, plus the band y < 200; heart 540 <= x < 800 and 330 <= y < 580;
    Mummy x >= SPLIT or (x >= 800 and y < 640);
    boy the rest. Grass goes with the boy (left of SPLIT) or Mummy (right). Lettering (LETTER=1) goes with the sun."""
    SPLIT = 712
    paper = np.asarray(Image.open(OUT + "card-new-nolet.png").convert("RGB"), np.float32)
    ref = np.asarray(Image.open(OUT + "card-new.png").convert("RGB"), np.float32)
    # local paper colour: an upper percentile per channel at quarter size (ink is darker or more saturated)
    small = ref[::4, ::4]
    pap = np.stack([ndimage.percentile_filter(small[..., c], 85, size=31) for c in range(3)], -1)
    pap = np.stack([ndimage.zoom(pap[..., c], (H / pap.shape[0], W / pap.shape[1]), order=1) for c in range(3)], -1)
    ink = np.abs(ref - pap[:H, :W]).sum(2) > 55          # marker ink and fills, not the faint pencil lines
    ink = ndimage.binary_opening(ink, iterations=1)
    ink = ndimage.binary_fill_holes(ndimage.binary_closing(ink, iterations=2)) & ink | ndimage.binary_closing(ink, iterations=2)
    # drop the drawn faint pencil guide lines (long thin components): they belong to the paper, not to a part
    lab, n = ndimage.label(ink)
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        px = ref[lab == i]
        lum, chroma = np.median(px.mean(1)), np.median(px.max(1) - px.min(1))
        if (h <= 30 and w >= 8 * h) or (w <= 12 and h >= 40) or (lum > 105 and chroma < 45 and px.shape[0] < 6000):
            ink[lab == i] = False
    ink = ndimage.binary_dilation(ink, iterations=3)
    yy, xx = np.mgrid[0:H, 0:W]
    sun = ((xx < 500) & (yy >= 200) & (yy < 560)) | (yy < 200)      # the sun, and the lettering band
    heart = ~sun & (xx >= 540) & (xx < 800) & (yy >= 330) & (yy < 580)
    mum = ~sun & ~heart & ((xx >= SPLIT) | ((xx >= 800) & (yy < 640)))
    boy = ~sun & ~heart & ~mum
    for k, reg in (("sun", sun), ("heart", heart), ("boy", boy), ("mummy", mum)):
        al = ndimage.gaussian_filter((ink & reg).astype(float), 1.5)
        al = np.clip(al * 1.5, 0, 1)
        save(np.dstack([ref, al * 255]), OUT + f"card-new-{k}.png")


def json_load(p):
    import json
    return json.load(open(p))


if __name__ == "__main__":
    {"old": stage_old, "print": stage_print, "new": stage_new}[sys.argv[1]]()
