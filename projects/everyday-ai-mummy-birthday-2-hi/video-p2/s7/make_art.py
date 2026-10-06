# Bakes S7's card art and copies every S7 panel into video/assets/img/p2/ (and P1's clock into img/p1/). Run from the P2
# project root:   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s7/make_art.py
# Deterministic (fixed seeds, S5's). Quads are hd panel px [TL, TR, BR, BL] (media/art/ART-MAP.md, S7).
#  - the card FRONT (shots 15, 17): S5's lettered card face (video/assets/img/p2/p2s5-card-hero.png, written by
#    video-p2/s5/make_art.py: "HAPPY BIRTHDAY" / "MUMMY" in his copy of the crayon, and the drawing), cropped to its
#    off-white face above the gift strip and warped onto the BLANK face in her hands (p2s7-thumb), on paper pixels only
#    (her thumbs and the bow keep their own pixels), coloured by the drawn paper (per-channel ratio of the two papers'
#    means, the drawn panel's own light gradient carried over), saturation -5 percent. ONE composite for both poses:
#    p2s7-thumb-on = that same composite with the moved thumb laid on top (the edit's changed pixels inside its box,
#    cut at the gift strip's top edge where ART-MAP notes a faint join).
#  - the card INSIDE (shot 18): S5's grown-up hand exactly (Patrick Hand, seed 31, the same three lines "MUMY" /
#    "I LUV YOU." / "SOURABH 2-B", the same jitter and line height), at the SAME place on the LEFT page as S5 wrote it
#    (S5's WRITE_Q taken relative to S5's left page, mapped onto S7's left page), black ink multiplied onto the paper.
import shutil, sys
import numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "s4"))
import make_art as s4                                     # noqa: E402  (S4's bake helpers: warp, paper, text_canvas, ink)

ROOT = HERE.parents[1]
ART = ROOT / "media/art"; OUT = ROOT / "video/assets/img/p2"; OUT1 = ROOT / "video/assets/img/p1"
P1ART = ROOT.parent / "everyday-ai-mummy-birthday-hi/media/art"
GROWN = str(ROOT / "video/assets/fonts/patrickhand-400.ttf")
# v2 (review 1 and Sourabh's G, H): the knock poses, his side waiting, the door opening, her concern then the tease
NEW_V2 = ["knock-back", "knock-hit", "stepback", "dooropen", "door-concern", "door-tease"]
PLAIN = ["dupatta", "door", "mum", "him", "him-up", "ots", "ots-hb", "ots-recog", "ots-read", "hand", "palm", "palm2"]

HERO = OUT / "p2s5-card-hero.png"                          # S5's lettered close-up (as rendered in S5)
HERO_Q = [(213, 672), (1248, 667), (1253, 1720), (208, 1720)]   # its off-white face above the gift strip (ART-MAP)
HERO_BOY = (525, 1350)                                     # the drawn boy's face on the hero (ART-MAP)
THUMB_Q = [(233, 421), (1121, 320), (1199, 1098), (312, 1220)]  # the blank face in her hands (ART-MAP)
THUMB_BOX = (47, 829, 631, 1248)                           # where thumb-on differs from thumb (ART-MAP)
# S5's inside: its left page and where the words sit on it (video-p2/s5/make_art.py WRITE_Q, ART-MAP S5)
S5_PAGE = [(142, 818), (683, 825), (715, 1712), (238, 1753)]
S5_WRITE = [(170, 862), (690, 868), (700, 1330), (182, 1334)]
LEFT_PAGE = [(160, 428), (720, 512), (720, 1372), (172, 1292)]  # p2s7-inside left page (re-measured: as ART-MAP)
INK = (0x1E, 0x1F, 0x26)

def load(n): return np.asarray(Image.open(ART / f"p2s7-{n}-hd.png").convert("RGB")).astype(float)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / f"p2s7-{n}.png")

def homog(src, dst):
    """3x3 homography mapping src quad -> dst quad"""
    A, b = [], []
    for (x, y), (X, Y) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -x * X, -y * X]); b.append(X)
        A.append([0, 0, 0, x, y, 1, -x * Y, -y * Y]); b.append(Y)
    h = np.linalg.solve(np.array(A, float), np.array(b, float))
    return np.append(h, 1).reshape(3, 3)

def apply(H, p):
    v = H @ np.array([p[0], p[1], 1.0]); return (v[0] / v[2], v[1] / v[2])

