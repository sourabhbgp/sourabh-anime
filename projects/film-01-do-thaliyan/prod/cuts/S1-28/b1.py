"""S1-28: the empty set without the painted handle (from the DOWN edit's background, where its handle is gone), then
the two figure states (handle UP = key, DOWN = the in-place edit) on it. Crop space = master (970,300)-(1630,740) at 1536x1024."""
import sys, numpy as np, cv2; sys.path.insert(0, 'prod/lib'); import s1lib as L
from scipy import ndimage as ndi
D = 'prod/cuts/S1-28/'; A = D + 'assets/'; W = '/tmp/s1lib/b3/'
CR = [970, 300, 1630, 740]; P = L.load(A + 'plate.png')
K = L.load(D + 'woman-key-raw.png'); Dn = L.load(D + 'down-edit-raw.png')
Dr, r = L.register(Dn, K, [[400, 60, 1100, 960]]); print('down on key', r['scale'], r['dx'], r['dy'])
# handle-up band (crop px): a thick line from just past the tip to the pivot bracket
Hm = np.zeros(K.shape[:2], np.uint8); cv2.line(Hm, (772, 128), (985, 330), 1, 64)
Hm[300:, 975:] = 0; Hm = ndi.gaussian_filter(Hm.astype(np.float32), 5)
# to plate px: the crop window
x0, y0, x1, y1 = [v * 2 for v in CR]; sz = (x1 - x0, y1 - y0)
Dp = cv2.resize(Dr, sz, interpolation=cv2.INTER_AREA); Hp = cv2.resize(Hm, sz, interpolation=cv2.INTER_LINEAR)
Pw = P[y0:y1, x0:x1]; ex = [[0, 0, 900, 760]]          # tone the down picture to the plate outside the woman+handle area
Dt = L.tone(Dp, Pw, [[200, 0, 1000, 880]])
ring = ndi.binary_dilation(Hp > 0.02, iterations=70) & ~ndi.binary_dilation(Hp > 0.02, iterations=6); ring[:, :640] = False   # sky around the band, not the woman
wr = ring.astype(np.float32); diff = (Pw - Dt) * wr[..., None]
corr = L.blur(diff, 30) / (L.blur(wr, 30)[..., None] + 1e-4); Dt = Dt + corr              # local low-frequency tone of the plate in the band
E = P.copy(); E[y0:y1, x0:x1] = Pw * (1 - Hp[..., None]) + Dt * Hp[..., None]
L.save(E, A + 'plate-nohandle.png')
def clean(m, keep_near=None):
    lab, n = ndi.label(m > 0.3); sizes = ndi.sum(np.ones_like(m), lab, range(1, n + 1)); big = np.argmax(sizes) + 1
    keep = lab == big
    if keep_near is not None: keep |= (lab > 0) & keep_near
    return m * ndi.binary_dilation(keep, iterations=4)
INB = [2240, 640, 2900, 1430]
for name, src in (('up', D + 'woman-key-raw.png'), ('down', D + 'down-edit-raw.png')):
    full, m, info = L.pose(src, base=E, plate=E, exclude=[[2300, 640, 2900, 1420]], inbox=INB, crop=CR)
    water = np.zeros(m.shape, bool); water[1080:1430, 2620:2800] = True      # the stream and splash at the bucket
    ok = np.zeros(m.shape, np.uint8)
    ok[600:1150, 2240:2625] = 1; ok[1150:1350, 2240:2592] = 1; ok[1350:1398, 2240:2562] = 1     # the woman (feet to head); the bucket side and the pad below the soles stay plate
    cv2.fillPoly(ok, [np.int32([[2560, 640], [2660, 640], [2805, 860], [2805, 935], [2400, 1120], [2400, 1000]])], 1)   # handle sweep, up to the bracket
    if name == 'down':                                          # the stream: its own layer (not figure), from the same registered picture
        wm = np.zeros(m.shape, np.float32); wm[1100:1232, 2648:2732] = 1; wm = ndi.gaussian_filter(wm, 2) * np.clip(m / 0.5, 0, 1)
        Wf = info['fg']; np.save(W + '28-water-m.npy', wm); L.save(Wf, W + '28-water-fg.png')
    ok = ndi.gaussian_filter(ok.astype(np.float32), 2.5)
    m = m * ok
    m = clean(m * ok); np.save(W + '28-%s-m.npy' % name, m); L.save(info['fg'], W + '28-%s-fg.png' % name)
    rep = L.matte_report(m, INB); ys, xs = np.where(m > 0.5)
    print(name, 'matte', 'ok' if rep['ok'] else 'FAIL', {k: rep[k] for k in ('area', 'holes', 'straight', 'clipped')}, 'master px x %d-%d y %d-%d' % (xs.min() / 2, xs.max() / 2, ys.min() / 2, ys.max() / 2))
