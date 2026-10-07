# Bakes S7's art and copies every S7 panel into video/assets/img/p2/ (and P1's clock into img/p1/). Run from the P2
# project root:   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s7/make_art.py
# v5 (STORYBOARD-v4, the CARD REWORK; v3/v4 bakes are in git history). Deterministic. Quads are hd panel px [TL, TR, BR, BL].
#  - RE-LAY: the v3 face edits (door-concern/-tease/-notice, ots2-offer-hb, ots2-down, ots2-press-up) laid on the v4 bases:
#    the new base wherever its own edit changed the old base, EXCEPT where the face edit changed the old base (so the
#    tease/notice chins keep their own pixels where they meet the shawl edit), feathered. Saved as <face>-v4.
#  - THE NEW CARD (CARD-ASSETS, LETTER=1): media/art/card/card-new.png (1.15 : 1) on the blank card in pov-him, pov-grin,
#    pov-card (and pov-thumb under its thumb). The drawn S7 cards are about 1.6 : 1, so the drawing is set on a wider
#    sheet of its own paper (stretched 1.15x across, then cream margins), placed so the drawn boy's face lands where the
#    pov-thumb edit put the thumb (ART-MAP: 552,1529 on pov-card). Paper pixels only (fingers keep their pixels),
#    coloured by the drawn paper's light.
#  - pov-thumb: the same composite made on the edit itself (paper pixels only: the thumb and hand keep their pixels).
#  - palm-v4c: rebuilt from palm-v4b + the raw edit with a cut along the least-different seam, so her braid and dupatta
#    do not break where the old mask ended (the media/art file is not touched).
#  - CROP: make_s7.py's CROP boxes, after every copy and bake.
# The helpers are S7-local (S4's make_art.py is rebuilt in parallel; nothing is imported from it).
import json, shutil, subprocess
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"; OUT1 = ROOT / "video/assets/img/p1"
P1ART = ROOT.parent / "everyday-ai-mummy-birthday-hi/media/art"
CARD = ART / "card/card-new.png"

# panels used unchanged (v3 and the v4 art)
PLAIN = ["knock-back", "knock-hit", "dupatta", "stepback", "dooropen-braid", "him", "him-up", "door-v4", "mum-hand-v4",
         "hide-v4", "two-step-v4", "ots2-offer-v4", "ots2-take", "ots2-v4", "ots2-recog-soft", "ots2-press-v4",
         "palm-v4", "palm-v4b"]
# face edits re-laid on the new bases: name -> (old base, new base)
RELAY = {"door-concern": ("door", "door-v4"), "door-tease": ("door", "door-v4"), "door-notice": ("door", "door-v4"),
         "ots2-offer-hb": ("ots2-offer", "ots2-offer-v4"), "ots2-down": ("ots2", "ots2-v4"),
         "ots2-press-up": ("ots2-press", "ots2-press-v4")}
# the blank card faces (measured on the paper mask at full size; the lower corners under his fingers extended)
Q_HIM = [(591, 1158), (896, 1154), (898, 1342), (593, 1347)]
Q_GRIN = [(560, 1150), (884, 1142), (886, 1347), (562, 1352)]
Q_CARD = [(160, 1112), (1267, 1054), (1284, 1760), (178, 1806)]          # ART-MAP, U TR
THUMB_PT = (552, 1529)                                                    # ART-MAP: the drawn boy's face on pov-card
POV_TPOLY = [(0, 1380), (100, 1405), (160, 1392), (168, 1400), (290, 1400), (290, 1530), (380, 1528), (500, 1513), (556, 1514),
             (576, 1540), (562, 1580), (470, 1602), (342, 1652), (330, 1720), (350, 1780), (300, 1900), (300, 2240), (0, 2240)]
STRETCH, WIDE = 1.15, 1.60                                                # the drawing 1.15x across, on a 1.6 : 1 sheet

def load(n): return np.asarray(Image.open(ART / f"p2s7-{n}-hd.png").convert("RGB")).astype(float)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / f"p2s7-{n}.png")

