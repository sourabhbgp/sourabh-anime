"""r3/t1: templates for round 3 (A). guide-template.png = 4x4 of the base on flat grey; ext-template.png = right half of
the ARRIVE master at the left of a 16:9 canvas, right half blank (to paint the lane on to the right)."""
from PIL import Image, ImageDraw
R = 'prod/cuts/S1-34/r3/'
base = Image.open(R + 'base.png').convert('RGBA')
cell = base.crop((250, 0, 1190, 941)); bg = Image.new('RGBA', cell.size, (205, 200, 196, 255))
ImageDraw.Draw(bg).line([(0, 918), (cell.width, 918)], fill=(120, 110, 100, 255), width=4); bg.alpha_composite(cell)
c = 306; g = (1254 - 4 * c) // 5; T = Image.new('RGB', (1254, 1254), 'white'); sm = bg.convert('RGB').resize((c, c), Image.LANCZOS)
for i in range(16): T.paste(sm, (g + (i % 4) * (c + g), g + (i // 4) * (c + g)))
T.save(R + 'guide-template.png'); bg.convert('RGB').save(R + 'guide-key.png')
M = Image.open('prod/masters/ARRIVE.png').convert('RGB'); E = Image.new('RGB', (1672, 941), (255, 255, 255)); E.paste(M.crop((836, 0, 1672, 941)), (0, 0)); E.save(R + 'ext-template.png')
print('ok', g)
