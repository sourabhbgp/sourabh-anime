"""put_places.py: passage (light raised outside the door opening) + room view C side by side, written to the S5-places-night slot."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
p = Image.open('place-passage-2.png').convert('RGB'); a = np.array(p).astype(float)
m = Image.new('L', p.size, 255); ImageDraw.Draw(m).polygon([(463, 316), (794, 316), (794, 1176), (463, 1176)], fill=0)
w = np.array(m.filter(ImageFilter.GaussianBlur(1.2))).astype(float)[..., None]/255
L = a.max(2, keepdims=True); g = 1+0.30*np.clip((L-40)/90, 0, 1)            # one gain for all three channels: hue kept, ink lines stay dark
b = np.minimum(a*g, 250)
q = Image.fromarray((a*(1-w)+b*w).clip(0, 255).round().astype('uint8')); q.save('place-passage-2L.png')
o = Image.new('RGB', (941*2+14, 1672), (250, 248, 247)); o.paste(q, (0, 0)); o.paste(Image.open('place-roomC-1.png').convert('RGB'), (955, 0))
o.save('../../frames/.S5-places-night.tmp.png'); os.rename('../../frames/.S5-places-night.tmp.png', '../../frames/S5-places-night.png'); print(o.size)
