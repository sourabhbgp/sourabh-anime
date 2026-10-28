"""side_v6 compare: one full frame v5 (left) vs v6 (right) at the same video frame, then for cycle frames
0,3,6,9,12,15: body crops hip to knee with hands (v5 row, v6 row) and arm crops shoulder to hand (v5 row, v6 row).
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/49_compare_v6.py  -> render/side_v6_compare.png"""
from PIL import Image, ImageDraw
F0, X_C = 25, 860
FR = (1, 4, 7, 10, 13, 16)
BODY = (X_C - 200, 540, X_C + 200, 800)
ARM = (X_C - 200, 400, X_C + 200, 700)
cw = 400
rows = [("side_v5", BODY, "hip to knee"), ("side_v6", BODY, "hip to knee"), ("side_v5", ARM, "shoulder to hand"), ("side_v6", ARM, "shoulder to hand")]
H = 40 + 675 + sum(b[3] - b[1] + 30 for _, b, _ in rows)
S = Image.new("RGB", (2400, H), (30, 30, 30)); d = ImageDraw.Draw(S)
for i, v in enumerate(("side_v5", "side_v6")):
    S.paste(Image.open(f"render/{v}/comp/c_{F0:04d}.png").resize((1200, 675), Image.LANCZOS), (i * 1200, 40))
    d.text((i * 1200 + 10, 12), f"{v} full frame, video frame {F0}", fill=(255, 255, 255))
y = 40 + 675
for v, box, lab in rows:
    for i, f in enumerate(FR):
        S.paste(Image.open(f"render/{v}/comp/c_{f + 24:04d}.png").crop(box), (i * cw, y + 30))
        d.text((i * cw + 8, y + 8), f"{v} {lab}  cycle f{f - 1}", fill=(255, 255, 255))
    y += box[3] - box[1] + 30
S.save("render/side_v6_compare.png"); print("render/side_v6_compare.png", S.size)
