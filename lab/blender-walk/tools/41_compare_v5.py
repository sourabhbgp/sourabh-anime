"""side_v5 compare: top = one full 1920x1080 frame, v4 (left) and v5 (right), same cycle frame (25 = near heel
strike); bottom = the 6-frame leg crop row (cycle frames 0,3,6,9,12,15), v4 above v5 (v5 box scaled with him).
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/41_compare_v5.py  -> render/side_v5_compare.png"""
from PIL import Image, ImageDraw
F0 = 25
W = 2400
full = [Image.open(f"render/{v}/comp/c_{F0:04d}.png").resize((1200, 675), Image.LANCZOS) for v in ("side_v4", "side_v5")]
BOX = {"side_v4": (860 - 210, 950 - 330, 860 + 210, 950 + 90), "side_v5": (860 - 248, 905 - 390, 860 + 248, 905 + 106)}
FR = (1, 4, 7, 10, 13, 16)
S = Image.new("RGB", (W, 40 + 675 + 2 * (400 + 30)), (30, 30, 30))
d = ImageDraw.Draw(S)
for i, (im, v) in enumerate(zip(full, ("side_v4", "side_v5"))):
    S.paste(im, (i * 1200, 40)); d.text((i * 1200 + 10, 12), f"{v} full frame, video frame {F0} (near heel strike)", fill=(255, 255, 255))
y0 = 40 + 675
for r, v in enumerate(("side_v4", "side_v5")):
    for i, f in enumerate(FR):
        im = Image.open(f"render/{v}/comp/c_{f + 24:04d}.png").crop(BOX[v]).resize((400, 400), Image.LANCZOS)
        S.paste(im, (i * 400, y0 + r * 430 + 30))
        d.text((i * 400 + 8, y0 + r * 430 + 8), f"{v}  cycle f{f - 1}", fill=(255, 255, 255))
S.save("render/side_v5_compare.png"); print("render/side_v5_compare.png", S.size)