# ---- small geometry helpers (as S4's, local)
def homog(src, dst):
    A, b = [], []
    for (x, y), (X, Y) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -x * X, -y * X]); b.append(X)
        A.append([0, 0, 0, x, y, 1, -x * Y, -y * Y]); b.append(Y)
    return np.append(np.linalg.solve(np.array(A, float), np.array(b, float)), 1).reshape(3, 3)

def apply(H, p):
    v = H @ np.array([p[0], p[1], 1.0]); return (v[0] / v[2], v[1] / v[2])

def warp(canvas, quad, size):
    """canvas (PIL) onto quad of a panel of size (W, H), 2x supersampled"""
    W, H = size; w, h = canvas.size
    Hm = homog([(x * 2, y * 2) for x, y in quad], [(0, 0), (w, 0), (w, h), (0, h)])   # panel(2x) -> canvas
    c = (Hm / Hm[2, 2]).flatten()[:8]
    big = canvas.transform((W * 2, H * 2), Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
    return big.resize((W, H), Image.LANCZOS)

def quad_mask(quad, size, inset=0):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon(quad, fill=255)
    if inset: m = m.filter(ImageFilter.MinFilter(2 * inset + 1))
    return np.asarray(m, float) / 255

def paper(a, lo=150):
    lum = a.mean(2); chroma = a.max(2) - a.min(2)
    return ((lum > lo) & (chroma < 120)).astype(float)

# ---- the re-lay
def relay(face, old, new):
    o, f, n = load(old), load(face), load(new)
    base_ch = np.abs(n - o).max(2) > 10
    face_ch = ndimage.binary_dilation(np.abs(f - o).max(2) > 10, iterations=6)
    m = ndimage.binary_closing(base_ch & ~face_ch, iterations=3)
    m = np.clip(ndimage.gaussian_filter(m.astype(float), 2.0), 0, 1)[..., None]
    print(f"relay {face} on {new}: {int((base_ch & face_ch).sum())} px where both edits changed (kept from the face edit)")
    return f * (1 - m) + n * m

# ---- the new card on a wide sheet
def wide_card():
    """card-new set on a 1.6 : 1 sheet of its own paper; returns (PIL canvas, the boy's face fraction on it)"""
    c = Image.open(CARD).convert("RGB"); w, h = c.size
    # where the boy's face is on card-new: the ART-MAP mark on pov-card back through the plain warp it was made with
    Hm = homog(Q_CARD, [(0, 0), (w, 0), (w, h), (0, h)]); u0, v0 = apply(Hm, THUMB_PT)
    dw = round(w * STRETCH); W = round(h * WIDE)
    L = int(round((u0 / w) * W - u0 * STRETCH)); L = max(0, min(W - dw, L))
    a = np.asarray(c, float)
    pap = np.median(a[(a.mean(2) > 200) & ((a.max(2) - a.min(2)) < 90)], 0)
    rng = np.random.default_rng(31)
    sheet = pap[None, None, :] + ndimage.gaussian_filter(rng.standard_normal((h, W)), 0.8)[..., None] * 2.5
    sheet[:, L:L + dw] = np.asarray(c.resize((dw, h), Image.LANCZOS), float)
    # soften the join (12 px) so no seam line shows
    for x0 in (L, L + dw):
        a0, a1 = max(0, x0 - 12), min(W, x0 + 12)
        if a1 - a0 > 2:
            band = ndimage.gaussian_filter1d(sheet[:, a0:a1], 4, axis=1); sheet[:, a0:a1] = band
    fx = (L + u0 * STRETCH) / W
    print(f"wide card: {W}x{h}, drawing at x {L}..{L + dw}, the boy's face {u0:.0f},{v0:.0f} on card-new -> {fx:.3f} across (was {u0 / w:.3f})")
    return Image.fromarray(np.clip(sheet, 0, 255).astype(np.uint8)), (fx, v0 / h)

def card_on(base, quad, sheet, sat=0.95, specks=False):
    size = (base.shape[1], base.shape[0])
    rgb = np.asarray(warp(sheet, quad, size), float)
    inq = quad_mask(quad, size, inset=2)
    pap = ndimage.binary_opening((paper(base, 150) * inq) > 0.5, iterations=2)
    if specks:     # small non-paper islands on the face (the edit's drawing specks round the thumb tip) become paper
        isl = (inq > 0.5) & ~pap; lab, n = ndimage.label(isl); sz = ndimage.sum(isl, lab, range(1, n + 1))
        small = np.isin(lab, 1 + np.nonzero(sz < 600)[0]); pap = pap | ndimage.binary_dilation(small, iterations=2)
    # 2026-10-08 (the "finger overlapping" bug): her thumb's light highlights passed as paper, so the drawing was laid over
    # her thumb. Skin (red well over green, coloured) is never paper; dilated 3 px so the thumb's outline stays on top too.
    r_, g_, b_ = base[..., 0], base[..., 1], base[..., 2]
    skin = ((r_ - g_) > 55) & ((base.max(2) - base.min(2)) > 70)
    skin = ndimage.binary_dilation(ndimage.binary_opening(skin, iterations=1), iterations=3)
    pap = pap & ~skin
    pap = pap.astype(float)
    alpha = np.clip(ndimage.gaussian_filter(pap, 1.0), 0, 1) * inq
    s = np.asarray(sheet, float); sp = s[(s.mean(2) > 200) & ((s.max(2) - s.min(2)) < 90)].mean(0)
    m = pap > 0.5; bp = base[m].mean(0)
    lum = ndimage.gaussian_filter(base.mean(2) * pap, 30) / np.maximum(ndimage.gaussian_filter(pap, 30), 1e-3)
    grad = np.clip(lum / base[m].mean(), 0.8, 1.15)[..., None]
    out = rgb * (bp / sp)[None, None, :] * grad
    g = out.mean(2, keepdims=True); out = g + (out - g) * sat
    A = alpha[..., None]
    return base * (1 - A) + np.clip(out, 0, 255) * A

def skin_layer(base, ed):
    """the pov-thumb edit's thumb and hand only: changed pixels inside the ART-MAP polygon that are skin (or the
    bangle/sleeve outside the card), never the edit's lighter paper or specks"""
    size = (base.shape[1], base.shape[0])
    d = np.abs(ed - base).max(2) > 18
    poly = quad_mask(POV_TPOLY, size) > 0.5
    r, g, b = ed[..., 0], ed[..., 1], ed[..., 2]
    skin = (r > g + 12) & (g > b + 8) & (r > 120) & (ed.max(2) - ed.min(2) > 45)
    inq = quad_mask(Q_CARD, size) > 0.5
    m = d & poly & np.where(inq, skin, True)
    m = ndimage.binary_opening(m, iterations=2); m = ndimage.binary_closing(m, iterations=4); m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sz)))
    m = m & np.where(inq, skin | ndimage.binary_erosion(m, iterations=3), True)
    return np.clip(ndimage.gaussian_filter(m.astype(float), 1.0), 0, 1)

