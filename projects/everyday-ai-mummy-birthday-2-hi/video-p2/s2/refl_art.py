# S2 v8 reflection faces: copies media/art/p2s2-refl-eN-hd.png (full panels: the guilty base with only the face
# changed) to video/assets/img/p2/p2s2-refl-eN.png; a missing one becomes a labelled PLACEHOLDER: the guilty panel with
# a feathered tinted ellipse over the reflected face and the expression's name (so the crossfade timing can be checked).
# Lists placeholders in refl-placeholders.json.
#   .venv-parler/bin/python video-p2/s2/refl_art.py       (from P2)
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE)); import make_s2v8 as V8
ART, OUT = ROOT / "media/art", ROOT / "video/assets/img/p2"
font = ImageFont.truetype(str(ROOT / "video/assets/fonts/montserrat-var.ttf"), 44)
base = Image.open(OUT / f"{V8.M.GUILTY}.png").convert("RGB")
cx, cy, rx, ry = V8.FACE; ph = []
for n, what, *_ in V8.EXPR:
    src = ART / f"p2s2-refl-{n}-hd.png"
    if src.exists():
        Image.open(src).convert("RGB").save(OUT / f"p2s2-refl-{n}.png"); print("art", n); continue
    im = base.copy(); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    hue = (60 + 25 * int(n[1]), 120, 255 - 20 * int(n[1]), 120)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=hue)
    ov = ov.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(ov)
    d.text((cx, cy - 30), n.upper(), font=font, fill=(255, 255, 255, 255), anchor="mm")
    words = what.split(" (")[0]; d.text((cx, cy + 30), words[:26], font=ImageFont.truetype(str(ROOT / "video/assets/fonts/montserrat-var.ttf"), 26), fill=(255, 255, 255, 255), anchor="mm")
    Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB").save(OUT / f"p2s2-refl-{n}.png"); ph.append(n); print("PLACEHOLDER", n)
json.dump(ph, open(HERE / "refl-placeholders.json", "w"))
