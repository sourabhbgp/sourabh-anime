"""Reel 14 "Darwaza": build the four cover options (1080x1920) and their crop previews.

Backgrounds are r14n frames (bg-X.png, pulled with ffmpeg at the times in COVERS). Each cover is an
editable HTML file rendered with headless Chrome, then cropped to the 3:4 profile grid (y 240-1680),
the 4:5 feed (y 285-1635) and the old 1:1 grid (y 420-1500).
Cover A (picked 2026-12-09) builds from a ready plate instead: outpaint/composite-A.png is the r14n frame at 92.4 s
moved down 300 px, its top 300 px (more ceiling, door, curtain rod) outpainted by Codex (outpaint/job.json,
out-A-1.png) and blended in by make_plate_A.py; every pixel below the band is the original frame. Output is
cover-A-final.png and its crops.
Run from this folder:  python3 build_covers.py [A B C D]   (no ids = all four)
"""
import sys
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
VIDEO = HERE.parent / "video/r14n/darwaza-r14n.mp4"

# id, frame time in r14n (s), push down (px, the top refilled from a blurred mirror), scale, offsets,
# text, text top, font size, scrim side
COVERS = [
    dict(id="A", t=92.4, plate="outpaint/composite-A.png", out="A-final", scale=1.0, dx=0, dy=0,
         text="Beta aa gaya kya?", top=1240, size=108, scrim="bottom",
         why="Old Mummy lifting out of her chair at the long ring, all hope: a mother at home, a face and a question in one look."),
    dict(id="B", t=91.3, down=0, scale=1.0, dx=0, dy=0,
         text="Saalon baad,<br>wahi ghanti", top=1200, size=114, scrim="bottom",
         why="The grown son at her door, trolley bag, finger on the old switch: the son far away, and what happens next is the question."),
    dict(id="C", t=14.0, down=0, scale=1.0, dx=0, dy=0,
         text="Chhote joote,<br>lamba intezaar", top=452, size=112, scrim="top",
         why="The tiny school shoes kicked off by the door, the reel's own object: the wait in two words, no face."),
    dict(id="D", t=7.5, down=0, scale=1.0, dx=0, dy=0,
         text="Har ghanti pe<br>Maa daudi", top=1252, size=112, scrim="bottom",
         why="Young Mummy opening to the grinning boy still pressing the bell: the bond and the long ring, bright and warm."),
]

CSS = """
@font-face{font-family:'Baloo2';font-weight:800;src:url(fonts/baloo2-latin-800.woff2) format('woff2')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#140f0b}
.bg{position:absolute;left:0;top:0;width:1080px;height:1920px;background-repeat:no-repeat}
.scrim{position:absolute;inset:0}
.scrim.top{background:linear-gradient(180deg,rgba(16,10,6,.25) 0%,rgba(16,10,6,.70) 18%,rgba(16,10,6,.60) 36%,rgba(16,10,6,0) 50%)}
.scrim.bottom{background:linear-gradient(180deg,rgba(16,10,6,0) 0%,rgba(16,10,6,0) 56%,rgba(16,10,6,.62) 65%,rgba(16,10,6,.80) 79%,rgba(16,10,6,.55) 100%)}
.line{position:absolute;left:60px;right:60px;text-align:center;font-family:'Baloo2',sans-serif;font-weight:800;
 color:#FFF1DC;line-height:1.04;letter-spacing:.2px;
 text-shadow:0 4px 0 rgba(10,6,3,.95),0 0 26px rgba(10,6,3,.85)}
/* the brass bell switch by her door, as the cover's one mark */
.bell{display:block;margin:24px auto 0;width:58px;height:58px;border-radius:9px;
 background:linear-gradient(145deg,#E7BE62,#B98A2C 60%,#8E6620);
 box-shadow:0 3px 0 rgba(10,6,3,.9),0 0 18px rgba(10,6,3,.6);position:relative}
.bell::after{content:"";position:absolute;left:15px;top:15px;width:28px;height:28px;border-radius:50%;
 background:radial-gradient(circle at 38% 34%,#FBE6A6,#D2A443 55%,#9C7224);box-shadow:inset 0 -2px 3px rgba(60,40,10,.6)}
"""

CROPS = {"grid-3x4": (240, 1680), "feed-4x5": (285, 1635), "grid-1x1": (420, 1500)}


def make_bg(c):
    """Pull the frame from r14n; push it down and refill the top from a blurred mirror if asked.
    A cover with a ready plate (an outpainted frame) uses that plate as is."""
    if c.get("plate"):
        Image.open(HERE / c["plate"]).convert("RGB").save(HERE / f"bg-{c['id']}.png")
        return
    src = HERE / f"frame-{c['id']}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(c["t"]), "-i", str(VIDEO),
                    "-frames:v", "1", str(src)], check=True)
    im = Image.open(src).convert("RGB")
    d = c.get("down", 0)
    if d:
        out = Image.new("RGB", im.size)
        out.paste(im, (0, d))
        band = im.crop((0, 0, 1080, d)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(18))
        band = Image.blend(band, Image.new("RGB", band.size, (20, 15, 11)), 0.65)
        out.paste(band, (0, 0))
        # soften the seam
        seam = out.crop((0, d - 40, 1080, d + 40)).filter(ImageFilter.GaussianBlur(10))
        out.paste(seam, (0, d - 40))
        im = out
    im.save(HERE / f"bg-{c['id']}.png")


def html_for(c):
    w = round(1080 * c["scale"])
    h = round(1920 * c["scale"])
    x = round((1080 - w) / 2 + c["dx"])
    y = round((1920 - h) / 2 + c["dy"])
    body = f'<div class="line" style="top:{c["top"]}px;font-size:{c["size"]}px">{c["text"]}<i class="bell"></i></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Cover {c['id']}</title><style>{CSS}</style></head><body>
<div class="bg" style="background-image:url('bg-{c['id']}.png');background-size:{w}px {h}px;background-position:{x}px {y}px"></div>
<div class="scrim {c['scrim']}"></div>
{body}
</body></html>
"""


def render(c):
    make_bg(c)
    html = HERE / f"cover-{c['id']}.html"
    html.write_text(html_for(c))
    name = c.get("out", c["id"])
    png = HERE / f"cover-{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1080,1920",
                    "--virtual-time-budget=3000", f"--screenshot={png}", html.as_uri()],
                   check=True, capture_output=True)
    im = Image.open(png).convert("RGB")
    assert im.size == (1080, 1920), im.size
    im.save(png)
    for name, (y0, y1) in CROPS.items():
        im.crop((0, y0, 1080, y1)).save(HERE / f"cover-{c.get('out', c['id'])}-{name}.png")
    g = im.copy()
    d = ImageDraw.Draw(g)
    for (name, (y0, y1)), col in zip(CROPS.items(), ["#34d399", "#60a5fa", "#f87171"]):
        d.rectangle((2, y0, 1077, y1), outline=col, width=5)
        d.text((14, y0 + 8), name, fill=col)
    d.rectangle((60, 0, 1020, 1919), outline="#facc15", width=2)
    g.save(HERE / f"guide-{c.get('out', c['id'])}.png")


if __name__ == "__main__":
    ids = sys.argv[1:]
    for c in COVERS:
        if ids and c["id"] not in ids:
            continue
        render(c)
        print("built", c["id"])
