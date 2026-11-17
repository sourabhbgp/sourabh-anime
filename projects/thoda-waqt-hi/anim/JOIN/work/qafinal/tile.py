import sys, glob
from PIL import Image, ImageDraw
fs = sorted(glob.glob('f2/*.jpg')); cols, rows = 8, 2
per = cols*rows
for s in range(0, len(fs), per):
    chunk = fs[s:s+per]; w, h = Image.open(chunk[0]).size
    sheet = Image.new('RGB', (cols*w, rows*h))
    for i, f in enumerate(chunk):
        im = Image.open(f); d = ImageDraw.Draw(im)
        t = (int(f[3:7]) - 1) / 2  # fps filter centres
        d.rectangle([0,0,90,20], fill='black'); d.text((3,3), f"{int(t//60)}:{t%60:05.2f}", fill='yellow')
        sheet.paste(im, ((i%cols)*w, (i//cols)*h))
    sheet.save(f'sheets/s{s//per:02d}.jpg', quality=85)
