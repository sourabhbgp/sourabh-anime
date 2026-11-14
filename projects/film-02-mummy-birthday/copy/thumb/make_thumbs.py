#!/usr/bin/env python3
"""Film 02 YouTube thumbnails: raw pictures (raw/T<n>.png, drawn with codex_image.py, no text) -> T1..T6.png
(1280x720, words composited here) and sizes.png (each at 1280, 320 and 168 px wide).

Run from the repo root:  python3 projects/film-02-mummy-birthday/copy/thumb/make_thumbs.py
Font: Baloo 2 ExtraBold (OFL), the brand cover font, from the macOS font assets.
Rules: words huge (readable at 168 px wide), white with one yellow word, dark stroke and shadow, a soft dark scrim
under the words, bottom-right 20 % kept clear for YouTube's timestamp."""
import glob, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
W, H = 1280, 720
YELLOW, WHITE, INK = (255, 212, 59), (255, 255, 255), (20, 10, 14)


def font(size):
    for p in glob.glob("/System/Library/AssetsV2/com_apple_MobileAsset_Font*/*/AssetData/Baloo-Devanagari.ttc"):
        return ImageFont.truetype(p, size, index=4)  # index 4 = ExtraBold
    raise SystemExit("Baloo 2 not found: install Baloo 2 ExtraBold (Google Fonts, OFL)")


def cover(im, w, h, cx=0.5, cy=0.5):
    """Scale and crop to fill w x h; cx, cy pick which part survives the crop."""
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((im.width - w) * cx); y = round((im.height - h) * cy)
    return im.crop((x, y, x + w, y + h))


def scrim(im, box, strength=0.62, blur=110):
    """Darken a soft area under the words so they read on any picture."""
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rectangle(box, fill=int(255 * strength))
    m = m.filter(ImageFilter.GaussianBlur(blur))
    return Image.composite(Image.new("RGB", im.size, (8, 5, 12)), im, m)


def words(im, lines, x, y, width, align="left", gap=0.16, max_size=230, stroke=0.085):
    """lines = [(text, colour, relative size)]. Every line is fitted to `width`, capped at max_size * relative size.
    Lines are stacked by their inked height (x-height to baseline) with `gap` x size between them, so nothing overlaps."""
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    cy = y
    for text, col, rel in lines:
        s = int(max_size * rel)
        while font(s).getlength(text) > width and s > 30: s -= 2
        f = font(s); tw = f.getlength(text)
        top = f.getbbox("Hk")[1]; base = f.getbbox("Hk")[3]            # cap top and baseline of this size
        tx = x if align == "left" else (x + width - tw if align == "right" else x + (width - tw) / 2)
        ty = cy - top
        sw = max(6, int(s * stroke))
        sd.text((tx + s * 0.03, ty + s * 0.06), text, font=f, fill=(0, 0, 0, 200), stroke_width=sw, stroke_fill=(0, 0, 0, 200))
        ld.text((tx, ty), text, font=f, fill=col + (255,), stroke_width=sw, stroke_fill=INK + (255,))
        ld.text((tx, ty), text, font=f, fill=col + (255,), stroke_width=1, stroke_fill=col + (255,))  # a touch fatter
        cy += (base - top) + int(s * gap) + sw
    out = im.convert("RGBA")
    out.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(9)))
    out.alpha_composite(layer)
    return out.convert("RGB")


def raw(name):
    return Image.open(os.path.join(HERE, "raw", name)).convert("RGB")


def t1():  # kitchen, her hurt face right; his shout lands on the left
    im = scrim(cover(raw("T1.png"), W, H), (0, 0, 640, 720), 0.55)
    return words(im, [("Kya hai", WHITE, 0.78), ("yaar,", WHITE, 0.78), ("Mummy!", YELLOW, 1.0)], 40, 70, 610, max_size=205)


def t2():  # morning, dressed up, face left; words upper right on the wall
    im = scrim(cover(raw("T2.png"), W, H), (600, 0, 1280, 470), 0.60, 90)
    return words(im, [("Beta,", YELLOW, 1.0), ("dekho", WHITE, 0.86), ("na...", WHITE, 0.86)], 640, 30, 606, align="right", max_size=178, gap=0.13)


