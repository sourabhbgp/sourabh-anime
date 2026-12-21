import numpy as np
from PIL import Image, ImageDraw, ImageFilter
b = Image.open('desk-rest.png').convert('RGB'); s = Image.open('lead-snap-2.png').convert('RGB').resize((836, 941), 1)
A = np.array(b.convert('L')).astype(float); B = np.array(s.convert('L')).astype(float); y, x = slice(180, 500), slice(220, 680)
r = min(((np.abs(np.roll(B, (dy, dx), (0, 1))[y, x]-A[y, x]).mean(), dy, dx) for dy in range(-8, 9) for dx in range(-8, 9))); print('best shift', r)
s = Image.fromarray(np.roll(np.array(s), r[1:], (0, 1)))
m = Image.new('L', b.size, 0); ImageDraw.Draw(m).polygon([(330, 318), (332, 288), (372, 284), (418, 284), (505, 288), (514, 312), (512, 350), (508, 390), (450, 440), (425, 452), (398, 440), (372, 405), (350, 368)], fill=255)
b.paste(s, (0, 0), m.filter(ImageFilter.GaussianBlur(2.5))); b.save('snap-fit.png'); b.crop((290, 250, 570, 490)).resize((1120, 960), 3).save('/private/tmp/claude-501/s/148420935558/scratchpad/sf.png')
