"""r3/r1reg: register drawings 2..8 and the look drawing on the base by the BICYCLE (the man's region excluded), save
registered RGBA to /tmp/s1lib/s34r3/reg-<n>.png and a sheet of all 8 on magenta."""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, 'prod/lib'); import s1lib as L
R = 'prod/cuts/S1-34/r3/'; T = '/tmp/s1lib/s34r3/'; W, H = 1670, 941
MAN = [560, 0, 930, 941]
def rgba(p):
    a = np.asarray(Image.open(p).convert('RGBA').resize((W, H), Image.LANCZOS), np.float32); return a[..., :3], a[..., 3] / 255
def grey(r, a): return r * a[..., None] + 128 * (1 - a[..., None])
r1, a1 = rgba(R + 'base.png'); B = grey(r1, a1)
def reg(p):
    r, a = rgba(p); _, info = L.register(grey(r, a), B, [MAN], scales=np.arange(0.96, 1.0401, 0.005)); M = info['M']
    r2 = cv2.warpAffine(r, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a2 = np.clip(cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR), 0, 1)
    print('%s scale %.3f shift %.1f,%.1f err %.2f' % (p.split('/')[-1], info['scale'], info['dx'], info['dy'], info['err'])); return r2, np.where(a2 < 0.06, 0, a2)
def mag(r, a): return np.clip(r * a[..., None] + np.array([255, 0, 255.]) * (1 - a[..., None]), 0, 255).astype(np.uint8)
if __name__ == '__main__':
    D = {1: (r1, a1)}
    for n in list(range(2, 9)) + ['look']:
        D[n] = reg(R + 'd%s-raw.png' % n if n != 'look' else R + 'look-raw.png')
        Image.fromarray(np.dstack([np.clip(D[n][0], 0, 255), D[n][1] * 255]).astype(np.uint8), 'RGBA').save(T + 'reg-%s.png' % n)
    S = Image.new('RGB', (5 * 470, 2 * 470))
    for i, n in enumerate(list(range(1, 9)) + ['look']):
        im = Image.fromarray(mag(*D[n])).crop((300, 0, 1150, 941)).resize((425, 470), Image.LANCZOS); ImageDraw.Draw(im).text((6, 4), str(n), fill=(255, 255, 0))
        S.paste(im, ((i % 5) * 470, (i // 5) * 470))
    S.save(T + 'sheet.jpg', quality=90)
