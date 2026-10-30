import sys
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
b = Image.open(src).convert('RGB').resize((2560, 1440), Image.LANCZOS)
b.save(out.replace('.png', '-2560.png'))
f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 34); fb = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 44)
views = [('TV (whole image)', (0, 0, 2560, 1440)), ('Computer', (0, 508, 2560, 931)),
         ('Tablet', (352, 508, 2208, 931)), ('Phone', (507, 508, 2053, 931))]
W = 1800; sheet = Image.new('RGB', (W, 2300), '#f2f2f2'); d = ImageDraw.Draw(sheet); y = 30
for name, box in views:
    c = b.crop(box); wv = {'TV (whole image)': 1100, 'Computer': 1700, 'Tablet': 1232, 'Phone': 1027}[name]
    c = c.resize((wv, int(c.height * wv / c.width)), Image.LANCZOS)
    d.text((50, y), name, fill='black', font=fb); y += 60
    d.rectangle((40, y - 10, 50 + wv + 10, y + c.height + 10), fill='#111')
    sheet.paste(c, (50, y)); y += c.height + 60
sheet = sheet.crop((0, 0, W, y)); sheet.save(out)
