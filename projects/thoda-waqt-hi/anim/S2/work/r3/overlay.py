import sys, numpy as np
from PIL import Image, ImageDraw
S1 = Image.open(sys.argv[1]).convert('RGB')
P = Image.open('../../../board/frames/S2-10.png').convert('RGB')
pw, ph = P.size; bw = ph * 9 / 16; ox = (pw - bw) / 2
x, y, b = map(float, sys.argv[2:5])
S2 = P.resize((1080, 1920), Image.LANCZOS, box=(ox + bw * x / 100, ph * y / 100, ox + bw * (x + b) / 100, ph * (y + b) / 100))
out = sys.argv[5]
bl = Image.blend(S1, S2, 0.5)
# edge overlay: S1 edges red, S2 edges cyan
from PIL import ImageFilter
e1 = np.asarray(S1.convert('L').filter(ImageFilter.FIND_EDGES), np.float32)
e2 = np.asarray(S2.convert('L').filter(ImageFilter.FIND_EDGES), np.float32)
g1 = np.asarray(S1.convert('L'), np.float32) * 0.35
ed = np.stack([np.clip(g1 + e1 * 3, 0, 255), np.clip(g1 + e2 * 3, 0, 255), np.clip(g1 + e2 * 3, 0, 255)], -1).astype(np.uint8)
d = ImageDraw.Draw(bl)
for k in range(1, 20):
    d.line([(0, 1920 * k / 20), (1080, 1920 * k / 20)], fill=(255, 255, 0), width=1)
    d.line([(1080 * k / 20, 0), (1080 * k / 20, 1920)], fill=(255, 255, 0), width=1)
sheet = Image.new('RGB', (1620, 960))
sheet.paste(S1.resize((540, 960)), (0, 0)); sheet.paste(bl.resize((540, 960)), (540, 0)); sheet.paste(S2.resize((540, 960)), (1080, 0))
sheet.save(out, quality=90)
bl.save(out.replace('.jpg', '-full.png'))
Image.fromarray(ed).save(out.replace('.jpg', '-edges.png'))
