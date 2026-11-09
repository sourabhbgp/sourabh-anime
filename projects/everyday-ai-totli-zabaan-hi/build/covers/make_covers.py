#!/usr/bin/env python3
"""Reel eight covers A and B (1080x1920), built from existing drawings only (no new image generation).

House style (reels six and seven covers): Baloo 2 ExtraBold, gold gradient key words, cream text, hard drop
shadow, dark top and bottom shades. Text is set in HTML and rendered with headless Chrome, so it stays editable.

Cover A: her Scene 4 cry close (CRY2-ROLL: eyes open, tear tracks on both cheeks), face big, text at the bottom.
Cover B: then and now. Top: the toddler reaching out (Scene 6 tape, T3-toddler) in black and white.
         Bottom: her alone in bed today (Scene 1, P-empty). One clean divider.

Every important element sits inside the 3:4 profile-grid crop (y 240 to 1680).
Outputs: render/covers/cover-A.png, cover-B.png, cover-*-grid.png (3:4 centre crop, 360 px wide), covers-compare.png.
Run: python3 build/covers/make_covers.py   (from the project folder or anywhere)
"""
import base64, subprocess
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance, ImageOps, ImageDraw

P = Path(__file__).resolve().parents[2]
ROOT = P.parents[1]
BUILD = P / "build/covers"
OUT = P / "render/covers"
OUT.mkdir(parents=True, exist_ok=True)
FONT = ROOT / "projects/everyday-ai-ac-16-hi/video/assets/fonts/baloo2-latin-800.woff2"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1080, 1920
GRID_TOP, GRID_BOT = 240, 1680          # Instagram profile grid shows this 3:4 band of a 9:16 cover

SRC_A = P / "build/s4-light/new/cry2/CRY2-ROLL.png"
SRC_TOP = P / "board/chatgpt/s6-final/T3-toddler.png"
SRC_BOT = P / "board/chatgpt/s1-light/v3/P-empty.png"


def crop_scale(src, box, size):
    """Crop box (x0, y0, x1, y1) from src and resize to size with lanczos; box aspect must match size."""
    im = Image.open(src).convert("RGB").crop(box)
    return im.resize(size, Image.LANCZOS)


