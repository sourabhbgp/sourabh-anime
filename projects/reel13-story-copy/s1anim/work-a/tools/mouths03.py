#!/usr/bin/env python3
"""Shot 03 v2 mouth set, painted on the plate's own face at the plate mouth's place and scale (skill hand-action step 5:
inpaint the old mouth with the face's skin, keep the cheek line, paint only the mouth strokes, 1-2 px lines like the
plate). Quiet set: closed, slight, half (the 'aa', about the plate mouth's size, no tongue), o (small round), ee (narrow).
Writes RGBA patches work-a/03/v2/m-<name>.png (full plate size) and a 6x check sheet."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
W = Path(__file__).resolve().parents[1]
V2 = W / "03/v2"
PL = Image.open(W.parents[1] / "board/frames/S1-03a.png").convert("RGB")
EDGE = [(429, 788.5), (433, 790.5), (436, 792.5), (439, 796), (442, 798.5), (445, 801.5), (447, 806), (449, 810.5),
        (454, 813.8), (460, 816.6), (466, 818), (472, 822.6), (478, 827.6), (484, 831.6)]
SS = 8                                   # supersample
BOX = (432, 784, 482, 820)               # patch zone (x0, y0, x1, y1)
SKIN, BG, LINE, INSIDE, LIP = (215, 139, 94), (46, 52, 60), (38, 22, 18), (52, 18, 16), (186, 104, 84)

def P(x, y):
    return ((x - BOX[0]) * SS, (y - BOX[1]) * SS)

def base():
    """the zone without a mouth: skin on the face side of the lip line, background outside, the cheek line drawn"""
    w, h = (BOX[2] - BOX[0]) * SS, (BOX[3] - BOX[1]) * SS
    im = PL.crop(BOX).resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    # face silhouette through the mouth area: upper cheek line ... lips ... chin line
    edge = EDGE
    _ = [(429, 788.5), (433, 790.5), (436, 792.5), (439, 796), (442, 798.5), (445, 801.5), (447, 806), (449, 810.5),
            (454, 813.8), (460, 816.6), (466, 818), (472, 822.6), (478, 827.6), (484, 831.6)]
    face = edge + [(484, 780), (429, 780)]
    d.polygon([P(*p) for p in face], fill=SKIN)
    d.line([P(*p) for p in edge], fill=LINE, width=int(1.7 * SS), joint="curve")
    return im, d

def lens(d, x0, x1, top, bot, ymid_top, ymid_bot, fill=INSIDE, n=24):
    """an opening between an upper and a lower curve from (x0, top0) to (x1, top1)"""
    xs = np.linspace(x0, x1, n)
    u = np.sin(np.linspace(0, np.pi, n))
    upper = [(x, top[0] + (top[1] - top[0]) * i / (n - 1) - ymid_top * u[i]) for i, x in enumerate(xs)]
    lower = [(x, top[0] + (top[1] - top[0]) * i / (n - 1) + ymid_bot * u[i]) for i, x in enumerate(xs)]
    d.polygon([P(*p) for p in upper + lower[::-1]], fill=fill)
    d.line([P(*p) for p in upper], fill=LINE, width=int(1.5 * SS), joint="curve")
    return upper, lower

def shape(name):
    im, d = base()
    if name == "closed":
        pts = [(447.5, 799), (452, 799.8), (457, 800.6), (462, 801.4), (465.5, 802.4)]
        d.line([P(*p) for p in pts], fill=LINE, width=int(1.6 * SS), joint="curve")
    elif name == "slight":
        lens(d, 447.5, 464.5, (799, 801.5), (0, 0), 0.0, 2.6)
    elif name == "half":       # the 'aa': the plate mouth's size, dark inside, a hint of warm lower lip, no tongue
        up, lo = lens(d, 447.5, 466, (798.5, 801), (0, 0), 0.0, 6.0)
        d.line([P(x, y + 0.9) for x, y in lo[4:-4]], fill=LIP, width=int(1.0 * SS))
    elif name == "o":
        cx, cy, rx, ry = 456, 801.8, 4.0, 3.5
        d.ellipse([P(cx - rx, cy - ry), P(cx + rx, cy + ry)], fill=(74, 28, 24), outline=LINE, width=int(1.3 * SS))
    elif name == "ee":
        up, lo = lens(d, 447, 467, (799, 801.5), (0, 0), 0.0, 2.8)
        d.line([P(x, y + 0.9) for x, y in up[3:-3]], fill=(232, 222, 212), width=int(1.2 * SS))
        d.line([P(*p) for p in up], fill=LINE, width=int(1.5 * SS), joint="curve")
    d.line([P(452, 805.2), P(456, 806.0), P(461, 806.0)], fill=(200, 124, 86), width=int(1.6 * SS), joint="curve")
    small = im.resize((BOX[2] - BOX[0], BOX[3] - BOX[1]), Image.LANCZOS)
    full = Image.new("RGBA", PL.size, (0, 0, 0, 0))
    a = Image.new("L", small.size, 0)
    ImageDraw.Draw(a).ellipse((443 - BOX[0], 794 - BOX[1], 476 - BOX[0], 813 - BOX[1]), fill=255)
    fm = Image.new("L", (w8 := small.width * SS, small.height * SS), 0)
    ImageDraw.Draw(fm).polygon([P(*q) for q in EDGE + [(484, 780), (429, 780)]], fill=255)
    ImageDraw.Draw(fm).line([P(*q) for q in EDGE], fill=255, width=int(2.2 * SS))
    fm = fm.resize(small.size, Image.LANCZOS)
    a = Image.fromarray(np.minimum(np.asarray(a), np.asarray(fm)))
    a = a.filter(ImageFilter.GaussianBlur(0.8))
    full.paste(small.convert("RGBA"), BOX[:2]); full.putalpha(Image.new("L", PL.size, 0))
    alpha = Image.new("L", PL.size, 0); alpha.paste(a, BOX[:2]); full.putalpha(alpha)
    full.save(V2 / f"m-{name}.png")
    return full

if __name__ == "__main__":
    names = ["closed", "slight", "half", "o", "ee"]
    crops = [PL.crop((420, 770, 495, 830))]
    for n in names:
        f = PL.copy(); f.paste(shape(n), (0, 0), shape(n)); crops.append(f.crop((420, 770, 495, 830)))
    s = Image.new("RGB", (75 * 6 * 6 + 30, 60 * 6), "red")
    for i, c in enumerate(crops):
        s.paste(c.resize((450, 360), Image.LANCZOS), (i * 455, 0))
    s.save(V2 / "mouths-6x.png")
    t = Image.new("RGB", (75 * 6 + 30, 60), "red")   # phone-ish size row
    for i, c in enumerate(crops):
        t.paste(c, (i * 80, 0))
    t.save(V2 / "mouths-1x.png")
    print("ok")
