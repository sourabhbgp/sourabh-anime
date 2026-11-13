# S1-39: template for the right-leg sheet (cell-3 figure in 4 cells) + mirrored LEGS-only guide of cells 1,4,5,6 (code only).
from PIL import Image, ImageOps
D = 'prod/cuts/S1-39/'
C = Image.open(D + 'cycle-raw.png').convert('RGBA')
def cell(i): x, y = (i % 4) * 384, (i // 4) * 512; return C.crop((x, y, x + 384, y + 512))
T = Image.new('RGBA', (1536, 1024), (200, 200, 200, 255))
c3 = cell(2)
for j in range(4):
    T.alpha_composite(c3, ((j % 2) * 768 + 192, (j // 2) * 512))
T.convert('RGB').save(D + 'right-template.png')
# legs crop: body column only (x 80..200 of the cell), from the kurta hem down
G = Image.new('RGB', (1536, 1024), (200, 200, 200))
for j, i in enumerate([0, 3, 4, 5]):
    leg = cell(i).crop((80, 300, 205, 500))
    bg = Image.new('RGBA', leg.size, (200, 200, 200, 255)); bg.alpha_composite(leg)
    m = ImageOps.mirror(bg.convert('RGB')).resize((250, 400), Image.LANCZOS)
    G.paste(m, ((j % 2) * 768 + 260, (j // 2) * 512 + 60))
G.save(D + 'right-guide.png')
