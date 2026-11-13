"""S1-35 leg-sheet template (2x2 cells 768x512, ground y 490, hips at cell x 384, red tick = heel of the planted foot,
even quarter steps of 95 cell px) and the pose reference strips from S1-34 dz drawings (A step: 8,1,2,3; B: 4,5,6,7)."""
import numpy as np
from PIL import Image, ImageDraw
CW, CH, G, GY, HX = 768, 512, 8, 490, 384
HEEL = [239, 334, 429, 524]
def template(p):
    im = Image.new('RGB', (2 * CW + G, 2 * CH + G), (255, 255, 255)); d = ImageDraw.Draw(im)
    for k in range(4):
        x0, y0 = (k % 2) * (CW + G), (k // 2) * (CH + G)
        d.rectangle([x0, y0, x0 + CW - 1, y0 + CH - 1], outline=(200, 200, 200), width=2)
        d.line([(x0 + 10, y0 + GY), (x0 + CW - 10, y0 + GY)], fill=(185, 185, 185), width=2)
        d.line([(x0 + HX, y0 + 4), (x0 + HX, y0 + 60)], fill=(120, 150, 230), width=3)
        hx = x0 + HEEL[k]; d.polygon([(hx, y0 + GY + 2), (hx - 9, y0 + GY + 18), (hx + 9, y0 + GY + 18)], fill=(230, 40, 40))
    im = im.resize((1536, 1024), Image.LANCZOS); im.save(p)
def strip(ns, p):
    out = Image.new('RGB', (4 * 420, 320), (255, 255, 255))
    for i, n in enumerate(ns):
        a = np.asarray(Image.open('prod/cuts/S1-34/r4/dz-%d.png' % n).convert('RGBA'), np.float32)
        m = np.load('/tmp/s1lib/s35/legm-%d.npy' % n).astype(np.float32)
        rgb = a[..., :3] * m[..., None] + 255 * (1 - m[..., None])
        c = Image.fromarray(rgb.astype(np.uint8)).crop((480, 530, 1100, 941)).resize((420, 278), Image.LANCZOS)
        out.paste(c, (i * 420, 20))
    out.save(p)
template('prod/cuts/S1-35/legs-template.png')
strip([8, 1, 2, 3], 'prod/cuts/S1-35/poseref-A.png'); strip([4, 5, 6, 7], 'prod/cuts/S1-35/poseref-B.png')
