"""sheet.py: ../preview/s5-sheet.png, all stills in film order with time, name and one plain line."""
from PIL import Image, ImageDraw, ImageFont; from film import STILLS; import textwrap, os
F = lambda s: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', s); w, h, g, t = 270, 480, 14, 92; rows = []
for c in ('S5-1a', 'S5-1b', 'S5-2', 'S5-3'):
    s = [x for x in STILLS if x[0].rsplit('-', 1)[0] == c]; k = 9 if len(s) <= 9 else -(-len(s)//2); rows += [s[i:i+k] for i in range(0, len(s), k)]
o = Image.new('RGB', (9*(w+g)+g, 64+len(rows)*(h+t+g)), (24, 24, 28)); d = ImageDraw.Draw(o); d.text((g, 16), 'Reel 16, scene 5, round 4: 16.9 s, four pictures (S5-1a, S5-1b, S5-2, S5-3). Seconds of the scene; sound locked: s5-r3.wav', font=F(26), fill='white')
for r, s in enumerate(rows):
    for i, (n, a, name, line) in enumerate(s):
        x, y = g+i*(w+g), 64+r*(h+t+g); p = f'film/{n}.png'
        if os.path.exists(p): o.paste(Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
        d.text((x, y+h+4), f'{a:.2f}  {name}', font=F(15), fill=(255, 214, 120)); [d.text((x, y+h+24+17*k), l, font=F(13), fill=(215, 215, 220)) for k, l in enumerate(textwrap.wrap(line, 40)[:3])]; d.text((x, y+h+76), n, font=F(11), fill=(130, 130, 140))
o.save('../preview/s5-sheet.png'); print(o.size)
