"""side_v3 legs compare: comp frames 1,4,7,10,13,16 (cycle frames 0,3,6,9,12,15), tight leg crop, v2 top, v3 bottom.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/24_legs_compare_v3.py  -> render/side_v3_legs_compare.png"""
from PIL import Image, ImageDraw
X_C, Y_F = 860, 950
BOX = (X_C - 210, Y_F - 330, X_C + 210, Y_F + 90)
FR = (1, 4, 7, 10, 13, 16)
w, h = BOX[2] - BOX[0], BOX[3] - BOX[1]
sheet = Image.new("RGB", (w * 6, (h + 30) * 2), (30, 30, 30))
d = ImageDraw.Draw(sheet)
for r, ver in enumerate(("side_v2", "side_v3")):
    for i, f in enumerate(FR):
        sheet.paste(Image.open(f"render/{ver}/comp/c_{f:04d}.png").crop(BOX), (i * w, r * (h + 30) + 30))
        d.text((i * w + 8, r * (h + 30) + 9), f"{ver}  f{f - 1}", fill=(255, 255, 255))
sheet.save("render/side_v3_legs_compare.png")
print("render/side_v3_legs_compare.png", sheet.size)
