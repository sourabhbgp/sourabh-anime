"""Reel 13 "Poora": build the four cover options (1080x1920) and their crop previews.

Each cover is an HTML file (editable) rendered with headless Chrome, then cropped to the
3:4 profile grid (y 240-1680), the 4:5 feed (y 285-1635) and the old 1:1 grid (y 420-1500).
Run from the worktree root:  python3 projects/reel13-story-copy/cover/build_covers.py
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# id, background, bg scale and offset (px on the 1080x1920 canvas), text, text box top,
# font size, scrim (where the dark gradient sits: 'top' or 'bottom')
COVERS = [
    dict(id="A", bg="bg-A.png", scale=1.0, dx=0, dy=0,
         text="Roz tiffin jal kyun<br>jaata hai?", top=448, size=112, scrim="top",
         why="The tiffin is the story's main character: the half-burnt lid lift, a question only the ending answers."),
    dict(id="B", bg="bg-B.png", scale=1.05, dx=0, dy=44,
         text="Sab hanse,<br>par woh khata raha", top=436, size=98, scrim="top",
         why="The public shaming: the pointing finger, the boy seen from behind, his loyalty in the line."),
    dict(id="C", bg="bg-C.png", scale=1.12, dx=10, dy=-105,
         text="Maa se kya<br>chhupa raha hai?", top=1262, size=108, scrim="bottom",
         why="His wet eyes and forced smile: a face, a feeling and a secret, without saying hers."),
    dict(id="D", bg="bg-D.png", scale=1.16, dx=30, dy=-150,
         text="Jala tha,<br>par Maa ka tha", top=1262, size=108, scrim="bottom",
         why="Maa from behind handing him the tiffin: the bond, her eyes never shown."),
]

CSS = """
@font-face{font-family:'Baloo2';font-weight:800;src:url(fonts/baloo2-latin-800.woff2) format('woff2')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#120d0a}
.bg{position:absolute;left:0;top:0;width:1080px;height:1920px;background-repeat:no-repeat}
.scrim{position:absolute;inset:0}
.scrim.top{background:linear-gradient(180deg,rgba(14,9,6,.30) 0%,rgba(14,9,6,.72) 20%,rgba(14,9,6,.62) 37%,rgba(14,9,6,0) 50%)}
.scrim.bottom{background:linear-gradient(180deg,rgba(14,9,6,0) 0%,rgba(14,9,6,0) 56%,rgba(14,9,6,.62) 66%,rgba(14,9,6,.80) 80%,rgba(14,9,6,.55) 100%)}
.line{position:absolute;left:60px;right:60px;text-align:center;font-family:'Baloo2',sans-serif;font-weight:800;
 color:#FFF3DF;line-height:1.04;letter-spacing:.2px;
 text-shadow:0 4px 0 rgba(8,5,3,.95),0 0 26px rgba(8,5,3,.85)}
/* the red check of the tiffin cloth, as the cover's one mark */
.cloth{display:block;margin:26px auto 0;width:236px;height:30px;border-radius:3px;
 background:
  linear-gradient(90deg,rgba(176,42,38,.88) 50%,transparent 50%) 0 0/30px 30px,
  linear-gradient(0deg,rgba(176,42,38,.55) 50%,transparent 50%) 0 0/30px 30px,
  #F1E4CC;
 box-shadow:0 3px 0 rgba(8,5,3,.9),0 0 18px rgba(8,5,3,.6)}
"""


def html_for(c):
    w = round(1080 * c["scale"])
    h = round(1920 * c["scale"])
    x = round((1080 - w) / 2 + c["dx"])
    y = round((1920 - h) / 2 + c["dy"])
    body = f'<div class="line" style="top:{c["top"]}px;font-size:{c["size"]}px">{c["text"]}<i class="cloth"></i></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Cover {c['id']}</title><style>{CSS}</style></head><body>
<div class="bg" style="background-image:url('{c['bg']}');background-size:{w}px {h}px;background-position:{x}px {y}px"></div>
<div class="scrim {c['scrim']}"></div>
{body}
</body></html>
"""


CROPS = {"grid-3x4": (240, 1680), "feed-4x5": (285, 1635), "grid-1x1": (420, 1500)}


def render(c):
    html = HERE / f"cover-{c['id']}.html"
    html.write_text(html_for(c))
    png = HERE / f"cover-{c['id']}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1080,1920",
                    "--virtual-time-budget=3000", f"--screenshot={png}", html.as_uri()],
                   check=True, capture_output=True)
    im = Image.open(png).convert("RGB")
    assert im.size == (1080, 1920), im.size
    im.save(png)
    for name, (y0, y1) in CROPS.items():
        im.crop((0, y0, 1080, y1)).save(HERE / f"cover-{c['id']}-{name}.png")
    # guide sheet: full cover with the three crop boxes drawn
    g = im.copy()
    d = ImageDraw.Draw(g)
    for (name, (y0, y1)), col in zip(CROPS.items(), ["#34d399", "#60a5fa", "#f87171"]):
        d.rectangle((2, y0, 1077, y1), outline=col, width=5)
        d.text((14, y0 + 8), name, fill=col)
    d.rectangle((60, 0, 1020, 1919), outline="#facc15", width=2)
    g.save(HERE / f"guide-{c['id']}.png")


if __name__ == "__main__":
    for c in COVERS:
        render(c)
        print("built", c["id"])
