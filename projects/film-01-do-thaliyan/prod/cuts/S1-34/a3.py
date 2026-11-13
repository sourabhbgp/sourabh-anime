"""a3: register cycle drawings 2..8 and the head drawing on drawing 1 (upper body), paste the legs through ONE fixed
feathered mask, save the 8 cycle drawings (RGBA, D px) to /tmp/s1lib/s34/cyc-N.png, and a legs strip to look at."""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, 'prod/lib'); import s1lib as L
import scipy.ndimage as ndi
C = 'prod/cuts/S1-34/'; T = '/tmp/s1lib/s34/'; W, H = 1670, 941
POLY = [(540, 941), (540, 760), (660, 660), (690, 600), (700, 562), (708, 558), (848, 588), (868, 590), (872, 488), (888, 488),
        (886, 590), (940, 572), (1075, 600), (1075, 941)]
HEAD = [(596, 20), (775, 20), (775, 150), (752, 186), (705, 200), (660, 214), (596, 200)]
SRC = {4: 'd4b-raw.png', 8: 'd8b-raw.png'}   # 4 and 8 from the legs-erased redraw (planted foot nearer its place); 2 and 6 from the first batch
LEGBOX = [520, 470, 1130, 941]; HEADBOX = [580, 0, 800, 240]
def rgba(p):
    a = np.asarray(Image.open(p).convert('RGBA').resize((W, H), Image.LANCZOS), np.float32); return a[..., :3], a[..., 3] / 255
def on_grey(rgb, a): return rgb * a[..., None] + 128 * (1 - a[..., None])
def polymask(poly, feather):
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon(poly, fill=255)
    m = np.asarray(im, np.float32) / 255; m = ndi.binary_erosion(m > .5, iterations=feather).astype(np.float32); return np.clip(ndi.gaussian_filter(m, feather / 2), 0, 1)
r1, a1 = rgba(C + 'd1-raw.png'); a1 = np.where(a1 < 0.06, 0, a1); B = on_grey(r1, a1)
def reg(p, exbox):
    r, a = rgba(p); X, info = L.register(on_grey(r, a), B, [exbox], scales=np.arange(0.94, 1.0601, 0.005))
    M = info['M']; r2 = cv2.warpAffine(r, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a2 = np.clip(cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR), 0, 1)
    print('%s scale %.3f shift %.1f,%.1f err %.2f' % (p.split('/')[-1], info['scale'], info['dx'], info['dy'], info['err'])); return r2, np.where(a2 < 0.06, 0, a2)
def mix(m, r, a): return r1 * (1 - m[..., None]) + r * m[..., None], a1 * (1 - m) + a * m
def save(r, a, p): Image.fromarray(np.dstack([np.clip(r, 0, 255), a * 255]).astype(np.uint8), 'RGBA').save(p)
if __name__ == '__main__':
    LM = polymask(POLY, 4); HM = polymask(HEAD, 4)
    save(r1, a1, T + 'cyc-1.png'); cyc = {1: (r1, a1)}
    for n in range(2, 9):
        r, a = reg(C + SRC.get(n, 'd%d-raw.png' % n), LEGBOX); cyc[n] = mix(LM, r, a); save(*cyc[n], T + 'cyc-%d.png' % n)
    r, a = reg(C + 'head-raw.png', HEADBOX); hr, ha = mix(HM, r, a); save(hr, ha, T + 'head.png')
    np.save(T + 'headmask.npy', HM)
    # legs strip, 4x2, each cell = legs region on magenta with the ideal sole-centre mark and ground track
    A_, B_ = np.array([653., 908.]), np.array([945., 893.]); x0, y0, x1, y1 = 520, 520, 1120, 941; k = 0.66
    S = Image.new('RGB', (4 * int((x1 - x0) * k), 2 * int((y1 - y0) * k)))
    for i, n in enumerate(range(1, 9)):
        r, a = cyc[n]; mg = np.zeros_like(r); mg[..., 0] = 255; mg[..., 2] = 255
        im = Image.fromarray(np.clip(r * a[..., None] + mg * (1 - a[..., None]), 0, 255).astype(np.uint8)).crop((x0, y0, x1, y1)); d = ImageDraw.Draw(im)
        g = A_ + ((n - 1) % 4) * .25 * (B_ - A_); d.line([(540 - x0, 916 - y0), (1075 - x0, 888 - y0)], fill=(255, 255, 0)); d.ellipse([g[0] - x0 - 5, g[1] - y0 - 5, g[0] - x0 + 5, g[1] - y0 + 5], outline=(0, 255, 255), width=2)
        d.text((6, 4), 'D%d' % n, fill=(255, 255, 0)); im = im.resize((int((x1 - x0) * k), int((y1 - y0) * k)), Image.LANCZOS)
        S.paste(im, ((i % 4) * im.width, (i // 4) * im.height))
    S.save(C + 'chk/cycle-legs.jpg', quality=90)
    hs = Image.new('RGB', (2 * 440, 480))
    for i, (r, a) in enumerate(((r1, a1), (hr, ha))):
        mg = np.zeros_like(r); mg[..., 0] = 255; mg[..., 2] = 255
        hs.paste(Image.fromarray(np.clip(r * a[..., None] + mg * (1 - a[..., None]), 0, 255).astype(np.uint8)).crop((580, 20, 800, 260)).resize((440, 480), Image.LANCZOS), (i * 440, 0))
    hs.save(C + 'chk/head-pair.jpg', quality=90)
    # feet with a coordinate grid (D px), to read the planted sole by eye
    for half in (0, 1):
        G = Image.new('RGB', (1080, 4 * 330), 'white')
        for i in range(4):
            n = half * 4 + i + 1; r, a = cyc[n]; mg = np.zeros_like(r); mg[..., 0] = 255; mg[..., 2] = 255
            im = Image.fromarray(np.clip(r * a[..., None] + mg * (1 - a[..., None]), 0, 255).astype(np.uint8)).crop((540, 780, 1080, 941)).resize((1080, 322), Image.LANCZOS); d = ImageDraw.Draw(im)
            for x in range(550, 1080, 25): d.line([((x - 540) * 2, 0), ((x - 540) * 2, 322)], fill=(255, 255, 0) if x % 100 == 0 else (255, 255, 255)); x % 50 == 0 and d.text(((x - 540) * 2 + 2, 2), str(x), fill=(255, 255, 0))
            for y in range(800, 941, 25): d.line([(0, (y - 780) * 2), (1080, (y - 780) * 2)], fill=(255, 255, 0) if y % 100 == 0 else (255, 255, 255)); d.text((2, (y - 780) * 2 + 2), str(y), fill=(255, 255, 0))
            d.text((500, 14), 'D%d' % n, fill=(0, 255, 255)); G.paste(im, (0, i * 330))
        G.save(C + 'chk/feet-grid-%d.jpg' % half, quality=90)
