"""side_v7 compare: near sleeve crops at 2x, cycle frames 0,3,6,9,12,15 (video 25..), v6 row above v7 row.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/57_compare_v7.py  -> render/side_v7_compare.png"""
from PIL import Image, ImageDraw
X_C = 860
BOX = (X_C - 60, 395, X_C + 100, 575)
FR = (1, 4, 7, 10, 13, 16)
w, h = (BOX[2] - BOX[0]) * 2, (BOX[3] - BOX[1]) * 2
S = Image.new("RGB", (w * 6, (h + 30) * 2), (30, 30, 30)); d = ImageDraw.Draw(S)
for r, v in enumerate(("side_v6", "side_v7")):
    for i, f in enumerate(FR):
        im = Image.open(f"render/{v}/comp/c_{f + 24:04d}.png").crop(BOX).resize((w, h), Image.LANCZOS)
        S.paste(im, (i * w, r * (h + 30) + 30)); d.text((i * w + 8, r * (h + 30) + 9), f"{v} near sleeve 2x  cycle f{f - 1}", fill=(255, 255, 255))
S.save("render/side_v7_compare.png"); print("render/side_v7_compare.png", S.size)
