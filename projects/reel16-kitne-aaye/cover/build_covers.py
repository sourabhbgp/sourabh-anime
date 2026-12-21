"""Reel 16 "Kitne aaye?": three cover drafts from approved frames (no new images). Run: python3 build_covers.py
Each is an HTML page (editable) rendered 1080x1920 in headless Chrome. guide-*.png shows the 3:4 grid crop (green)."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw
H = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# scale and x, y (px) place the 1080-wide picture in the frame; band = top and bottom of the darkening behind the words
COVERS = [
    dict(id="A", src="S1-03b", scale=1.0, x=0, y=0, top=985, size=136, band=(900, 1290),
         text='Baaki <b>18</b><br>kahan gaye?'),
    dict(id="B", src="S3-2h", scale=1.3, x=-60, y=0, top=1190, size=138, band=(1080, 1640),
         text='Papa... agar<br><b>nahi hua</b> toh?'),
    dict(id="C", src="S4-3f", scale=1.0, x=0, y=0, top=1130, size=138, band=(1000, 1600),
         text='Mummy, aap<br><b>tension</b> mat lo'),
]
def html(c):
    a, b = c["band"]
    return f"""<!doctype html><meta charset="utf-8"><title>Cover {c['id']}</title><style>
@font-face{{font-family:Baloo2;font-weight:800;src:url(fonts/baloo2-latin-800.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#14141f}}
img{{position:absolute;left:{c['x']}px;top:{c['y']}px;width:{round(1080*c['scale'])}px;height:{round(1920*c['scale'])}px}}
.s{{position:absolute;left:0;right:0;top:{a}px;height:{b-a}px;background:linear-gradient(180deg,rgba(12,12,24,0),rgba(12,12,24,.74) 26%,rgba(12,12,24,.74) 74%,rgba(12,12,24,0))}}
.t{{position:absolute;left:60px;right:60px;top:{c['top']}px;text-align:center;font:800 {c['size']}px/1.0 Baloo2;color:#FFF3DF;
text-shadow:0 5px 0 rgba(10,8,16,.95),0 0 28px rgba(10,8,16,.9)}}b{{color:#FFC531;font-weight:800}}
</style><img src="../board/frames/{c['src']}.png"><div class="s"></div><div class="t">{c['text']}</div>"""
ims = []
for c in COVERS:
    p = H / f"cover-{c['id']}.html"; p.write_text(html(c)); o = H / f"draft-{c['id']}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--allow-file-access-from-files", "--virtual-time-budget=4000",
                    f"--screenshot={o}", p.as_uri()], check=True, capture_output=True)
    im = Image.open(o).convert("RGB"); assert im.size == (1080, 1920); im.save(o); ims.append((c["id"], im))
    g = im.copy(); d = ImageDraw.Draw(g); d.rectangle((2, 240, 1077, 1680), outline="#34d399", width=5)
    d.rectangle((60, 0, 1020, 1919), outline="#facc15", width=2); g.save(H / f"work/guide-{c['id']}.png")
# sheet: full covers, and under them the 3:4 grid crop at phone size
W = 440; S = Image.new("RGB", (1380, 40 + 782 + 40 + 330), "white"); d = ImageDraw.Draw(S)
for i, (k, im) in enumerate(ims):
    x = 15 + i * 455
    d.text((x, 14), f"draft-{k}", fill="black"); S.paste(im.resize((W, 782), Image.LANCZOS), (x, 40))
    S.paste(im.crop((0, 240, 1080, 1680)).resize((225, 300), Image.LANCZOS), (x + 107, 862))
S.save(H / "sheet.jpg", quality=90)
