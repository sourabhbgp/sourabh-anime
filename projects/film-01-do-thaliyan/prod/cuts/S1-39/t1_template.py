# S1-39: build the cycle-sheet template (key pre-filled in 8 cells) and the picked guide poses (code only, no image).
from PIL import Image
D = 'prod/cuts/S1-39/'
key = Image.open(D + 'key-raw.png').convert('RGBA')
k = key.crop((150, 40, 900, 1510))                     # figure box with margin (750 x 1470)
CW, CH = 384, 512; FH = 470
s = FH / 1470; kk = k.resize((round(750 * s), FH), Image.LANCZOS)
T = Image.new('RGBA', (CW * 4, CH * 2), (200, 200, 200, 255))
for i in range(8):
    cx, cy = (i % 4) * CW, (i // 4) * CH
    T.alpha_composite(kk, (cx + (CW - kk.width) // 2, cy + (CH - FH) // 2))
T.convert('RGB').save(D + 'cycle-template.png')
G = Image.open(D + 'guide-raw.png').convert('RGB'); c = G.width / 4
P = Image.new('RGB', (round(c) * 4, round(c) * 2), (200, 200, 200))
for j, cell in enumerate([0, 2, 4, 6, 8, 10, 12, 14]):
    x, y = (cell % 4) * c, (cell // 4) * c
    P.paste(G.crop((round(x), round(y), round(x + c), round(y + c))), ((j % 4) * round(c), (j // 4) * round(c)))
P.save(D + 'guide-picked.png')
print('template', T.size, 'scale', s, 'figure', kk.size)