def palm_v4c():
    """palm-v4b + the v4c raw (ART-MAP: at 150,448 size 1000): his hand and eyes as the ART-MAP mask; her arms, the card
    and her braid down to a least-different seam (never above y 1340 right of x 900: her old forearm is under it)"""
    B = Image.open(ART / "p2s7-palm-v4b-hd.png").convert("RGB")
    R = Image.open(ART / "edits/cr-p2s7-palm-v4c-raw1.png").convert("RGB").resize((1000, 1000), Image.LANCZOS)
    L = B.copy(); L.paste(R, (150, 448)); b, l = np.asarray(B, float), np.asarray(L, float)
    cost = ndimage.gaussian_filter(np.abs(b - l).sum(2), 2)
    x0, x1, ya, yb = 560, 1146, 1100, 1440
    C = cost[ya:yb, x0:x1].copy(); C[:1340 - ya, 900 - x0:] += 1e4; H, W = C.shape
    acc = C.copy(); back = np.zeros((H, W), int)
    for x in range(1, W):
        for y in range(H):
            lo, hi = max(0, y - 2), min(H, y + 3); k = int(np.argmin(acc[lo:hi, x - 1])); acc[y, x] += acc[lo + k, x - 1]; back[y, x] = lo + k
    ys = np.zeros(W, int); ys[-1] = int(np.argmin(acc[:, -1]))
    for x in range(W - 1, 0, -1): ys[x - 1] = back[ys[x], x]
    m = np.zeros(b.shape[:2])
    for i, x in enumerate(range(x0, x1)): m[700:ys[i] + ya, x] = 1
    img = Image.new("L", B.size, 0); d = ImageDraw.Draw(img)
    d.polygon([(420, 640), (780, 640), (860, 700), (860, 1100), (560, 1300), (420, 1260)], fill=255)
    d.polygon([(780, 640), (860, 700), (1146, 700), (1146, 1100), (560, 1100)], fill=255)
    d.ellipse((330, 620, 600, 900), fill=255)
    m = ndimage.gaussian_filter(np.maximum(m, np.asarray(img) / 255), 4)
    clip = np.zeros_like(m); clip[450:1446, 152:1147] = 1; m = np.minimum(m, clip)
    print(f"palm-v4c: seam y {ys.min() + ya}..{ys.max() + ya}")
    return b * (1 - m[..., None]) + l * m[..., None]

