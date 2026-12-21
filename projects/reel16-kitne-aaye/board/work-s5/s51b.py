"""s51b.py: S5-1b layers on ONE master. Girl zone, face features and shoulders are independent, so any girl state goes with any face or shoulder state.
-> layers/s51b-<state>.npz (picture + mask), out/s51b-*.png (stills)"""
import sys, os, numpy as np, cv2; sys.path.insert(0, '../work-s2v5'); import comp as C
b = C.load('s51b-master.png'); W, H = 941, 1672
girl = [(612/W, 560/H, 818/W, 1215/H)]; face = [(208/W, 432/H, 385/W, 590/H)]; torso = [(30/W, 540/H, 628/W, 934/H)]
Z = {'arm': girl, 'turn': girl, 'out': girl, 'empty': girl, 'sink1': torso, 'sink2': torso}; L = {}
EDGE = {'sink1': [(690, 607.5), (802, 607.5), (818, 611.5), (838, 616), (850, 618.7), (858, 620), (866, 619), (875, 613), (881, 608), (960, 608)], 'sink2': [(690, 607.5), (850, 607.5), (862, 609.5), (882, 611.5), (888, 609.5), (893, 607.5), (960, 608)]}
# the bright opening, right of the boy, the chair and the desk: one empty doorway for the whole shot, every girl lies on it
door = np.zeros((H, W), np.float32); cv2.fillPoly(door, [np.int32([(630, 418), (813, 418), (813, 1190), (600, 1190), (560, 1240), (556, 1215), (600, 1120), (614, 1000), (620, 960), (608, 930), (604, 880), (622, 862), (618, 810), (608, 720), (612, 690), (612, 600), (606, 580), (590, 574), (590, 418)])], 1)
E0, _ = C.align(b, C.load('s51b-empty-1.png'), girl); far = cv2.GaussianBlur
def tint(e, ref, ok):                                               # slow colour drift of an edit, taken from the parts nobody stands on
    n = lambda q: far(q*ok[..., None], (0, 0), 30)/(far(ok, (0, 0), 30)[..., None]+1e-4); return e+(n(ref)-n(e))
def lay(e):
    d = np.abs(far(e, (0, 0), .8)-far(E0, (0, 0), .8)).max(2); e = tint(e, E0, ((d < 16)*door+1e-3).astype(np.float32)); d = np.abs(far(e, (0, 0), .8)-far(E0, (0, 0), .8)).max(2)
    m = ((d > 13)*door).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3))), cv2.MORPH_CLOSE, np.ones((11, 11))); n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    m = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 500]).astype(np.uint8); m = far(cv2.dilate(m, np.ones((5, 5))).astype(np.float32), (0, 0), 1.2)*door; return e, m
soft = lambda e: far(e, (0, 0), .9)
for n in ('empty', 'stand', 'arm', 'turn', 'out'):
    if n == 'empty': L[n] = (E0, C.box_mask(b.shape, [(560/W, 412/H, 819/W, 1250/H)], 4)); continue
    e = b if n == 'stand' else C.align(b, C.load(f's51b-{n}-1.png'), girl)[0]; e, m = lay(e); L[n] = (e if n == 'stand' else soft(e), m); print(n, 'px', int(m.sum()))
for n, bx in Z.items():
    f = f's51b-{n}-1.png'
    if n in L or not os.path.exists(f): continue
    e, w = C.align(b, C.load(f), bx); k = C.diff_mask(b, e, bx, thr=20, grow=3, feather=4)
    if n in EDGE:                                                    # right of his outline: plain wall, no trace of her
        ys, xs = np.float32(EDGE[n]).T; r = np.arange(H); lim = np.interp(r, ys, xs); xx = np.arange(W)[None]; wall = np.repeat(cv2.blur(np.median(E0[:, 632:644], 1)[:, None], (1, 9)), W, 1)
        a = np.clip(xx-lim[:, None]-.6, 0, 1)*((r >= ys[0]) & (r <= ys[-1]))[:, None]*(xx < 700); e = e*(1-a[..., None])+wall*a[..., None]; k = np.where((xx > lim[:, None]-4) & (xx < 626) & (r >= 690)[:, None] & (r <= 938)[:, None], 1, k); k = np.where((xx >= 626) | ((xx >= 602) & (r < 690)[:, None]), 0, k).astype(np.float32)
    L[n] = (e, k); print(n, 'shift %.1f %.1f' % (w[0, 2], w[1, 2]), 'px', int(k.sum()))
def mix(*ns):
    r = b
    for n in ns: r = C.paste(r, *L[n])
    return r
if __name__ == '__main__':
    C.save(mix('empty', 'stand'), 'out/s51b-master.png'); C.save(mix('empty'), 'out/s51b-empty.png')
    for n in ('arm', 'turn', 'out'): C.save(mix('empty', n), f'out/s51b-{n}.png')
    for n in ('sink1', 'sink2'): C.save(mix('empty', n), f'out/s51b-{n}.png')
