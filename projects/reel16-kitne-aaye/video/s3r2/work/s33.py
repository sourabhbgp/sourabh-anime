"""S3-3 at 2x, in code only: (1) the ragged orange patch on the desk's front edge gone, (2) half and shut lids for one slow blink. Writes src2x/3*.png."""
import cv2, numpy as np
from scipy.interpolate import PchipInterpolator as P
F = 'board/frames/S3-'; O = 'video/s3r2/work/src2x/'; X0, Y0, K = 700, 960, 2.4        # points below are read off a 2.4x view of (700, 960)
def desk(im):
    o = im.astype(np.float32); y0, y1, x1 = 2002, 2066, 134
    prof = o[y0:y1, 140:200].mean(1); tone = np.stack([cv2.GaussianBlur(o[y, :x1][None], (0, 0), 9)[0] for y in (y0 - 3, y1 + 1)]); ref = np.stack([o[y, 140:200].mean(0) for y in (y0 - 3, y1 + 1)])
    d = tone - ref[:, None]; t = np.linspace(0, 1, y1 - y0)[:, None, None]; new = prof[:, None] + d[0][None] * (1 - t) + d[1][None] * t
    new += np.random.default_rng(2).normal(0, .5, new.shape[:2])[..., None]; a = np.clip((x1 - np.arange(x1)) / 10, 0, 1)[None, :, None]
    o[y0:y1, :x1] = o[y0:y1, :x1] * (1 - a) + new * a; return np.clip(o, 0, 255).round().astype(np.uint8)
EYES = [dict(U=[(168, 500), (235, 440), (300, 393), (390, 346), (470, 322), (560, 313), (640, 320), (680, 345), (702, 402)],                       # top of the upper lash
             L=[(168, 504), (245, 532), (305, 566), (380, 596), (430, 600), (500, 591), (600, 562), (672, 526), (702, 490)], th=[(168, 3), (240, 22), (330, 21), (520, 19), (640, 12), (702, 4)],
             keep=[[(330, 150), (440, 150), (398, 330), (387, 376), (376, 345)], [(700, 250), (760, 250), (740, 480), (716, 494), (703, 410)]]),
        dict(U=[(1088, 372), (1104, 292), (1150, 252), (1200, 229), (1280, 214), (1350, 216), (1420, 234), (1494, 276)],
             L=[(1088, 384), (1115, 428), (1150, 458), (1200, 466), (1290, 466), (1370, 450), (1432, 410), (1494, 345)], th=[(1088, 4), (1140, 12), (1260, 19), (1400, 21), (1460, 14), (1494, 2)], keep=[[(1470, 200), (1530, 200), (1530, 420), (1504, 420), (1496, 300)]])]
def lids(im, t):
    Z = 4; x0, y0, x1, y1 = 740, 1020, 1345, 1230; c = im[y0:y1, x0:x1].astype(np.float32); h, w = c.shape[:2]
    pt = lambda A: np.int32([((x / K + X0 - x0) * Z, (y / K + Y0 - y0) * Z) for x, y in A]); skin = np.median(im[1080:1130, 1050:1085].reshape(-1, 3), 0).astype(np.float32)
    dn = lambda m: cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    for e in EYES:
        U, L, T = (P(*zip(*e[k])) for k in ('U', 'L', 'th')); xs = np.linspace(e['U'][0][0], e['U'][-1][0], 160); u, l = U(xs), L(xs); q = u + t * (l - u)
        lid = np.zeros((h * Z, w * Z), np.uint8); lash = lid.copy(); keep = lid.copy(); low = (np.minimum(l + 7, l + 7) if t > .9 else q + 4)
        cv2.fillPoly(lid, [pt(list(zip(xs, u - 5)) + list(zip(xs[::-1], low[::-1])))], 255); cv2.fillPoly(lash, [pt(list(zip(xs, q - T(xs) * (.55 + .15 * t))) + list(zip(xs[::-1], (q + T(xs) * .45)[::-1])))], 255)
        if t < .9:                                                      # the outer corner's own lash goes on below the lid
            pass
        for k in e['keep']: cv2.fillPoly(keep, [pt(k)], 255)
        v = 1 - dn(keep); a = dn(lid) * v; b = dn(lash) * v; f = np.clip((np.mgrid[0:h, 0:w][0][..., None] - (U(xs).min() / K + Y0 - y0)) / 60, 0, 1); s = skin * (.975 + .025 * f)
        c = c * (1 - a) + s * a; c = c * (1 - b) + np.float32([14, 8, 8]) * b
    o = im.copy(); o[y0:y1, x0:x1] = np.clip(c, 0, 255).round().astype(np.uint8); return o
if __name__ == '__main__':
    I = {k: desk(cv2.imread(f'{F}3{k}.png')) for k in 'abcd'}
    for k, v in I.items(): cv2.imwrite(f'{O}3{k}.png', v)
    H, C = lids(I['b'], .52), lids(I['b'], .97); cv2.imwrite(O + '3b-half.png', H); cv2.imwrite(O + '3b-shut.png', C)
    S = '/private/tmp/claude-501/s/516095292937/scratchpad/'; z = lambda i: cv2.resize(i[940:1420, 700:1400], None, fx=1.4, fy=1.4, interpolation=3)
    cv2.imwrite(S + 'e2.png', np.hstack([z(I['b']), z(H), z(C)])); cv2.imwrite(S + 'd2.png', cv2.resize(I['b'][1750:2200, 0:900], None, fx=1.5, fy=1.5, interpolation=3))
