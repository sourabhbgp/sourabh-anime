# Joins the shots of sheet.mjs into shots/hand-sheet.png: one row per pose, columns = side x view.
import sys
from PIL import Image, ImageDraw

out = sys.argv[1]
poses, views, sides = [a.split(',') for a in sys.argv[2:5]]
prefix = sys.argv[5] if len(sys.argv) > 5 else 'hand-'
W, H, TOP = 330, 470, 26
cols = [(s, v) for s in sides for v in views]
sheet = Image.new('RGB', (W * len(cols), (H + TOP) * len(poses)), (239, 226, 200))
d = ImageDraw.Draw(sheet)
for r, p in enumerate(poses):
    for c, (s, v) in enumerate(cols):
        im = Image.open(f'{out}/{prefix}{p}-{s}-{v}.png').convert('RGB').crop((40, 340, 1040, 1764)).resize((W, H), Image.LANCZOS)
        sheet.paste(im, (c * W, r * (H + TOP) + TOP))
        d.text((c * W + 6, r * (H + TOP) + 7), f'{p}  {s} hand  {v}', fill=(40, 20, 10))
sheet.save(f'{out}/{prefix}sheet.png')
print('wrote', f'{out}/{prefix}sheet.png', sheet.size)