def vignette(im, strength=0.45, power=2.2):
    """Darken the edges softly (elliptical)."""
    w, h = im.size
    small = Image.new("L", (w // 8, h // 8))
    px = small.load()
    for y in range(small.height):
        for x in range(small.width):
            dx = (x / (small.width - 1) - 0.5) * 2
            dy = (y / (small.height - 1) - 0.5) * 2
            d = min(1.0, (dx * dx + dy * dy) ** 0.5 / 1.25)
            px[x, y] = int(255 * (1 - strength * d ** power))
    mask = small.resize((w, h), Image.BICUBIC)
    black = Image.new("RGB", (w, h))
    return Image.composite(im, black, mask)


def bg_a():
    # Face ~60% of frame width; room (headboard, lamp, window) still visible around her.
    im = crop_scale(SRC_A, (60, 150, 890, 1625), (W, H))
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    im = ImageEnhance.Contrast(im).enhance(1.06)
    return vignette(im, 0.42)


SRC_A2 = P / "build/s4-light/new/cry2/CRY2-WELL.png"


def mirror_extend(im, ox, oy):
    """Place im at (ox, oy) on a W x H canvas and fill the margins with mirrored copies of its edges."""
    w, h = im.size
    l, r = max(0, ox), max(0, W - ox - w)
    row = Image.new("RGB", (w + l + r, h))
    row.paste(im, (l, 0))
    if l: row.paste(ImageOps.mirror(im.crop((0, 0, l, h))), (0, 0))
    if r: row.paste(ImageOps.mirror(im.crop((w - r, 0, w, h))), (l + w, 0))
    t, b = max(0, oy), max(0, H - oy - h)
    out = Image.new("RGB", (row.width, h + t + b))
    out.paste(row, (0, t))
    if t: out.paste(ImageOps.flip(row.crop((0, 0, row.width, t))), (0, 0))
    if b: out.paste(ImageOps.flip(row.crop((0, h - b, row.width, h))), (0, t + h))
    return out.crop((0, 0, W, H))


def bg_a2():
    """Cover A2 (creator's pick of A, two changes): zoomed out so her face (cheek to cheek, ~480 px in the drawing)
    is ~43% of the frame width, and the welling drawing (wet eyes, small tear on the lower lid, no streaks).
    The whole drawing is only 941 px wide, so it is placed at 0.967x on a blurred, darkened copy of itself
    and feathered in, so the room (pillow, lamp, headboard, shoulders) reads with no hard border."""
    src = Image.open(SRC_A2).convert("RGB")
    s = 0.43 * W / 480
    dw, dh = round(src.width * s), round(src.height * s)
    fg = src.resize((dw, dh), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    fg = ImageEnhance.Contrast(fg).enhance(1.05)
    # place so the face centre (~490, 800 in the drawing) sits at x 540, y 830
    ox, oy = round(540 - 490 * s), round(830 - 800 * s)
    # background: the drawing itself, mirror-extended past its edges, then blurred and a little darker,
    # so the room continues softly instead of ending in a border
    ext = mirror_extend(fg, ox, oy)
    bg = ImageEnhance.Brightness(ext.filter(ImageFilter.GaussianBlur(22))).enhance(0.8)
    mask = Image.new("L", (dw, dh), 0)
    ImageDraw.Draw(mask).rectangle((40, 40, dw - 40, dh - 40), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(30))
    bg.paste(fg, (ox, oy), mask)
    return vignette(bg, 0.45)


def bg_b():
    canvas = Image.new("RGB", (W, H), (10, 9, 14))
    half = H // 2
    # Top: toddler reaching (tape memory), black and white with lifted blacks so it stays soft and readable.
    top = crop_scale(SRC_TOP, (0, 128, 940, 128 + round(940 * half / W)), (W, half))
    g = ImageOps.grayscale(top)
    g = ImageEnhance.Contrast(g).enhance(1.12)
    g = g.point(lambda v: int(22 + v * (236 - 22) / 255))     # lifted blacks, soft whites
    g = g.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
    top = vignette(Image.merge("RGB", (g, g, g)), 0.35)
    canvas.paste(top, (0, 0))
    # Bottom: her in bed today, alone; her face and the hand on the blanket.
    bw = 620
    bot = crop_scale(SRC_BOT, (0, 318, bw, 318 + round(bw * half / W)), (W, half))
    bot = bot.filter(ImageFilter.UnsharpMask(radius=2.2, percent=60, threshold=2))
    bot = vignette(bot, 0.35)
    canvas.paste(bot, (0, half))
    return canvas


def font_face():
    b64 = base64.b64encode(FONT.read_bytes()).decode()
    return ("@font-face{font-family:'Baloo2';font-weight:800;"
            f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}")


BASE_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0a0910}
.bg{position:absolute;inset:0;background-size:1080px 1920px}
.shade{position:absolute;inset:0}
.t{position:absolute;left:56px;right:56px;font-family:'Baloo2',sans-serif;font-weight:800;color:#FFF6E6;
 text-shadow:0 5px 0 rgba(0,0,0,.9),0 0 22px rgba(0,0,0,.85)}
.gold{background:linear-gradient(180deg,#FFF0C0 0%,#FFCB55 55%,#F0A02C 100%);-webkit-background-clip:text;
 background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 5px 0 rgba(0,0,0,.9)) drop-shadow(0 0 18px rgba(255,170,70,.35))}
"""

HTML_A = """<!doctype html><html><head><meta charset="utf-8"><style>{ff}{css}
.shade{{background:linear-gradient(180deg,rgba(8,6,14,.55) 0%,rgba(8,6,14,0) 16%,rgba(8,6,14,0) 62%,rgba(8,6,14,.78) 74%,rgba(8,6,14,.92) 100%)}}
.hook{{top:1352px;text-align:center;font-size:104px;line-height:1.08}}
</style></head><body>
<div class="bg" style="background-image:url('bg-A.png')"></div><div class="shade"></div>
<div class="t hook">Woh bas <span class="gold">ek shabd</span><br>kehna chahti thi...</div>
</body></html>"""

HTML_B = """<!doctype html><html><head><meta charset="utf-8"><style>{ff}{css}
.shade{{background:linear-gradient(180deg,rgba(8,6,14,.82) 0%,rgba(8,6,14,.55) 20%,rgba(8,6,14,0) 31%,rgba(8,6,14,0) 50%,
 rgba(8,6,14,.78) 50.2%,rgba(8,6,14,.35) 56%,rgba(8,6,14,0) 61%,rgba(8,6,14,0) 100%)}}
.div{{position:absolute;left:0;right:0;top:954px;height:12px;background:#FFF3DC;box-shadow:0 0 0 3px rgba(0,0,0,.55),0 0 26px rgba(0,0,0,.7)}}
.l1{{top:262px;text-align:center;font-size:106px;line-height:1.05;color:#F4F4F4}}
.l2{{top:978px;left:60px;text-align:left;font-size:150px;line-height:1}}
</style></head><body>
<div class="bg" style="background-image:url('bg-B.png')"></div><div class="shade"></div><div class="div"></div>
<div class="t l1">Tab Maa ne samjha.</div>
<div class="t l2"><span class="gold">Ab...</span></div>
</body></html>"""


def render(name, html):
    page = BUILD / f"cover-{name}.html"
    page.write_text(html.format(ff=font_face(), css=BASE_CSS))
    out = OUT / f"cover-{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", "--window-size=1080,1920", "--virtual-time-budget=4000",
                    f"--screenshot={out}", page.as_uri()], check=True, capture_output=True)
    im = Image.open(out).convert("RGB")
    assert im.size == (W, H), im.size
    im.save(out)
    grid = im.crop((0, GRID_TOP, W, GRID_BOT)).resize((360, 480), Image.LANCZOS)
    grid.save(OUT / f"cover-{name}-grid.png")
    return im, grid


def compare(items, outname="covers-compare.png"):
    """Full covers (scaled to 540 wide) with the grid view (360 px) under each."""
    pad, cw = 30, 540
    ch = H * cw // W
    sheet = Image.new("RGB", (pad + len(items) * (cw + pad), pad + ch + pad + 480 + pad + 20), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    for i, (name, full, grid) in enumerate(items):
        x = pad + i * (cw + pad)
        sheet.paste(full.resize((cw, ch), Image.LANCZOS), (x, pad))
        y0 = pad + GRID_TOP * cw // W
        d.rectangle((x, y0, x + cw - 1, pad + GRID_BOT * cw // W), outline=(90, 200, 255), width=2)
        sheet.paste(grid, (x + (cw - 360) // 2, pad + ch + pad))
        d.text((x, pad + ch + pad + 480 + 6), f"Cover {name}: full (blue = 3:4 grid crop) and grid size", fill=(220, 220, 220))
    sheet.save(OUT / outname)


if __name__ == "__main__":
    bg_a().save(BUILD / "bg-A.png")
    bg_b().save(BUILD / "bg-B.png")
    a = render("A", HTML_A)
    b = render("B", HTML_B)
    compare([("A", *a), ("B", *b)])
    bg_a2().save(BUILD / "bg-A2.png")
    a2 = render("A2", HTML_A.replace("bg-A.png", "bg-A2.png"))
    compare([("A", *a), ("A2", *a2)], "cover-A-vs-A2.png")
    print("done:", *sorted(p.name for p in OUT.iterdir()))
