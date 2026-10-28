"""side_v2 review sheets: full cycle (24 frames) and close crops, from render/<ver>/comp.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/19_sheets_v2.py side_v2 [first_frame]"""
import sys
from PIL import Image, ImageDraw
VER = sys.argv[1] if len(sys.argv) > 1 else "side_v2"
F0 = int(sys.argv[2]) if len(sys.argv) > 2 else 1
X_C, Y_F = 860, 950
cw, ch = 330, 600
sheet = Image.new("RGB", (cw * 8, ch * 3), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for i in range(24):
    f = F0 + i
    im = Image.open(f"render/{VER}/comp/c_{f:04d}.png").crop((X_C - 170, Y_F - ch + 25, X_C + 160, Y_F + 25))
    sheet.paste(im, ((i % 8) * cw, (i // 8) * ch))
    d.text(((i % 8) * cw + 6, (i // 8) * ch + 6), f"f{f}", fill=(255, 0, 0))
sheet.save(f"check/v2/{VER}_cycle.png")
print("check/v2/%s_cycle.png" % VER)
