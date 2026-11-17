"""Before/after images for anim/S5/eyes.html (QA B8). Out: S5/eyes/*.png. Run: .venv-parler/bin/python faces3/sheets.py"""
import json
from pathlib import Path
from PIL import Image, ImageDraw
S5 = Path(__file__).resolve().parents[1]
F2, F3, OUT = S5 / "faces2", S5 / "faces3", S5 / "eyes"
BOX = json.loads((F2 / "boxes.json").read_text())
PLATE = Image.open(S5.parents[1] / "board/frames/S5-04.png").convert("RGBA")
BEFORE = {"him04": ["wide", "half", "smile"], "a04": ["wide", "half", "smile"],
          "b04": ["wide", "half", "smile", "wide-sq", "half-sq"]}
AFTER = {"him04": ["wide", "half", "smile"], "a04": ["wide", "half", "smile"], "b04": ["wide", "half", "smile"]}


def state(face, st, after):
    if not after:
        return None if st == "wide" else F2 / "states" / f"{face}-{st}.png"   # the plate shows "wide" itself
    return F3 / "states" / f"{face}-{st}.png"


def frame(sts, after):
    im = PLATE.copy()
    for face, st in sts.items():
        p = state(face, st, after)
        if p:
            _, x, y, _ = BOX[face]
            im.alpha_composite(Image.open(p), (x, y))
    return im.convert("RGB")


def face_img(face, st, after):
    _, x, y, s = BOX[face]
    return frame({face: st}, after).crop((x, y, x + s, y + s))


for tag, after in (("before", False), ("after", True)):
    for combo in ("wide", "smile"):
        fr = frame({f: combo for f in BOX if f in BEFORE}, after)
        fr.save(OUT / f"frame-{combo}-{tag}.png")
        fr.resize((360, 640), Image.LANCZOS).save(OUT / f"phone-{combo}-{tag}.png")
        fr.resize((118, 209), Image.LANCZOS).save(OUT / f"eighth-{combo}-{tag}.png")
    for face, sts in (AFTER if after else BEFORE).items():
        tiles = [face_img(face, st, after) for st in sts]
        s = tiles[0].width
        sheet = Image.new("RGB", (len(tiles) * (s * 2 + 8), s * 2 + 22), "#111")
        d = ImageDraw.Draw(sheet)
        for i, t in enumerate(tiles):
            sheet.paste(t.resize((s * 2, s * 2), Image.LANCZOS), (i * (s * 2 + 8), 22))
            d.text((i * (s * 2 + 8) + 4, 4), sts[i], fill="#ddd")
        sheet.save(OUT / f"{face}-{tag}.png")
        # phone-size face row: each state at the size it has in a 360 px wide phone frame
        k = 360 / 941
        ph = Image.new("RGB", (len(tiles) * (round(s * k) + 6), round(s * k)), "#111")
        for i, t in enumerate(tiles):
            ph.paste(t.resize((round(s * k), round(s * k)), Image.LANCZOS), (i * (round(s * k) + 6), 0))
        ph.save(OUT / f"{face}-{tag}-phone.png")
print("ok", sorted(p.name for p in OUT.glob("*.png")))
