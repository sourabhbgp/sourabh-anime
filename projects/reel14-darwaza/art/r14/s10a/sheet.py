import glob
from PIL import Image, ImageDraw, ImageFont
V = 'board/studio/versions/'; O = 'art/r14/s10a/out/'
def old(i):
    vs = sorted(glob.glob(V + i + '/v*.png')); return vs[-2]
try:
    F = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 22); Fs = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 15)
except Exception:
    F = Fs = ImageFont.load_default()
KW, KH = 360, 640; SW, SH = 150, 267
keys = ['S10-04', 'S10-09a', 'S10-11a', 'S10-12a']
rows = [('S10-04', [], ['S10-04', 'S10-04-a', 'S10-04-o']),
        ('S10-09a', ['S10-09i', 'S10-09b'], ['S10-09b', 'S10-09b-a', 'S10-09b-o']),
        ('S10-11a', ['S10-11-a1', 'S10-11-a2', 'S10-11-a3', 'S10-11b', 'S10-11-h1', 'S10-11-h2'], ['S10-11b', 'S10-11b-a', 'S10-11b-o']),
        ('S10-12a', ['S10-12a-f1', 'S10-12a-f2', 'S10-12a-f3', 'S10-12b-n'], ['S10-12a', 'S10-12a-a', 'S10-12a-o', 'S10-12b', 'S10-12b-a', 'S10-12b-o'])]
MB = {'S10-04': (110, 380, 300, 560), 'S10-09b': (300, 640, 560, 840), 'S10-11b': (195, 480, 335, 620), 'S10-12a': (390, 600, 670, 830), 'S10-12b': (390, 600, 670, 830)}
W = 2 * KW + 30 + 6 * (SW + 8) + 20
H = 60 + len(rows) * (KH + 40 + 2 * SH // 2 + 70)
sheet = Image.new('RGB', (W, 60 + len(rows) * (KH + 44)), (245, 243, 240)); d = ImageDraw.Draw(sheet)
d.text((10, 14), 'Reel 14 r14: scene 10 Mummy "lost" redraw, part A (ref S0-mummy68-lost). Per shot: OLD | NEW key, then in-betweens / features, then mouths (closed, aa, oo)', fill=(0, 0, 0), font=F)
y = 60
for key, sub, mouths in rows:
    d.text((10, y), key + '  OLD', fill=(120, 0, 0), font=F); d.text((KW + 20, y), key + '  NEW', fill=(0, 90, 0), font=F)
    sheet.paste(Image.open(old(key)).convert('RGB').resize((KW, KH)), (10, y + 28))
    sheet.paste(Image.open(O + key + '.png').convert('RGB').resize((KW, KH)), (KW + 20, y + 28))
    x0 = 2 * KW + 40; xx = x0
    for s in sub:
        d.text((xx, y), s.replace('S10-', ''), fill=(0, 0, 0), font=Fs)
        sheet.paste(Image.open(O + s + '.png').convert('RGB').resize((SW, SH)), (xx, y + 22)); xx += SW + 8
    xx = x0; yy = y + 22 + SH + 30
    for m in mouths:
        b = MB[m if m in MB else m.rsplit('-', 1)[0]]
        d.text((xx, yy - 22), m.replace('S10-', ''), fill=(0, 0, 0), font=Fs)
        im = Image.open(O + m + '.png').convert('RGB').crop(b); im.thumbnail((SW, SH)); sheet.paste(im, (xx, yy)); xx += SW + 8
    y += KH + 44
sheet.save('board/reviews/r14-s10-lost-A.png'); print(sheet.size)
