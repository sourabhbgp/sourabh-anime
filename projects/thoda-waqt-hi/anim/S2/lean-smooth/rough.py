"""Lean-smooth roughs (the motion guide): his head (cut from draw/D5a.png) placed on the LOCKED plate at a set angle
about his collar, so the head path is a steady arc by construction. Codex then only cleans each rough in place.
  .venv-parler/bin/python rough.py [--base comp-clean.png]   -> rough/R1..R6.png, rough/sheet.jpg
Angles (head centre against the collar, 0 = straight up, + = toward her): 16a -13 | D1 -8, D2 0, D3 9, D4 18, D5 27,
D6 35 | D7 42 (the chain drawing) | 16c 47.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ALPHA = {1: -8, 2: 0, 3: 9, 4: 18, 5: 27, 6: 35}
A_SRC = 20.0                              # the head's angle in draw/D5a.png
PIV = (364, 783)                          # the locked collar (yellow centroid of P599)
SHIFT = (22, 14)                          # D5a collar (342,769) -> the locked collar
OFF = (200, 400)


def poly(pts, feather=2.0, size=(941, 1672)):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon([(x + OFF[0], y + OFF[1]) for x, y in pts], fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather)) if feather else m


HEAD = [(78, 150), (88, 95), (138, 48), (220, 30), (302, 50), (348, 110), (354, 175), (337, 212), (303, 255), (306, 272),
        (277, 302), (240, 312), (216, 332), (207, 350), (150, 350), (150, 300), (120, 272), (93, 237), (83, 190)]
HAND = [(213, 215), (222, 188), (238, 172), (262, 166), (276, 180), (288, 203), (310, 196), (330, 208), (334, 240),
        (326, 290), (336, 330), (347, 350), (340, 374), (292, 390), (280, 360), (262, 330), (240, 300), (222, 262)]
ARM = [(345, 350), (420, 410), (500, 466), (575, 510), (600, 530), (600, 598), (560, 602), (520, 594), (470, 558),
       (400, 504), (330, 444), (292, 390)]            # her left forearm (hand = HAND), hinge = her elbow
ELBOW = (790, 960)
PHI = {1: 16, 2: 11, 3: 6, 4: 2, 5: 0, 6: 0}          # her forearm swung down (deg) before her hand reaches his head
HFILL = [(250, 330), (345, 340), (430, 400), (520, 455), (600, 500), (600, 610), (500, 600), (380, 520), (290, 420)]
RFILL = [(172, 155), (215, 100), (300, 80), (375, 90), (408, 135), (410, 240), (402, 300), (388, 348), (345, 375),
         (268, 378), (228, 352), (192, 292), (172, 220)]


def head_sprite():
    src = Image.open(HERE / "draw" / "D5a.png").convert("RGB")
    a = np.asarray(src).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    bg = ((g > r + 8) & (g > b)) | ((np.minimum(np.minimum(r, g), b) > 105) & (abs(r - b) < 28)) | \
         ((r > 90) & (r < 190) & (g > 60) & (g < 130) & (b > 30) & (b < 110) & (r - b > 25) & (r - g < 45) & (a.sum(2) < 380))
    m = np.asarray(poly(HEAD, 0)) > 0
    m &= ~bg
    from scipy import ndimage as ndi
    m = ndi.binary_closing(m, iterations=3)
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    k = 1 + int(np.argmax(ndi.sum(m, lab, range(1, n + 1))))
    m = ndi.binary_fill_holes(lab == k)
    al = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    spr = src.convert("RGBA")
    spr.putalpha(al)
    lay = Image.new("RGBA", src.size, (0, 0, 0, 0))
    lay.paste(spr, SHIFT)
    return lay


def clean_base(base):
    """The base without his head: the wall/sill tiled in from the left, her shoulder side from draw/D1a.png."""
    a = np.asarray(base).copy()
    d1 = np.asarray(Image.open(HERE / "draw" / "D1a.png").convert("RGB"))
    fill = a.copy()
    for x in range(372, 545):
        fill[:, x] = a[:, 302 + (x - 372) % 68]
    fill[:, 545:] = d1[:, 545:]
    m = np.maximum(np.asarray(poly(RFILL, 4.0), np.float32), np.asarray(poly(HFILL + HAND, 3.0), np.float32))[..., None] / 255
    return Image.fromarray((a * (1 - m) + fill * m + 0.5).astype(np.uint8))


def build(base_path):
    base = Image.open(base_path).convert("RGB")
    d7 = Image.open(HERE / "comp" / "D7.png").convert("RGB")
    hand = d7.convert("RGBA")
    from PIL import ImageChops
    hand.putalpha(ImageChops.lighter(poly(HAND, 1.2), poly(ARM, 1.2)))
    clean = clean_base(base) if "--base" not in sys.argv else base
    clean.save(HERE / "rough" / "clean-rough.png")
    poly(RFILL, 0).save(HERE / "rough" / "R-mask.png")
    poly(HFILL + HAND, 0).save(HERE / "rough" / "H-mask.png")
    spr = head_sprite()
    (HERE / "rough").mkdir(exist_ok=True)
    tiles = []
    for k, al in ALPHA.items():
        lay = spr.rotate(-(al - A_SRC), resample=Image.BICUBIC, center=PIV)
        im = clean.convert("RGBA")
        im.alpha_composite(lay)
        hk = hand.rotate(PHI[k], resample=Image.BICUBIC, center=ELBOW)     # + = counter-clockwise on screen: hand down-left
        im.alpha_composite(hk)
        im = im.convert("RGB")
        lay.getchannel("A").save(HERE / "rough" / f"head-mask-{k}.png")
        hk.getchannel("A").save(HERE / "rough" / f"arm-mask-{k}.png")
        im.save(HERE / "rough" / f"R{k}.png")
        tiles.append(im.crop((150, 380, 790, 1100)).resize((320, 360), Image.LANCZOS))
    s = Image.new("RGB", (320 * 6, 360))
    for i, t in enumerate(tiles):
        s.paste(t, (i * 320, 0))
    s.save(HERE / "rough" / "sheet.jpg", quality=90)


if __name__ == "__main__":
    bp = sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else HERE / "comp" / "D7.png"
    build(bp)