def t3():  # night, phone glow, face right; words in the dark left
    im = scrim(cover(raw("T3.png"), W, H), (0, 0, 560, 600), 0.45)
    return words(im, [("Bas ek", WHITE, 0.72), ("wish...", YELLOW, 1.0)], 36, 60, 540, max_size=250)


def t4():  # the son's regret, face right, kheer lower left; words upper left
    im = scrim(cover(raw("T4.png"), W, H), (0, 0, 600, 470), 0.55)
    return words(im, [("Maine", WHITE, 0.74), ("kya kar", WHITE, 0.74), ("diya?", YELLOW, 1.0)], 40, 40, 500, max_size=200, gap=0.14)


def t5():  # split: childhood card (warm, approved film frame) | today (cold)
    left = Image.open(os.path.join(ROOT, "projects/film-02-mummy-birthday/copy/new/w/s6-photo.png")).convert("RGB")
    left = cover(left.crop((0, int(left.height * 0.085), left.width, int(left.height * 0.72))), 640, H, 0.5, 0.0)
    right = cover(raw("T5.png"), 640, H, 0.42, 0.62)
    im = Image.new("RGB", (W, H)); im.paste(left, (0, 0)); im.paste(right, (640, 0))
    ImageDraw.Draw(im).rectangle((634, 0, 645, H), fill=WHITE)
    im = scrim(scrim(im, (0, 0, 640, 150), 0.38, 60), (646, 0, 1280, 150), 0.30, 60)
    im = words(im, [("Bachpan", YELLOW, 1.0)], 30, 30, 574, align="center", max_size=132)
    return words(im, [("Aaj", WHITE, 1.0)], 676, 30, 574, align="center", max_size=132)


def t6():  # she sets the plate down, he is the dark shape in front; words top left
    im = scrim(cover(raw("T6.png"), W, H), (0, 0, 780, 330), 0.62, 80)
    return words(im, [("Khaana rakh", WHITE, 1.0), ("diya, beta", YELLOW, 1.0)], 34, 44, 720, max_size=150)


MAKERS = {"T1": t1, "T2": t2, "T3": t3, "T4": t4, "T5": t5, "T6": t6}


def stamp(im):
    """Draw a stand-in for YouTube's duration badge so the bottom-right corner is checked honestly."""
    w, h = im.size; bw, bh = max(30, int(w * 0.125)), max(14, int(w * 0.062)); m = max(3, int(w * 0.025))
    d = ImageDraw.Draw(im); d.rounded_rectangle((w - m - bw, h - m - bh, w - m, h - m), 3, fill=(0, 0, 0))
    f = font(int(bh * 0.85)); d.text((w - m - bw / 2, h - m - bh / 2), "2:20", font=f, fill=WHITE, anchor="mm")
    return im


def sizes_sheet(ims, fname="sizes.png"):
    """Each thumbnail at 1280, 320 and 168 px wide (the 1280 shown at half size so the sheet stays viewable)."""
    pad, lab = 24, 30
    rowh = 360 + pad
    sh = Image.new("RGB", (640 + 320 + 168 + pad * 4, lab + rowh * len(ims)), (24, 24, 28))
    d = ImageDraw.Draw(sh); f = font(22)
    for k, t in enumerate(("1280 px (shown at half)", "320 px", "168 px")):
        d.text(((pad, 640 + pad * 2, 640 + 320 + pad * 3)[k], 2), t, font=f, fill=(200, 200, 200))
    for i, (name, im) in enumerate(ims.items()):
        y = lab + i * rowh
        sh.paste(im.resize((640, 360), Image.LANCZOS), (pad, y))
        sh.paste(stamp(im.resize((320, 180), Image.LANCZOS)), (640 + pad * 2, y))
        sh.paste(stamp(im.resize((168, 94), Image.LANCZOS)), (640 + 320 + pad * 3, y))
        d.text((640 + pad * 2, y + 190), name, font=f, fill=(255, 255, 255))
    sh.save(os.path.join(HERE, fname))


if __name__ == "__main__":
    ims = {}
    for name, fn in MAKERS.items():
        ims[name] = fn(); ims[name].save(os.path.join(HERE, name + ".png"))
    sizes_sheet(ims)
    print("wrote", ", ".join(ims), "and sizes.png")
