"""D2 local plate fixes, all into build/n45-fix/ (copies: build/up and Scene 1 and 2 files are not touched). make_hf_n45.py reads n45-fix/<name>.png first.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/make_n45_fix.py [heads] [glass] [door] [n508] [n501] (no args: all).
heads: the C frames share their outline but the faces inside were drawn a little apart, so crossfades showed two bindis and two earrings. Each plate gets one static smooth
warp (bindi, nose, earring, ear onto C-E-dry; the head outline pinned) and a small colour match. Baked in the plate; nothing animates. Mouth sets get the same warp in n45-fix/mouths/."""
import json, os, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE); UP = os.path.join(HERE, 'up'); FIX = os.path.join(HERE, 'n45-fix'); LIP = os.path.join(PRJ, 'video-lip', 'mouths')
os.makedirs(FIX, exist_ok=True)
rd = lambda n: cv2.imread(os.path.join(UP, n + '.png'))
wr = lambda n, a: cv2.imwrite(os.path.join(FIX, n + '.png'), np.clip(a + .5, 0, 255).astype(np.uint8) if a.dtype != np.uint8 else a)
REF = 'N4-11-C-E-dry'
MARKS = {'bindi': (660, 974, 34), 'nose': (702, 1160, 60), 'earring': (458, 1275, 22), 'ear': (420, 1232, 62)}   # x, y, half size on the reference
PIN = [(250, 1000), (330, 830), (520, 760), (760, 790), (900, 900), (980, 1080), (950, 1300), (830, 1440), (640, 1560), (430, 1500), (290, 1330), (230, 1180)]   # head outline: does not move
def find(ref, im, x, y, h, s=80):
    t = ref[y - h:y + h, x - h:x + h]; w = im[y - h - s:y + h + s, x - h - s:x + h + s]
    r = cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r)
    return p[0] - s, p[1] - s, v
def tps_field(src, dst, shape, step=8):
    """displacement (image -> where to read) from pairs, thin plate spline, on a coarse grid"""
    P = np.float64(dst); D = np.float64(src) - P; n = len(P)
    K = np.zeros((n, n))
    def U(r2): return np.where(r2 > 0, r2 * np.log(np.maximum(r2, 1e-9)) / 2, 0)
    K = U(((P[:, None] - P[None]) ** 2).sum(2)) + np.eye(n) * 1e3
    Q = np.hstack([np.ones((n, 1)), P]); L = np.zeros((n + 3, n + 3)); L[:n, :n] = K; L[:n, n:] = Q; L[n:, :n] = Q.T
    Wt = np.linalg.solve(L, np.vstack([D, np.zeros((3, 2))]))
    h, w = shape; ys, xs = np.mgrid[0:h:step, 0:w:step]; G = np.stack([xs.ravel(), ys.ravel()], 1).astype(np.float64)
    r = U(((G[:, None] - P[None]) ** 2).sum(2)); F = r @ Wt[:n] + np.hstack([np.ones((len(G), 1)), G]) @ Wt[n:]
    F = F.reshape(xs.shape + (2,)).astype(np.float32)
    F = cv2.resize(F, (w, h), interpolation=cv2.INTER_CUBIC)
    ym, xm = np.mgrid[0:h, 0:w].astype(np.float32)
    m = np.exp(-(((xm - 640) / 430) ** 4 + ((ym - 1170) / 470) ** 4))[..., None]      # nothing moves outside the head
    return F * m, xm, ym
WET = ('N4-11-C-F', 'N4-11-C-G', 'N4-11-C-H', 'N4-11-C-I'); TEAR_ROWS = (1150, 1210, 1270, 1330)
def ridge(g):
    r = g.astype(np.float32) - cv2.GaussianBlur(g, (0, 0), 7).astype(np.float32); out = {}
    for y in TEAR_ROWS:
        row = r[y - 3:y + 4, 520:680].mean(0); x = int(row.argmax()); out[y] = x + 520 if row[x] > 5 else None
    return out
