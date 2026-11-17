"""S4 v4 title: font check (ANIM-BRIEF-S4-V4-TITLE-IN.md). The B2 look (size, position, shade, glow) with two other
free OFL Devanagari serifs, shaped in headless Chrome by make_title_v3's code, side by side on the bloom frame:
work/title-v4-font.jpg. Layers land in work/title-v3-<KEY>-l1/-l2/-orn.png (same naming as v3).
Run (.venv-parler): python make_title_v4.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_title_v3 as M  # noqa: E402

B2 = M.D["B2"]
M.D["N4"] = dict(B2, font="NotoSerifDevanagari-wdth-wght.ttf", w1=500, w2=500, track2="0.16em",
                 name="N4  Noto Serif Devanagari Medium, B2 look")
M.D["T4"] = dict(B2, font="TiroDevanagariHindi-Regular.ttf", w1=400, w2=400, stroke=(0.6, 0.3),
                 name="T4  Tiro Devanagari Hindi, B2 look")


def main():
    base = M.bloom_frame(6.0)
    keys = sys.argv[1:] or ["B2", "N4", "T4"]
    outs = []
    for key in keys:
        spec = M.D[key]
        L = M.layers(key, spec)
        im = Image.fromarray(M.look(base, L, spec))
        outs.append((key, im))
        b = spec["boxes"]
        print(key, "s1", spec["s1_used"], "block", b["block"], "l1 w", b["l1"][1] - b["l1"][0],
              "l2 w", b["l2"][1] - b["l2"][0])
    sw, shh = 540, 960
    sheet = Image.new("RGB", (sw * len(outs) + 20 * (len(outs) - 1), shh + 60), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    for i, (key, im) in enumerate(outs):
        sheet.paste(im.resize((sw, shh), Image.LANCZOS), (i * (sw + 20), 0))
        d.text((i * (sw + 20) + 10, shh + 18), M.D[key]["name"], fill=(230, 230, 230))
    sheet.save(M.WK / "title-v4-font.jpg", quality=90)
    # a close crop at full size for judging the letters
    crop = Image.new("RGB", (1080, 330 * len(outs)), (0, 0, 0))
    for i, (key, im) in enumerate(outs):
        crop.paste(im.crop((0, 845, 1080, 1175)), (0, 330 * i))
    crop.save(M.WK / "title-v4-font-crop.jpg", quality=90)


if __name__ == "__main__":
    main()
