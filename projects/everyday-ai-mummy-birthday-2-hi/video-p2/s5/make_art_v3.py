# S5 v3 art (DOCTOR.md rebuild): copies the new panels into video/assets/img/p2/ and BAKES the card faces into static
# panels (nothing moves; the making is hard swaps between baked states). A missing art file becomes a labelled 1440 x 2560
# PLACEHOLDER under the final name (listed in placeholders-v3.json); a bake whose source is missing is skipped.
#   /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s5/make_art_v3.py     (from P2)
# Quads are hd panel px [TL, TR, BR, BL]. PLACEHOLDER values until the art lands: measure them on 40 px gridded crops,
# then re-run. Card faces go on by MULTIPLY through make_art.py's paper() mask, so his drawn hands and pens stay on top.
import json, sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import make_art as A            # warp, sub, paper, multiply, old_on, new_on, ink_layers, hpon (v2 helpers, unchanged)
ART, CARD, OUT = A.ART, A.CARD, A.OUT

# ---- quads (hd px), RE-measured 2026-10-07 18:45 on the re-cropped art (same-size cards; 40 px gridded crops)
CAMFEED_CARD = [(836, 1616), (1268, 1540), (1312, 1800), (880, 1892)]   # the blank white card in p2s5-camfeed (lower right)
DRAW_L = [(536, 1289), (900, 1206), (944, 1431), (578, 1513)]               # draw-a: the old card by the box
DRAW_L_B = [(536, 1289), (905, 1206), (944, 1433), (578, 1513)]           # draw-b: the old card (the panel redrew it a little lower)
DRAW_R = [(608, 1610), (968, 1543), (1024, 1801), (659, 1864)]           # draw-a: the cream piece (BR under his hand, from the edges)
DRAW_R_B = [(603, 1615), (938, 1548), (986, 1794), (640, 1847)]       # draw-b: the cream piece (BR, BL under his hands)
SIDE_L = [(308, 1344), (652, 1312), (668, 1532), (328, 1564)]          # side2: the old card (left)
SIDE_R = [(704, 1300), (1088, 1264), (1108, 1496), (724, 1536)]        # side2: his new card (right; fingertips on its right edge)

NEW = {   # art file stem -> what it shows (placeholder label)
    "p2s5-hpon": ["band behind his neck, hands on the cups", "(v3c opening, pose 1)"],
    "p2s5-hpon-lift": ["cups at his cheeks, band still behind neck", "(pose 2)"],
    "p2s5-hpon-on": ["headphones fully ON, hands leaving", "(pose 3)"],
    "p2s5-pov-hand": ["POV: his right hand holds the phone", "screen flat grey; rug and things behind, blurred"],
    "p2s5-camfeed": ["camera view, cel style: wedding card top,", "6 pens left, BLANK white card lower right"],
    "p2s5-listen2": ["listening hard, LEFT palm on the ear cup", "phone low, eyes on his things, no cloche"],
    "p2s5-listen2-smile": ["listen2 + a small soft smile starting", "eyes shining, a breath out"],
    "p2s5-cut2": ["top-down: scissors IN the cream page", "cut slit behind the blades, pencil rectangle"],
    "p2s5-draw-a": ["old card PROPPED, cream piece in front", "yellow pen in hand, both cards blank"],
    "p2s5-draw-b": ["same view, PINK pen in hand", "yellow capped; row red blue green black"],
    "p2s5-side2": ["the two cards side by side, same size", "fingertips letting go of the new one"],
}
OPTIONAL = ["p2s5-whisper-plead"]   # small-fix sheet tile 4: used for shot 4 only if it exists (no placeholder)
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

def font(n):
    try: return ImageFont.truetype(FONT, n)
    except OSError: return ImageFont.load_default()

def placeholder(name, what):
    W, H = 1440, 2560
    im = Image.new("RGB", (W, H), (24, 28, 44)); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.line([(x, 0), (x, H)], fill=(38, 44, 66), width=2)
    for y in range(0, H, 120): d.line([(0, y), (W, y)], fill=(38, 44, 66), width=2)
    d.rectangle([40, 40, W - 40, H - 40], outline=(255, 120, 120), width=10)
    d.text((W / 2, 300), "PLACEHOLDER", font=font(110), fill=(255, 120, 120), anchor="mm")
    d.text((W / 2, 440), name, font=font(84), fill=(240, 240, 255), anchor="mm")
    y = 2150
    for ln in what: d.text((W / 2, y), ln, font=font(48), fill=(200, 210, 240), anchor="mm"); y += 66
    return im

