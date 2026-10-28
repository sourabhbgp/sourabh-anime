"""side_v2 compare sheet: the same 6 frames of side_v1 (top) and side_v2 (bottom), hero renders at 1:1 source px,
cropped shoulders to knees (sleeves, shirt hem, shorts tubes, thighs) on a flat grey.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/21_compare_v2.py  -> render/side_v2_compare.png"""
from PIL import Image, ImageDraw
FR = (1, 4, 7, 10, 13, 16)
BOX = (500, 470, 1060, 1320)  # window px (camera on the hip): shoulders to below the knees
w, h = BOX[2] - BOX[0], BOX[3] - BOX[1]
sheet = Image.new("RGB", (w * len(FR), (h + 40) * 2), (40, 40, 40))
d = ImageDraw.Draw(sheet)
for r, ver in enumerate(("side_v1", "side_v2")):
    for i, f in enumerate(FR):
        tile = Image.new("RGBA", (w, h), (226, 226, 226, 255))
        tile.alpha_composite(Image.open(f"render/{ver}/hero/h_{f:04d}.png").crop(BOX))
        sheet.paste(tile.convert("RGB"), (i * w, r * (h + 40) + 40))
        d.text((i * w + 10, r * (h + 40) + 12), f"{ver}  f{f}", fill=(255, 255, 255))
sheet = sheet.resize((sheet.width // 2, sheet.height // 2), Image.LANCZOS)
sheet.save("render/side_v2_compare.png")
print("render/side_v2_compare.png", sheet.size)
