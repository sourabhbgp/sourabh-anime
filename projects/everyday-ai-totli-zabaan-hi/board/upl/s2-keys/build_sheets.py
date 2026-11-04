"""Scene 2 in-between sheets (4x2, 1536x1024, cells 368x488): cells 1 to 4 the start key crop, cells 5 to 8 the end key crop, the end key registered
to the start key on what does not move. Regions are ekonte px of the start key. Writes sheet-K1..K5.png, sheets.json and the registration
(end key -> start key, x3 plate px) in build/fall/s2/reg.json."""
import json, os, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..')); UP = os.path.join(PRJ, 'build/up')
SETS = {  # name: start, end, region (ekonte px of start, 368:488), fixed boxes for the registration (fractions of the frame)
 'K1': ('S2-01a', 'S2-01b', (0, 0, 700, 928), [(.45, .0, 1, .4), (.0, .5, 1, 1)]),
 'K2': ('S2-02a', 'S2-02b', (60, 280, 739, 1180), [(.62, .1, 1, .5), (.0, .0, .9, .1), (.5, .72, 1, 1)]),
 'K3': ('S2-03a', 'S2-03b', (0, 120, 428, 688), [(.35, .0, 1, .3), (.5, .6, 1, 1)]),
 'K4': ('S2-04a', 'S2-04b', (60, 280, 739, 1180), [(.62, .1, 1, .5), (.0, .0, .9, .1), (.5, .72, 1, 1)]),
 'K5': ('S2-05a', 'S2-05b', (0, 300, 380, 804), [(.0, .0, 1, .36), (.45, .36, 1, .55), (.0, .86, 1, 1)]),
}
sift = cv2.SIFT_create(8000)
def reg(a, b, boxes):
    k = 1400.0 / a.shape[1]; A = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); B = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    m = np.zeros(A.shape[:2], np.uint8)
    for x0, y0, x1, y1 in boxes: m[int(y0 * m.shape[0]):int(y1 * m.shape[0]), int(x0 * m.shape[1]):int(x1 * m.shape[1])] = 255
    k1, d1 = sift.detectAndCompute(cv2.cvtColor(B, cv2.COLOR_BGR2GRAY), m); k2, d2 = sift.detectAndCompute(cv2.cvtColor(A, cv2.COLOR_BGR2GRAY), m)
    g = [p for p, q in cv2.BFMatcher().knnMatch(d1, d2, k=2) if p.distance < .75 * q.distance]
    M, inl = cv2.estimateAffinePartial2D(np.float32([k1[p.queryIdx].pt for p in g]), np.float32([k2[p.trainIdx].pt for p in g]), ransacReprojThreshold=2.0, maxIters=20000)
    M = M.copy(); M[:, 2] /= k
    return M, int(inl.sum())
meta = {}; R = {}
for n, (a, b, r, fx) in SETS.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    A = cv2.imread(os.path.join(UP, a + '.png')); B = cv2.imread(os.path.join(UP, b + '.png'))
    M, inl = reg(A, B, fx); W = cv2.warpAffine(B, M, (A.shape[1], A.shape[0]), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    print(n, inl, M.round(4).tolist(), round(float(np.abs(A.astype(int) - W).mean()), 1))
    x0, y0, x1, y1 = [v * 3 for v in r]
    s = np.full((1024, 1536, 3), 255, np.uint8)
    for i in range(8):
        c = cv2.resize((A if i < 4 else W)[y0:y1, x0:x1], (368, 488), interpolation=cv2.INTER_AREA)
        s[16 + (i // 4) * 504:16 + (i // 4) * 504 + 488, 16 + (i % 4) * 384:16 + (i % 4) * 384 + 368] = c
    cv2.imwrite(os.path.join(HERE, f'sheet-{n}.png'), s)
    meta[n] = dict(start=a, end=b, region=[x0, y0, x1, y1]); R[n] = M.tolist()
p = os.path.join(HERE, 'sheets.json'); o = json.load(open(p)) if os.path.exists(p) else {}; o.update(meta); json.dump(o, open(p, 'w'), indent=1)
p = os.path.join(PRJ, 'build/fall/s2/reg.json'); o = json.load(open(p)) if os.path.exists(p) else {}; o.update(R); json.dump(o, open(p, 'w'), indent=1)