def card_front(base):
    """S5's lettered face warped onto the blank face of `base` (paper pixels only). Returns (panel, alpha)."""
    hero = Image.open(HERO).convert("RGB")
    W, H = s4.qsize(HERO_Q); cw, ch = int(round(W)), int(round(H))
    # hero face -> a flat canvas (its own quad), then canvas -> the thumb quad (two warps, both 2x supersampled)
    flat = hero.transform((cw, ch), Image.QUAD, sum(([x, y] for x, y in (HERO_Q[0], HERO_Q[3], HERO_Q[2], HERO_Q[1])), []), Image.BICUBIC)
    f = np.asarray(flat, float)
    size = (base.shape[1], base.shape[0])
    rgb = np.stack([np.asarray(s4.warp(Image.fromarray(f[..., k].astype(np.uint8)), THUMB_Q, size), float) for k in range(3)], -1)
    inq = s4.quad_mask(THUMB_Q, size, inset=3)
    pap = s4.paper(base, 150) * inq
    pap = ndimage.binary_opening(pap > 0.5, iterations=2).astype(float)
    alpha = np.clip(ndimage.gaussian_filter(pap, 1.2), 0, 1) * inq
    # colour: the drawn paper's light. Per-channel ratio of the two papers' means, then the drawn panel's own low-passed
    # light gradient (relative to its mean) carried over the face
    hero_paper = f[(f.mean(2) > 200) & ((f.max(2) - f.min(2)) < 60)].mean(0)
    m = pap > 0.5; base_paper = base[m].mean(0)
    lum = ndimage.gaussian_filter(base.mean(2) * pap, 40) / np.maximum(ndimage.gaussian_filter(pap, 40), 1e-3)
    grad = np.clip(lum / base[m].mean(), 0.8, 1.15)[..., None]
    out = rgb * (base_paper / hero_paper)[None, None, :] * grad
    g = out.mean(2, keepdims=True); out = g + (out - g) * 0.95       # saturation -5 percent
    A = alpha[..., None]
    print(f"card front: hero paper {hero_paper.round(0)}, drawn paper {base_paper.round(0)}, ratio {(base_paper / hero_paper).round(3)}")
    return base * (1 - A) + np.clip(out, 0, 255) * A, alpha

def strip_line_y(x):
    """the gift strip's top edge (the quad's bottom edge BL -> BR, extended)"""
    (x0, y0), (x1, y1) = THUMB_Q[3], THUMB_Q[2]
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def thumb_layer(base, on):
    """the moved thumb: thumb-on's changed pixels inside its box, above the gift strip's top edge, feathered"""
    d = np.abs(on - base).max(2) > 14
    x0, y0, x1, y1 = THUMB_BOX; box = np.zeros_like(d); box[y0:y1, x0:x1] = True
    yy, xx = np.mgrid[0:d.shape[0], 0:d.shape[1]]
    above = yy < strip_line_y(xx) - 2
    m = d & box & above
    m = ndimage.binary_closing(m, iterations=6); m = ndimage.binary_opening(m, iterations=2)
    m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m)
    if n > 1:                                               # keep the thumb (the biggest piece) only
        sizes = ndimage.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sizes)))
    m = ndimage.binary_dilation(m, iterations=3)
    return np.clip(ndimage.gaussian_filter(m.astype(float), 2.0), 0, 1) * box

def inside(base, seed=31):
    """S5's three lines at S5's place on the page (S5 WRITE_Q relative to S5's left page -> S7's left page)"""
    Hm = homog(S5_PAGE, LEFT_PAGE); q = [apply(Hm, p) for p in S5_WRITE]
    s4.FONT = GROWN
    can, size, _ = s4.text_canvas(["MUMY", "I LUV YOU.", "SOURABH 2-B"], q, 0.94, jitter=(2.5, 0.03, 3), seed=seed, lh=1.12, max_h=0.92)
    s4.FONT = str(ROOT / "video/assets/fonts/gaegu-700.ttf")
    m = ndimage.grey_dilation(np.asarray(can, float) / 255, size=(2, 2))
    rng = np.random.default_rng(seed)
    m = ndimage.gaussian_filter(m * np.clip(0.88 + 0.12 * ndimage.gaussian_filter(rng.standard_normal(m.shape), 1.0), 0.7, 1), 0.5)
    al = np.asarray(s4.warp(Image.fromarray((m * 255).astype(np.uint8)), q, (base.shape[1], base.shape[0])), float) / 255
    al *= s4.paper(base)
    ys, xs = np.nonzero(al > 0.2)
    print(f"inside: words quad {[tuple(round(v) for v in p) for p in q]}; cap {s4.cap_px(q, size):.0f} frame px at scale 1.0;"
          f" ink box x {xs.min()}..{xs.max()} y {ys.min()}..{ys.max()} hd")
    return s4.ink(base, al, INK, 0.92)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True); OUT1.mkdir(parents=True, exist_ok=True)
    for n in PLAIN: shutil.copy(ART / f"p2s7-{n}-hd.png", OUT / f"p2s7-{n}.png")
    for n in NEW_V2:                                       # v2 panels, wired by make_s7.py as soon as they exist
        if (ART / f"p2s7-{n}-hd.png").exists(): shutil.copy(ART / f"p2s7-{n}-hd.png", OUT / f"p2s7-{n}.png")
    shutil.copy(P1ART / "s8a-clock-hd.png", OUT1 / "s8a-clock.png")
    for m in ("door", "mum", "him", "door-tease"):                       # the three mouth sets (media/art/mouths, ART-MAP S7)
        if not (ART / f"mouths/p2s7-{m}/mouth3.png").exists(): continue
        d = ROOT / f"video/assets/img/mouths/p2s7-{m}"; d.mkdir(parents=True, exist_ok=True)
        for k in range(4): shutil.copy(ART / f"mouths/p2s7-{m}/mouth{k}.png", d / f"mouth{k}.png")
    base = load("thumb"); on = load("thumb-on")
    card, alpha = card_front(base); save(card, "thumb")
    t = thumb_layer(base, on)[..., None]; save(card * (1 - t) + on * t, "thumb-on")
    Hb = homog(HERO_Q, THUMB_Q); bx, by = apply(Hb, HERO_BOY)
    print(f"the drawn boy's face lands at {bx:.0f},{by:.0f} hd px in p2s7-thumb (ART-MAP target 559,904)")
    save(inside(load("inside")), "inside")
    np.save(HERE / "thumb-mask.npy", t[..., 0].astype(np.float32)) if "--mask" in sys.argv else None
