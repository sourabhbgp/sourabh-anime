"""fix_stand.py: sis-stand-2 + the two redrawn pockets (pasted with one soft ellipse each) + the blade's wood set to the grip sheet's colour -> sis-stand-3."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
a = Image.open('sis-stand-2.png').convert('RGB')
for n, x, y, e in (('L', 440, 385, (24, 8, 126, 118)), ('R', 1098, 385, (18, 12, 126, 122))):
    p = Image.open(f'pocket-{n}-1.png').convert('RGB').resize((150, 150), 1)
    m = Image.new('L', (150, 150), 0); ImageDraw.Draw(m).ellipse(e, fill=255); a.paste(p, (x, y), m.filter(ImageFilter.GaussianBlur(2)))
v = np.array(a).astype(float); r = v[500:908, 960:1075]
wood = (r[..., 0]-r[..., 2] > 45) & (r.sum(2) > 330)
r[wood] *= np.array([231/246, 194/207, 145/165])
v[500:908, 960:1075] = r; Image.fromarray(v.clip(0, 255).astype('uint8')).save('sis-stand-3.png')
