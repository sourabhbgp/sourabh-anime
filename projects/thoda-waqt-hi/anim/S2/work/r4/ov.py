import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
S1 = Image.open('r4/s1_832.png').convert('RGB')
P = Image.open('../../S1/zoom8/x2_in_S2-10.png').convert('RGB')
pw, ph = P.size; bw = ph * 9 / 16; ox = (pw - bw) / 2
x, y, b = map(float, sys.argv[1:4]); out = sys.argv[4]
S2 = P.resize((1080, 1920), Image.LANCZOS, box=(ox + bw * x / 100, ph * y / 100, ox + bw * (x + b) / 100, ph * (y + b) / 100))
e1 = np.asarray(S1.convert('L').filter(ImageFilter.FIND_EDGES), np.float32)
e2 = np.asarray(S2.convert('L').filter(ImageFilter.FIND_EDGES), np.float32)
g = np.asarray(S1.convert('L'), np.float32) * 0.3
ed = Image.fromarray(np.stack([np.clip(g + e1 * 3, 0, 255), np.clip(g + e2 * 3, 0, 255), np.clip(g + e2 * 3, 0, 255)], -1).astype(np.uint8))
d = ImageDraw.Draw(ed)
for k in range(1, 20):
    d.line([(0, 96 * k), (1080, 96 * k)], fill=(90, 90, 0)); d.line([(54 * k, 0), (54 * k, 1920)], fill=(90, 90, 0))
s = Image.new('RGB', (1620, 960)); s.paste(S1.resize((540, 960)), (0, 0)); s.paste(ed.resize((540, 960)), (540, 0)); s.paste(S2.resize((540, 960)), (1080, 0))
s.save(out, quality=90)
Image.blend(S1, S2, 0.5).save(out.replace('.jpg', '-blend.png'))