FW_, FH_ = 1440, 2560
def crop(n, box):
    x, y, w = box; h = round(w * 16 / 9)
    im = Image.open(OUT / f"p2s7-{n}.png").convert("RGB")
    assert y + h <= im.size[1] + 1 and x + w <= im.size[0], (n, box, im.size)
    im.crop((x, y, x + w, y + h)).resize((FW_, FH_), Image.LANCZOS).save(OUT / f"p2s7-{n}.png")

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True); OUT1.mkdir(parents=True, exist_ok=True)
    for n in PLAIN: shutil.copy(ART / f"p2s7-{n}-hd.png", OUT / f"p2s7-{n}.png")
    shutil.copy(P1ART / "s8a-clock-hd.png", OUT1 / "s8a-clock.png")
    for m in ("door", "mum", "him", "door-tease", "door-notice", "ots2", "give-v8"):   # the v3 mouth sets (ART-MAP S7), reused
        d = ROOT / f"video/assets/img/mouths/p2s7-{m}"; d.mkdir(parents=True, exist_ok=True)
        if not all((ART / f"mouths/p2s7-{m}/mouth{k}.png").exists() for k in range(4)):
            print(f"mouth set p2s7-{m} not there (being made): skipped"); continue
        for k in range(4): shutil.copy(ART / f"mouths/p2s7-{m}/mouth{k}.png", d / f"mouth{k}.png")
    for face, (old, new) in RELAY.items():
        # 2026-10-07 (lid stays fallen): the art agent now delivers the finished <face>-v4-hd (dome removed); use it as is.
        # The relay from the old face edit would bring the dome back (the old door-concern/tease/notice still have it).
        if (ART / f"p2s7-{face}-v4-hd.png").exists(): save(load(f"{face}-v4"), f"{face}-v4"); print(f"{face}-v4: delivered art used (no relay)")
        else: save(relay(face, old, new), f"{face}-v4")
    sheet, _ = wide_card()
    save(card_on(load("pov-him"), Q_HIM, sheet), "pov-him")
    save(card_on(load("pov-grin"), Q_GRIN, sheet), "pov-grin")
    pc = load("pov-card"); card = card_on(pc, Q_CARD, sheet); save(card, "pov-card")
    # pov-thumb: the card composited on the EDIT itself (paper pixels only), so its moved thumb and hand keep their own
    # pixels and the paper where the old thumb was gets the drawing too (a skin layer over pov-card left a blank patch)
    save(card_on(load("pov-thumb"), Q_CARD, sheet, specks=True), "pov-thumb")
    save(palm_v4c(), "palm-v4c")
    CROP = json.loads(subprocess.run(["python3", str(HERE / "make_s7.py"), "--crops"], capture_output=True, text=True, check=True).stdout)
    for n, box in CROP.items():
        if (OUT / f"p2s7-{n}.png").exists() and n != "ots2": crop(n, box)
    print("cropped:", ", ".join(n for n in CROP if n != "ots2"))