def heads():
    ref = rd(REF); rg = cv2.GaussianBlur(cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), (0, 0), 1.2); h, w = rg.shape
    face = np.zeros((h, w), np.float32); cv2.ellipse(face, (690, 1170), (260, 300), 0, 0, 360, 1, -1); fm = cv2.GaussianBlur(face, (0, 0), 30)
    rc = ref[face > 0].astype(np.float32).mean(0); log = {}
    wet_ref = cv2.GaussianBlur(cv2.cvtColor(rd('N4-11-C-E'), cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
    os.makedirs(os.path.join(FIX, 'mouths'), exist_ok=True)
    for p in ('N4-11-C-C', 'N4-11-C-F', 'N4-11-C-G', 'N4-11-C-H', 'N4-11-C-I'):
        a = rd(p); g = cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
        src, dst = [], []; log[p] = {}
        for k, (x, y, hs) in MARKS.items():
            dx, dy, v = find(rg, g, x, y, hs); log[p][k] = (dx, dy, round(v, 2))
            if v > 0.55: src.append((x + dx, y + dy)); dst.append((x, y))
        if p in WET:                                              # the tear lines on one path: ridge of the line row by row
            ra = ridge(wet_ref); rb = ridge(g)
            for yy in TEAR_ROWS:
                if ra[yy] and rb[yy] and abs(ra[yy] - rb[yy]) < 45: src.append((rb[yy], yy)); dst.append((ra[yy], yy))
        src += PIN; dst += PIN
        F, xm, ym = tps_field(src, dst, (h, w))
        mx, my = xm + F[..., 0], ym + F[..., 1]
        o = cv2.remap(a, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        gain = rc / o[face > 0].mean(0); log[p]['gain'] = gain.round(3).tolist()
        o = o * (1 + (gain - 1) * fm[..., None]); wr(p, o)
        sub = {'N4-11-C-F': 'N4-11-C-F', 'N4-11-C-G': 'N4-11-C-G'}.get(p)
        if sub:                                                   # the mouth set takes the same warp and colour, into a plate size box
            d = os.path.join(LIP, sub); bx, by, bs = json.load(open(os.path.join(d, 'box.json')))['box']; od = os.path.join(FIX, 'mouths', sub); os.makedirs(od, exist_ok=True)
            for f in os.listdir(d):
                if not f.endswith('.png') or f == 'check.png': continue
                pt = cv2.imread(os.path.join(d, f), -1); c = np.zeros((h, w, 4), np.uint8); c[by:by + bs, bx:bx + bs] = pt
                r = cv2.remap(c, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)[by:by + bs, bx:bx + bs].astype(np.float32)
                r[..., :3] *= 1 + (gain - 1) * fm[by:by + bs, bx:bx + bs, None]
                cv2.imwrite(os.path.join(od, f), np.clip(r, 0, 255).astype(np.uint8))
            json.dump(dict(box=[bx, by, bs]), open(os.path.join(od, 'box.json'), 'w'))
    json.dump(log, open(os.path.join(FIX, 'heads.json'), 'w'), indent=0, default=float)
    for p, v in log.items(): print(p, v)
def soft(shape, pts, f):
    m = np.zeros(shape[:2], np.float32); cv2.fillPoly(m, [np.int32(pts)], 1.0)
    return cv2.GaussianBlur(m, (0, 0), f)[..., None] if f else m[..., None]
def glass_inside(a):
    """M4: the whole inside of the rim as steel: each column keeps the back wall's colour from high in the rim and darkens a little down it. No straight edge, no water highlight"""
    o = a.astype(np.float32); cx, cy, rx, ry = 966, 1877, 75, 33
    row = cv2.GaussianBlur(o[cy - 25:cy - 21].mean(0, keepdims=True), (0, 0), 3)
    y, x = np.mgrid[0:o.shape[0], 0:o.shape[1]].astype(np.float32)
    d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2; m = np.clip((1.02 - d) / .10, 0, 1)[..., None]
    t = np.clip((y - (cy - ry)) / (2 * ry), 0, 1)[..., None]
    return o * (1 - m) + row * (1 - .32 * t) * m
def glass():
    day = rd('N4-01-day'); wr('N4-01-day', glass_inside(day))
    n = rd('N4-01-night'); g = glass_inside(n)
    # the strip pocket: back to the tablet strip (day pixels through a fit to night on the strip), then one empty pocket at a tablet's own size
    y0, y1, x0, x1 = 2130, 2290, 900, 1110
    A = day[y0:y1, x0:x1].reshape(-1, 3).astype(np.float64); B = n[y0:y1, x0:x1].reshape(-1, 3).astype(np.float64); keep = np.ones(len(A), bool)
    yy, xx = np.mgrid[y0:y1, x0:x1]; keep = (((xx - 1032) / 75.) ** 2 + ((yy - 2200) / 65.) ** 2 > 1).ravel()
    M = np.linalg.lstsq(np.hstack([A[keep], np.ones((keep.sum(), 1))]), B[keep], rcond=None)[0]
    fit = (np.hstack([day.reshape(-1, 3).astype(np.float64), np.ones((day.shape[0] * day.shape[1], 1))]) @ M).reshape(day.shape).astype(np.float32)
    y, x = np.mgrid[0:day.shape[0], 0:day.shape[1]].astype(np.float32); m = np.clip((1.25 - (((x - 1032) / 70) ** 2 + ((y - 2200) / 62) ** 2)) / .25, 0, 1)[..., None]
    g = g * (1 - m) + fit * m
    L = np.clip(g, 0, 255).astype(np.uint8).copy(); c = (1007, 2207); ax = (19, 15)
    cv2.ellipse(L, c, ax, -12, 0, 360, (150, 128, 140), -1, cv2.LINE_AA); cv2.ellipse(L, (c[0], c[1] - 4), (ax[0] - 3, ax[1] - 4), -12, 180, 360, (105, 88, 100), -1, cv2.LINE_AA); cv2.ellipse(L, c, ax, -12, 0, 360, (62, 44, 56), 2, cv2.LINE_AA)
    wr('N4-01-night', L)
def door():
    """M8: N4-04's doorway to the night hall of N4-05 (dark, the lamp's wedge on its floor); the room floor past the sill back to room colour; the blue halo on the frame off. N4-12's hall a step down."""
    F = dict(h=[(994, 112), (1270, 112), (1270, 815), (994, 815)])
    for n in ('N4-04-O-night', 'N4-04-O-press1', 'N4-04-O-press2'):
        a = rd(n); o = a.astype(np.float32)
        hall = soft(a.shape, [(990, 108), (1272, 108), (1272, 1052), (990, 1052)], 3)
        lum = o.mean(2, keepdims=True); w = o[300:700, 1040:1200].mean(); t = np.float32((45, 30, 36)) * (.75 + .25 * lum / w)
        y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
        wedge = np.exp(-(((x - 1140 - (y - 1050) * -.12) / 95) ** 2)) * np.clip((y - 800) / 240, 0, 1); wedge = wedge[..., None]
        t = t * (1 - .85 * wedge) + np.float32((70, 104, 170)) * (.85 * wedge)       # warm wedge on the hall floor
        o = o * (1 - hall) + t * hall
        fl = soft(a.shape, [(860, 1050), (1404, 1050), (1404, 1430), (930, 1430)], 16)   # the blue room floor past the sill: only where it is still bluer than the room floor
        fl = fl * np.clip((o[..., 0:1] - o[..., 2:3] + 22) / 26, 0, 1)
        o = o * (1 - fl) + o * (np.float32((100, 92, 138)) / np.float32((124, 95, 112))) * fl
        for box in ((908, 40, 934, 1050), (900, 34, 1300, 60)):                        # halo on the wall and over the frame: the wall from beside it
            x0, y0, x1, y1 = box; m = np.zeros(a.shape[:2], np.uint8); m[y0:y1, x0:x1] = 255
            o = cv2.inpaint(np.clip(o, 0, 255).astype(np.uint8), m, 5, cv2.INPAINT_TELEA).astype(np.float32)
        wr(n, o)
    a = rd('N4-15-door'); o = a.astype(np.float32); K = 1404 / 870; X = lambda v: (v - 534) * K; y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)   # the door crop: same hall
    hall = soft(a.shape, [(X(992), 120 * K), (X(1272) + 40, 120 * K), (X(1272) + 40, 1052 * K), (X(992), 1052 * K)], 4)
    lum = o.mean(2, keepdims=True); tt = np.float32((45, 30, 36)) * (.75 + .25 * lum / o[int(300 * K):int(700 * K), int(X(1040)):int(X(1200))].mean())
    wedge = (np.exp(-(((x - X(1140) - (y - 1050 * K) * -.12) / (95 * K)) ** 2)) * np.clip((y - 800 * K) / (240 * K), 0, 1))[..., None]
    tt = tt * (1 - .85 * wedge) + np.float32((70, 104, 170)) * (.85 * wedge)
    wr('N4-15-door', o * (1 - hall) + tt * hall)
    a = rd('N4-12-wide'); o = a.astype(np.float32); y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    m = soft(a.shape, [(985, 482), (1296, 482), (1296, 1120), (985, 1120)], 4) * np.clip((1180 - y) / 200, 0, 1)[..., None]
    wr('N4-12-wide', o * (1 - m) + o * np.float32((.62, .52, .52)) * m)
    b = rd('N4-03-T-dry'); hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] *= .76; wr('N4-03-T-dry', cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR))
