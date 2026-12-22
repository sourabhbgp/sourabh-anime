"""Reel 16: four covers around the push, from approved frames only (no new images). Run: python3 build_push_covers.py
Same font, colours and layout rules as build_covers.py. work/push-guide-*.png shows the 3:4 grid crop (green)."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw
H = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
F = "../board/frames/"
# panels: (picture, top, height of the panel, scale, x, y of the 1080-wide picture inside the panel); band = darkening behind the words
COVERS = [
    dict(id="A", panels=[(F+"S0-push-2p.png", 0, 1920, 1.0, 0, 0)], top=1262, size=176, band=(1150, 1720),
         text='Jao<br><b>yahan se!</b>'),
    dict(id="B", panels=[(F+"S0-push-6.png", 0, 1920, 1.0, 0, -190)], top=1385, size=138, band=(1290, 1920), solid=True,
         text='Yeh maine<br><b>kya kiya?</b>'),
    dict(id="C", panels=[(F+"S0-push-5.png", 0, 1920, 1.0, 0, 0)], top=1335, size=150, band=(1235, 1760),
         text='Bhaiya ko<br><b>kya ho gaya?</b>'),
    dict(id="D", panels=[(F+"S0-push-2p.png", 0, 900, 1.0, 0, -130), ("work/push-film-4.0.png", 900, 1020, 1.0, 0, -460)],
         top=808, size=112, band=(740, 1060), seam=900, text='Bas <b>ek over</b><br>maanga tha'),
]
def html(c):
    a, b = c["band"]; end = "rgba(12,12,24,1) 68%" if c.get("solid") else "rgba(12,12,24,.74) 74%,rgba(12,12,24,0)"
    p = "".join(f'<div class="p" style="top:{t}px;height:{h}px"><img src="{s}" style="left:{x}px;top:{y}px;width:{round(1080*k)}px;height:{round(1920*k)}px"></div>'
                for s, t, h, k, x, y in c["panels"])
    seam = f'<div class="m" style="top:{c["seam"]-5}px"></div>' if "seam" in c else ""
    return f"""<!doctype html><meta charset="utf-8"><title>Push cover {c['id']}</title><style>
@font-face{{font-family:Baloo2;font-weight:800;src:url(fonts/baloo2-latin-800.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0c0c18}}
.p{{position:absolute;left:0;width:1080px;overflow:hidden}}img{{position:absolute}}.m{{position:absolute;left:0;right:0;height:10px;background:#FFF3DF}}
.s{{position:absolute;left:0;right:0;top:{a}px;height:{b-a}px;background:linear-gradient(180deg,rgba(12,12,24,0),rgba(12,12,24,.74) 26%,{end})}}
.t{{position:absolute;left:60px;right:60px;top:{c['top']}px;text-align:center;font:800 {c['size']}px/1.0 Baloo2;color:#FFF3DF;
text-shadow:0 5px 0 rgba(10,8,16,.95),0 0 28px rgba(10,8,16,.9)}}b{{color:#FFC531;font-weight:800}}
</style>{p}<div class="s"></div>{seam}<div class="t">{c['text']}</div>"""
def build(covers, sheet):
    ims = []
    for c in covers:
        p = H / f"push-{c['id']}.html"; p.write_text(html(c)); o = H / f"push-{c['id']}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1080,1920", "--allow-file-access-from-files", "--virtual-time-budget=4000",
                        f"--screenshot={o}", p.as_uri()], check=True, capture_output=True)
        im = Image.open(o).convert("RGB"); assert im.size == (1080, 1920); im.save(o); ims.append((c["id"], im))
        g = im.copy(); d = ImageDraw.Draw(g); d.rectangle((2, 240, 1077, 1680), outline="#34d399", width=5)
        d.rectangle((60, 0, 1020, 1919), outline="#facc15", width=2); g.save(H / f"work/push-guide-{c['id']}.png")
    # each cover with its 3:4 grid crop beside it
    n = len(ims); w = 1600 // n; S = Image.new("RGB", (w * n, 480), "white"); d = ImageDraw.Draw(S)
    cw, ch, gw, gh = 236, 420, 144, 192
    for i, (k, im) in enumerate(ims):
        x = i * w + 6; d.text((x, 14), f"push-{k}", fill="black")
        S.paste(im.resize((cw, ch), Image.LANCZOS), (x, 40))
        S.paste(im.crop((0, 240, 1080, 1680)).resize((gw, gh), Image.LANCZOS), (x + cw + 6, 40))
    S.save(sheet, quality=92)
if __name__ == "__main__":
    build(COVERS, H / "push-sheet.jpg")
