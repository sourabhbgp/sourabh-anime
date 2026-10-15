# S1 v13 title card: three typography OPTIONS as stills on the real freeze frame (the composition itself, rendered by
# hyperframes snapshot, so the browser does the kerning). The video is NOT changed: each option is a copy of the render
# host with the title CSS overridden. Fonts: OFL files in video/assets/fonts/ (licences in video/assets/fonts/licenses/).
#   python3 video-p2/s1v13/title_options.py      (from P2) -> video-p2/s1v13/snap/title-{A,B,C}.png + title-options.jpg
import re, shutil, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
SRC = HERE / "render"; WORK = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/s1v13-title")
AT = 12.80                                   # title, rule, subtitle and "Ek ghanta pehle" all fully in
FACES = '''@font-face { font-family: "Bebas Neue"; font-weight: 400; src: url("assets/fonts/bebasneue-400.ttf") format("truetype"); }
@font-face { font-family: "Cinzel"; font-weight: 400 900; src: url("assets/fonts/cinzel-var.ttf") format("truetype"); }
@font-face { font-family: "Cormorant Garamond"; font-weight: 300 700; src: url("assets/fonts/cormorantgaramond-var.ttf") format("truetype"); }
@font-face { font-family: "Montserrat"; font-weight: 100 900; src: url("assets/fonts/montserrat-var.ttf") format("truetype"); }
'''
# Each: (label, spread px per glyph gap at the end of the slow open, CSS overrides). Block stays centred, inside x 60..1020
# and above y 1500 (bottom bar from 1709).
OPT = {
"A": ("A  Bebas Neue + Montserrat", 2.5, '''
.ttl2 { top: 1010px; }
.ttl2 .t1 { font-family: "Bebas Neue", sans-serif; font-weight: 400; font-size: 250px; line-height: .9; letter-spacing: 6px; color: #FBF3E8;
  text-shadow: 0 2px 2px rgba(0,0,0,.35), 0 10px 36px rgba(0,0,0,.55); font-kerning: normal; }
.ttl2 .rule { height: 2px !important; max-width: 200px; margin: 26px auto 0; border-radius: 1px; background: linear-gradient(90deg, rgba(232,190,120,0), #E8BE78 20%, #E8BE78 80%, rgba(232,190,120,0)); }
.ttl2 .t2 { font-family: "Montserrat", sans-serif; font-weight: 600; font-size: 38px; line-height: 48px; margin-top: 24px; letter-spacing: 9px; text-transform: uppercase; color: rgba(251,243,232,.9); text-shadow: 0 2px 12px rgba(0,0,0,.6); padding-left: 9px; }
.ekg { top: 1372px; font-family: "Montserrat", sans-serif; font-weight: 500; font-size: 44px; line-height: 48px; letter-spacing: 2px; color: #E8BE78; text-shadow: 0 2px 14px rgba(0,0,0,.6); }
'''),
"B": ("B  Cinzel + Cormorant", 1.5, '''
.ttl2 { top: 1040px; }
.ttl2 .t1 { font-family: "Cinzel", serif; font-weight: 700; font-size: 150px; line-height: 1; letter-spacing: 14px; color: #F7EBD8; padding-left: 14px;
  text-shadow: 0 0 28px rgba(255,214,160,.30), 0 0 2px rgba(255,236,210,.5), 0 8px 30px rgba(0,0,0,.6); }
.ttl2 .rule { height: 1px !important; max-width: 300px; margin: 30px auto 0; background: linear-gradient(90deg, rgba(226,186,120,0), #E2BA78 25%, #E2BA78 75%, rgba(226,186,120,0)); position: relative; overflow: visible; }
.ttl2 .rule::after { content: ""; position: absolute; left: 50%; top: -5px; width: 9px; height: 9px; margin-left: -5px; transform: rotate(45deg); background: #E2BA78; }
.ttl2 .t2 { font-family: "Cormorant Garamond", serif; font-weight: 600; font-size: 62px; line-height: 70px; margin-top: 22px; letter-spacing: 1.5px; color: rgba(247,235,216,.95); text-shadow: 0 2px 14px rgba(0,0,0,.65); }
.ekg { top: 1352px; font-family: "Cinzel", serif; font-weight: 600; font-size: 38px; line-height: 46px; letter-spacing: 9px; padding-left: 9px; text-transform: uppercase; color: #E2BA78; text-shadow: 0 2px 14px rgba(0,0,0,.6); }
'''),
"C": ("C  Baloo 2, tuned", 1.0, '''
.ttl2 { top: 1030px; }
.ttl2 .t1 { font-family: "Baloo 2", sans-serif; font-weight: 800; font-size: 176px; line-height: .95; letter-spacing: 3px; color: #FFF4E6;
  text-shadow: 0 2px 2px rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.55); }
.ttl2 .rule { height: 5px !important; max-width: 150px; margin: 18px auto 0; border-radius: 3px; background: #FFC46B; }
.ttl2 .t2 { font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 56px; line-height: 64px; margin-top: 14px; letter-spacing: .5px; color: #FFF4E6; text-shadow: 0 2px 12px rgba(0,0,0,.6); }
.ekg { top: 1350px; font-family: "Baloo 2", sans-serif; font-weight: 600; font-size: 50px; line-height: 58px; letter-spacing: 1px; color: #FFC46B; text-shadow: 0 2px 14px rgba(0,0,0,.6); }
'''),
}

def build(key):
    label, spread, css = OPT[key]; d = WORK / key
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    for n in ("index.html", "hyperframes.json"): shutil.copy(SRC / n, d / n)
    (d / "compositions").mkdir(); (d / "assets").mkdir()
    for n in ("img", "audio"): (d / "assets" / n).symlink_to((SRC / "assets" / n).resolve())
    shutil.copytree(ROOT / "video/assets/fonts", d / "assets/fonts")
    h = (SRC / "compositions/s1v13.html").read_text()
    h = h.replace("</style>", FACES + css + "\n</style>", 1)
    h, n = re.subn(r"x: \(k - 2\.5\) \* 12", f"x: (k - 2.5) * {spread}", h); assert n == 1
    (d / "compositions/s1v13.html").write_text(h)
    subprocess.run(["npx", "--yes", "hyperframes@0.8.78", "snapshot", str(d), "-o", str(d / "snap"), "--at", f"{AT}", "--no-end", "--describe", "false"],
                   check=True, capture_output=True)
    png = sorted((d / "snap").glob("*.png"))[0]
    out = HERE / f"snap/title-{key}.png"; shutil.copy(png, out); print(key, label, "->", out.relative_to(ROOT))
    return out, label

if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    res = [build(k) for k in OPT]
    W, H = 540, 960; sheet = Image.new("RGB", (W * 3 + 40, H + 70), (18, 18, 22)); dr = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(str(ROOT / "video/assets/fonts/montserrat-var.ttf"), 26)
    for i, (p, label) in enumerate(res):
        im = Image.open(p).convert("RGB").resize((W, H)); x = 10 + i * (W + 10); sheet.paste(im, (x, 60))
        dr.text((x + 4, 18), label, font=f, fill=(235, 225, 210))
    sheet.save(HERE / "snap/title-options.jpg", quality=90); print("sheet: video-p2/s1v13/snap/title-options.jpg")