# the lettering comes LAST (2026-10-07): card-new-sun.png carries the "Happy Birthday Mummy" band (rows < 170) above the
# sun (rows >= 240, a clean empty gap between): "sun" = the sun only, "letters" = the band only, split at row 200
_ink_v2 = A.ink_layers
LET_ROW = 200
def ink_layers(names):
    acc = None
    for n in names:
        if n in ("sun", "letters"):
            im = Image.open(CARD / "card-new-sun.png").convert("RGBA"); arr = np.asarray(im).copy()
            if n == "sun": arr[:LET_ROW, :, 3] = 0
            else: arr[LET_ROW:, :, 3] = 0
            im = Image.fromarray(arr, "RGBA")
        else:
            im = Image.open(CARD / f"card-new-{n}.png").convert("RGBA")
        acc = im if acc is None else Image.alpha_composite(acc, im)
    return acc
A.ink_layers = ink_layers

def load(p): return np.asarray(Image.open(p).convert("RGB")).astype(float)
def save(a, name): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / f"{name}.png"); print("baked", name)

def roughen(a, quad, parts):
    """his copy, not a reprint: the full card-new ink warped with a 1.5 px line jitter and 10 percent less saturation"""
    ink = A.ink_layers(parts); arr = np.asarray(ink).astype(float)
    rng = np.random.default_rng(5); h, w = arr.shape[:2]
    dx = ndimage.gaussian_filter(rng.standard_normal((h, w)), 6); dy = ndimage.gaussian_filter(rng.standard_normal((h, w)), 6)
    dx *= 1.5 / (np.abs(dx).max() + 1e-9); dy *= 1.5 / (np.abs(dy).max() + 1e-9)
    yy, xx = np.mgrid[0:h, 0:w]
    arr = np.stack([ndimage.map_coordinates(arr[..., c], [yy + dy, xx + dx], order=1) for c in range(4)], -1)
    g = arr[..., :3].mean(2, keepdims=True); arr[..., :3] = g + (arr[..., :3] - g) * 0.9
    cv = A.warp(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA"), quad, (a.shape[1], a.shape[0]))
    return A.multiply(a, cv, A.paper(a, quad), (250, 221, 177))

def main():
    ph, skipped = [], []
    for name, what in NEW.items():
        src = ART / f"{name}-hd.png"
        if src.exists():
            Image.open(src).convert("RGB").save(OUT / f"{name}.png"); print("copied", name)
        else:
            placeholder(name, what).save(OUT / f"{name}.png"); ph.append(name); print("PLACEHOLDER", name)
    for name in OPTIONAL:
        if (ART / f"{name}-hd.png").exists(): Image.open(ART / f"{name}-hd.png").convert("RGB").save(OUT / f"{name}.png"); print("copied", name)
    # the fixed hpon / whisper (small-fix sheet tiles 1, 2, 5 replace media/art/p2s5-{hpon,whisper}-hd.png in place)
    for n in ("whisper",): Image.open(ART / f"p2s5-{n}-hd.png").convert("RGB").save(OUT / f"p2s5-{n}.png")
    # v3c (2026-10-07): the three headphone poses are their own camera (slightly wider than whisper): copied as drawn,
    # no longer composited onto whisper's room (make_art.hpon() is v2's)
    real = lambda n: n not in ph
    # the feed: the OLD CARD (aged, lettered) multiplied onto the drawn blank white card
    if real("p2s5-camfeed"): save(A.old_on(load(ART / "p2s5-camfeed-hd.png"), CAMFEED_CARD), "p2s5-camfeed")
    else: skipped.append("camfeed card face")
    # the making: draw-a (sun; + heart at the swap), draw-b (+ boy; + Mummy at the swap), side2 (complete, roughened)
    for base, steps, ql, qr in (("p2s5-draw-a", [["sun"], ["sun", "heart"]], DRAW_L, DRAW_R), ("p2s5-draw-b", [["sun", "heart", "boy"], ["sun", "heart", "boy", "mummy"], ["sun", "heart", "boy", "mummy", "letters"]], DRAW_L_B, DRAW_R_B)):
        if real(base):
            a0 = A.old_on(load(ART / f"{base}-hd.png"), ql)
            for k, parts in enumerate(steps): save(A.new_on(a0, qr, parts), f"{base}-{k}")
        else:
            for k in range(3): Image.open(OUT / f"{base}.png").save(OUT / f"{base}-{k}.png")
            skipped.append(f"{base} card faces")
    if real("p2s5-side2"):
        save(roughen(A.old_on(load(ART / "p2s5-side2-hd.png"), SIDE_L), SIDE_R, ["sun", "heart", "boy", "mummy", "letters"]), "p2s5-side2")
    else: skipped.append("side2 card faces")
    json.dump(ph, open(HERE / "placeholders-v3.json", "w"), indent=1)
    print("placeholders:", ph or "none", "| skipped bakes:", skipped or "none")

if __name__ == "__main__":
    main()