def n508():
    """M5: the camcorder is in his hand: the pocket's mouth dark and empty"""
    a = rd('N5-08').astype(np.float32)
    m = soft(a.shape, [(652, 2007), (706, 1964), (790, 1977), (818, 1981), (800, 1992), (770, 2008), (745, 2013), (705, 2011)], 1.6)
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); t = np.clip((y - 1960) / 55, 0, 1)[..., None]
    wr('N5-08', a * (1 - m) + (np.float32((30, 24, 24)) * (1 - t) + np.float32((16, 12, 13)) * t) * m)
EXT = 2 * 136                                                     # N5-01: rows of floor added below (build/up px)
def n501():
    """M6: more floor below so the crop can lift the bag above the caption zone: the same tiles one tile nearer, through the floor plane (vanishing point measured). Bag a little brighter"""
    yh, xv, dv = 1146.0, 991.0, 8.2e-5
    for n in ('N5-01a', 'N5-01b'):
        a = rd(n).astype(np.float32); h, w = a.shape[:2]; H = h + EXT
        bag = soft(a.shape, [(190, 2200), (420, 2200), (480, 2660), (190, 2660)], 26); a = a * (1 - bag) + np.clip(a * 1.22 + 6, 0, 255) * bag
        y, x = np.mgrid[h - 60:H, 0:w].astype(np.float32); ys = yh + 1 / (1 / (y - yh) + dv); xs = xv + (x - xv) * (ys - yh) / (y - yh)
        ext = cv2.remap(a, xs, ys, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        o = np.vstack([a, np.zeros((EXT, w, 3), np.float32)]); k = np.clip(np.arange(60, dtype=np.float32) / 60, 0, 1)[:, None, None]
        o[h - 60:h] = o[h - 60:h] * (1 - k) + ext[:60] * k; o[h:] = ext[60:]
        wr(n, o)
MORPH_N = 9
def morph():
    """C-B to C-C: her face inside the same head outline is drawn turned, so no shift can clear it: the features travel from one drawing to the other while the plates fade. Whole plates, on twos, head region only"""
    B = rd('N4-11-C-B'); Cc = cv2.imread(os.path.join(FIX, 'N4-11-C-C.png')); h, w = B.shape[:2]
    #      bindi       brow in L   brow out L  brow in R   brow out R  eye L       eye R       nose        mouth L     mouth R     mouth       chin        earring     ear
    PB = [(719, 1042), (690, 1060), (563, 1127), (752, 1052), (817, 1070), (643, 1170), (787, 1133), (760, 1220), (710, 1330), (803, 1273), (760, 1300), (740, 1403), (480, 1292), (447, 1240)]
    PC = [(659, 975), (640, 993), (517, 1077), (690, 990), (767, 1017), (587, 1117), (747, 1080), (707, 1163), (653, 1270), (770, 1223), (720, 1240), (680, 1350), (457, 1275), (433, 1233)]
    for k in range(1, MORPH_N + 1):
        u = k / (MORPH_N + 1); u = u * u * (3 - 2 * u); P = [((1 - u) * a[0] + u * b[0], (1 - u) * a[1] + u * b[1]) for a, b in zip(PB, PC)]
        F, xm, ym = tps_field(PB + PIN, P + PIN, (h, w)); bw = cv2.remap(B, xm + F[..., 0], ym + F[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        F, xm, ym = tps_field(PC + PIN, P + PIN, (h, w)); cw = cv2.remap(Cc, xm + F[..., 0], ym + F[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        wr(f'N4-11-BC{k}', bw.astype(np.float32) * (1 - u) + cw.astype(np.float32) * u)
if __name__ == '__main__':
    want = sys.argv[1:] or ['heads', 'morph', 'glass', 'door', 'n508', 'n501']
    for x in want: globals()[x]()
