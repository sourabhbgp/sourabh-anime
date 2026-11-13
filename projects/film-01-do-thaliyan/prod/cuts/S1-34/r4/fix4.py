"""r4/fix4 (round 4, A fixes): the drawings for build4, saved to r4/dr-<n>.png (1670x941 RGBA, registered on the base).
- 3, 4, 8: their raw drawings have NO far arm; Codex in-place edits (r4/arm<n>-raw.png) add it. The edit is registered
  on the drawing (bicycle and body, the arm zone excluded) and only the ARM polygon is pasted back, feathered.
- 2, 5, 6, 7: unchanged copies of round 3 registered drawings (their own far arm is whole; build4 widens the mask to it).
- look: the head scaled to the walking head's size about the chin (HEAD_K), pasted inside the head polygon only.
Use: prod/lib/py prod/cuts/S1-34/r4/fix4.py"""
import sys, shutil, numpy as np, cv2
from PIL import Image, ImageDraw
import scipy.ndimage as ndi
sys.path.insert(0, 'prod/lib'); import s1lib as L
R4 = 'prod/cuts/S1-34/r4/'; T = '/tmp/s1lib/s34r3/'; W, H = 1670, 941
ARM = [(455, 352), (458, 455), (590, 458), (650, 410), (745, 380), (722, 300), (718, 200), (676, 196), (630, 250), (590, 320), (520, 345)]
HEAD = [(585, 0), (800, 0), (800, 170), (745, 168), (720, 205), (690, 222), (640, 222), (600, 200), (585, 120)]
HEAD_K, HEAD_ANCHOR = 0.90, (672.0, 208.0)

def rgba(p):
    a = np.asarray(Image.open(p).convert('RGBA').resize((W, H), Image.LANCZOS), np.float32); return a[..., :3], a[..., 3] / 255
def grey(r, a): return r * a[..., None] + 128 * (1 - a[..., None])
def poly(pts, s=3.0):
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon(pts, fill=255)
    return np.clip(ndi.gaussian_filter(np.asarray(im, np.float32) / 255, s), 0, 1)
def save(r, a, p): Image.fromarray(np.dstack([np.clip(r, 0, 255), np.clip(a, 0, 1) * 255]).astype(np.uint8), 'RGBA').save(p)

if __name__ == '__main__':
    for n in (2, 5, 6, 7):
        shutil.copyfile(T + 'reg-%d.png' % n, R4 + 'dr-%d.png' % n)
    Ma = poly(ARM)
    for n in (3, 4, 8):
        r0, a0 = rgba(R4 + 'reg-%d.png' % n); re, ae = rgba(R4 + 'arm%d-raw.png' % n)
        _, info = L.register(grey(re, ae), grey(r0, a0), [[440, 250, 760, 470]], scales=np.arange(0.985, 1.0151, 0.0025)); M = info['M']
        print('arm%d scale %.4f dx %.1f dy %.1f err %.2f' % (n, info['scale'], info['dx'], info['dy'], info['err']))
        re = cv2.warpAffine(re, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); ae = np.clip(cv2.warpAffine(ae, M, (W, H)), 0, 1)
        save(r0 * (1 - Ma[..., None]) + re * Ma[..., None], np.where((a0 * (1 - Ma) + ae * Ma) < 0.05, 0, a0 * (1 - Ma) + ae * Ma), R4 + 'dr-%d.png' % n)
    # look: head scaled about the chin
    r, a = rgba(T + 'reg-look.png'); k = HEAD_K; ax, ay = HEAD_ANCHOR
    Mk = np.float32([[k, 0, (1 - k) * ax], [0, k, (1 - k) * ay]])
    rs = cv2.warpAffine(r, Mk, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); as_ = np.clip(cv2.warpAffine(a, Mk, (W, H)), 0, 1)
    Mh = poly(HEAD, 2.5)
    save(r * (1 - Mh[..., None]) + rs * Mh[..., None], a * (1 - Mh) + as_ * Mh, R4 + 'dr-look.png')
    shutil.copyfile(T + 'reg-look.png', R4 + 'reg-look.png')
    print('done')
