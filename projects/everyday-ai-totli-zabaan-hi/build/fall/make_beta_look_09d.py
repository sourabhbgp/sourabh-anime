"""Scene 1 C7 (2026-11-04): his new look, S1-09c (down at the box) and S1-09d (at her, mouth closed) = cells of
board/chatgpt/fall-fix/look-09M-edit.png. Same method as make_beta_look.py (S1-09q):
- registers S1-09d onto S1-09c on the room (similarity, RANSAC on SIFT, his body and her face masked out): build/fall/look-reg.json,
  which the builder injects as R.REG[('S1-09L', 'S1-09d')], so the crossfade does not move the room;
- the mouth set video-lip/mouths/S1-09d/: closed = the plate's own mouth, open = cell 3, round = cell 4 (each placed by a
  translation search on the face AROUND the mouth), slight = cell 4's small opening (no blends: a 55 % blend doubled the lip).
Needs build/up/S1-09c.png, S1-09d.png and build/fall/look/c3-x3.png, c4-x3.png (Real-ESRGAN x3).
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_beta_look_09d.py
"""
import os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
EK = os.path.join(PRJ, 'board/ekonte'); UP = os.path.join(PRJ, 'build/up'); TMP = os.path.join(HERE, 'look')
LIP = os.path.join(PRJ, 'video-lip/mouths/S1-09d'); os.makedirs(LIP, exist_ok=True)
sift = cv2.SIFT_create(8000)
c, d = cv2.imread(os.path.join(EK, 'S1-09c.png')), cv2.imread(os.path.join(EK, 'S1-09d.png'))
H, W = d.shape[:2]
def mask(h, w):
    m = np.full((h, w), 255, np.uint8)
    for x0, y0, x1, y1 in ((0.40, 0.10, 0.92, 0.88), (0.0, 0.45, 0.40, 0.72), (0.78, 0.80, 1.0, 0.95)):   # him, her, the box
        m[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 0
    return m
def fit(src, ref, up=2.0):
    a = cv2.resize(src, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC); b = cv2.resize(ref, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
    ka, da = sift.detectAndCompute(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.resize(mask(*src.shape[:2]), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_NEAREST))
    kb, db = sift.detectAndCompute(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), cv2.resize(mask(*ref.shape[:2]), (b.shape[1], b.shape[0]), interpolation=cv2.INTER_NEAREST))
    g = [x for x, y in cv2.BFMatcher().knnMatch(da, db, k=2) if x.distance < 0.75 * y.distance]
    S = np.float32([ka[x.queryIdx].pt for x in g]) / up; D = np.float32([kb[x.trainIdx].pt for x in g]) / up
    M, inl = cv2.estimateAffinePartial2D(S, D, ransacReprojThreshold=1.0, maxIters=10000)
    return M, int(inl.sum()), len(g)
M, n, ng = fit(d, c)
wd = cv2.warpAffine(d, M, (c.shape[1], c.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
room = mask(*c.shape[:2]) > 0
res = float(np.abs(wd.astype(int) - c.astype(int)).mean(2)[room].mean())
res0 = float(np.abs(d[:c.shape[0], :c.shape[1]].astype(int) - c[:, :d.shape[1]].astype(int)).mean(2)[room[:, :d.shape[1]]].mean())
json.dump(dict(M=M.tolist(), inliers=n, matches=ng, room_diff_after=round(res, 2), room_diff_raw=round(res0, 2)), open(os.path.join(HERE, 'look-reg.json'), 'w'), indent=1)
print('reg', M.round(4).tolist(), n, ng, 'room diff raw', round(res0, 2), 'after', round(res, 2))

P = cv2.imread(os.path.join(UP, 'S1-09d.png'))
CX, CY, S = 810, 712, 112                                   # mouth centre on the x3 plate (measured), patch side
bx, by = CX - S // 2, CY - int(S * 0.55)
yy, xx = np.mgrid[0:S, 0:S]
ell = (((xx - S / 2) / (S * 0.40)) ** 2 + ((yy - S * 0.55) / (S * 0.27)) ** 2)
alpha = np.clip((1.0 - ell) / 0.35, 0, 1).astype(np.float32)
def patch(img):
    return np.dstack([img[by:by + S, bx:bx + S].astype(np.float32), alpha * 255]).astype(np.uint8)
mouths = {'closed': patch(P)}
ring = np.zeros(P.shape[:2], np.float32); ring[by - S // 2:by + S + S // 2, bx - S // 2:bx + S + S // 2] = 1
y2, x2 = np.mgrid[0:P.shape[0], 0:P.shape[1]]
ring[(((x2 - (bx + S / 2)) / (S * 0.45)) ** 2 + ((y2 - (by + S * 0.55)) / (S * 0.34)) ** 2) < 1] = 0
def edges(im):
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.5)
    return np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1))
EP = edges(P); log = {}
for nm, state in (('c3', 'open'), ('c4', 'round')):
    src = cv2.imread(os.path.join(TMP, f'{nm}-x3.png')); ES = edges(src); best = None
    y0, y1, x0, x1 = by - S, by + 2 * S, bx - S, bx + 2 * S
    tgt = EP[y0:y1, x0:x1]; rg = ring[y0:y1, x0:x1]
    for dy in range(-30, 31):
        for dx in range(-30, 31):
            e = float((np.abs(ES[y0 - dy:y1 - dy, x0 - dx:x1 - dx] - tgt) * rg).sum())
            if best is None or e < best[0]:
                best = (e, dx, dy)
    e, dx, dy = best
    al = cv2.warpAffine(src, np.float32([[1, 0, dx], [0, 1, dy]]), (P.shape[1], P.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    log[state] = dict(shift_x3_px=[dx, dy], ring_err=round(e / ring.sum(), 2)); mouths[state] = patch(al)
mouths['slight'] = mouths['round'].copy()
for k, v in mouths.items():
    cv2.imwrite(os.path.join(LIP, f'{k}.png'), v)
json.dump(dict(panel='S1-09d.png', box=[bx, by, S], names=list(mouths), log=log), open(os.path.join(LIP, 'box.json'), 'w'), indent=1, default=float)
row = []
for k in ('closed', 'slight', 'open', 'round'):
    q = P.copy().astype(np.float32); pt = mouths[k].astype(np.float32); a = pt[..., 3:] / 255
    q[by:by + S, bx:bx + S] = q[by:by + S, bx:bx + S] * (1 - a) + pt[..., :3] * a
    row.append(cv2.resize(q[by - S:by + S + S // 2, bx - S // 2:bx + S + S // 2].astype(np.uint8), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
cv2.imwrite(os.path.join(LIP, 'check.png'), np.hstack(row))
print(json.dumps(log, default=float), 'box', bx, by, S)
