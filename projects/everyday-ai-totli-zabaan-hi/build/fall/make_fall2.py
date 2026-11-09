"""Scene 1 THE FALL (2026-11-04): her pat lands on the pill box by mistake, drawn in-betweens board/chatgpt/pats-s1/F2-fall.png.
Sheet F2 = the S1-07k1 key with the frame slid 70 key px right (framing of S1-07f1, room right of the tray). Frame = 1380x2453.
Plate = cell 1 (drawn strip, tray edge, bed end) over a key-based top. Frames 2 to 6: arm and hand (6 also the box) pasted by
difference. In cells 7 and 8 ChatGPT bent the tray's right edge inward, so there only the arm and the box and tablets are taken:
box and tablets are cut by polygon and moved right so they sit where the plate's straight tray edge is, on an empty-tray plate.
Writes build/up/S1-07g1..8.png, board/ekonte/S1-07g1..8.png (1/3), build/fall/pats/S1-07g-strip.jpg, S1-07g.json.
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_fall2.py"""
import os, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
TMP = os.path.join(HERE, 'pats'); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/pats-s1/F2-fall.png'))
XS = [(14, 380), (397, 764), (781, 1148), (1165, 1532)]; YS = [(15, 504), (519, 1009)]
cells = [g[a:b, c:d] for a, b in YS for c, d in XS]
FW, FH, X0, Y0 = 1380, 2453, 210, 0                   # frame on the x3 canvas (x 210..1590)
RY0, RH = 615, 1860                                   # the sheet crop in frame px (y); x covers the whole frame
K = FW / 366.0                                        # cell px -> frame px
sift = cv2.SIFT_create(12000)
# canvas: the key at x3 with a floor patch right of it (only the part above the cell shows)
k = cv2.imread(os.path.join(TMP, 'S1-07k1-x3.png'))[:, :1380]
can = np.zeros((2499, 1590, 3), np.uint8); can[:, :1380] = k
can[:, 1380:] = np.tile(k[:, 225:435], 1)[:, :210]
can[:, 1376:1386] = cv2.GaussianBlur(can, (0, 0), 3)[:, 1376:1386]
F0 = can[Y0:Y0 + FH, X0:X0 + FW].copy()

def up(i):
    s = os.path.join(TMP, f'F2-cell{i}.png'); d = os.path.join(TMP, f'F2-cell{i}-x4.png'); cv2.imwrite(s, cells[i - 1])
    if not os.path.exists(d) or os.path.getmtime(d) < os.path.getmtime(s):
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', s, '-o', d, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'],
                       cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
    im = cv2.imread(d); return cv2.resize(im, (FW, int(round(im.shape[0] * FW / im.shape[1]))), interpolation=cv2.INTER_AREA)

def fit(im, ref, mask=None):
    a = cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); b = cv2.resize(ref, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    mm = None if mask is None else cv2.resize(mask, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_NEAREST)
    ka, da = sift.detectAndCompute(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), None); kb, db = sift.detectAndCompute(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), mm)
    m = cv2.BFMatcher().knnMatch(da, db, k=2); gg = [p for p, q in m if p.distance < .8 * q.distance]
    S = np.float32([ka[p.queryIdx].pt for p in gg]); D = np.float32([kb[p.trainIdx].pt for p in gg])
    M, inl = cv2.estimateAffinePartial2D(S, D, ransacReprojThreshold=3.0, maxIters=20000); M = M.copy(); M[:, 2] *= 2
    return M, int(inl.sum())

ups = {i: up(i) for i in range(1, 9)}
# cell 1 onto the key frame, on the food plate, glass, tray left part and his legs
fm = np.zeros((FH, FW), np.uint8); fm[RY0 + 620:RY0 + 1800, :950] = 255; fm[:RY0 + 100, 200:] = 255
M1, n1 = fit(ups[1], F0, fm)
w1 = cv2.warpAffine(ups[1], M1, (FW, FH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
c1 = cv2.warpAffine(np.full(ups[1].shape[:2], 255, np.uint8), M1, (FW, FH))
a = np.ones((FH, FW), np.float32)
ys = np.arange(FH, dtype=np.float32)[:, None]
a = a * np.clip((ys - (RY0 + 10)) / 70, 0, 1)
plate = (F0 * (1 - a[..., None]) + w1 * a[..., None] + .5).astype(np.uint8)
cv2.imwrite(os.path.join(TMP, 'S1-07g-plate.png'), plate)

def c2f(pts, M):       # cell px (from the cell's own origin) -> frame px
    p = np.float32(pts) * (FW / cells[0].shape[1]); return (p @ M[:, :2].T + M[:, 2])

P = plate.astype(np.float32)
# the empty tray (frames 7, 8), frame px: real wood grain from the empty tray below the box, tray top line carried across,
# the bed above it inpainted
ex0, ex1, by0, tt, ey1 = 930, 1212, 1296, 1494, 1968
E = plate.copy()
src = plate[1975:2235, ex0 - 40:ex1 + 8]
tile = np.vstack([src[::-1], src, src[::-1]])[:ey1 - tt]
fe = np.minimum(np.minimum(np.arange(tile.shape[1]) / 40.0, (tile.shape[1] - 1 - np.arange(tile.shape[1])) / 8.0), 1).astype(np.float32)[None, :]
fe = fe * np.minimum((ey1 - tt - 1 - np.arange(ey1 - tt)) / 30.0, 1).astype(np.float32)[:, None]
reg = E[tt:ey1, ex0 - 40:ex1 + 8].astype(np.float32)
E[tt:ey1, ex0 - 40:ex1 + 8] = (reg * (1 - fe[..., None]) + tile * fe[..., None]).astype(np.uint8)
E[1487:tt, ex0:1236] = E[tt:tt + 1, ex0:1236]
E[1482:1487, ex0:1236] = (25, 30, 55)                 # the tray's top edge line (true line y 1484)
msk = np.zeros((FH, FW), np.uint8); msk[by0:1482, ex0:1250] = 255
E = cv2.inpaint(E, msk, 7, cv2.INPAINT_TELEA).astype(np.float32)

BOX = {7: ([(291, 195), (333, 199), (330, 225), (312, 262), (294, 314), (244, 303), (248, 278)], [(313, 297), (324, 319), (307, 329), (316, 342)], 20),
       8: ([(314, 270), (341, 296), (340, 316), (329, 327), (297, 297), (302, 275)], [(319, 340), (316, 370), (326, 395), (314, 418)], 30)}
fixed = np.zeros((FH, FW), np.uint8); fixed[RY0 + 620:RY0 + 1800, :950] = 255; fixed[:RY0 + 100, :] = 255
frames = [plate]; log = {}
pm = plate
for i in range(2, 9):
    M, n = fit(ups[i], plate, fixed)
    wp = cv2.warpAffine(ups[i], M, (FW, FH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    base = E if i >= 7 else P
    z = np.zeros((FH, FW), np.float32)
    s = FW / cells[0].shape[1]
    def pt(x, y):
        return tuple(np.int32(c2f([(x, y)], M)[0]))
    # arm and hand zone
    ax0, ay0 = pt(0, 90); ax1, ay1 = pt(345, 250)
    z[ay0:ay1, 0:ax1] = 1
    if i == 6:
        bx0, by0 = pt(245, 185); bx1, by1 = pt(345, 360); z[by0:by1, bx0:bx1] = 1
    spr = None
    if i >= 7:
        z[1500:, 900:] = 0; z[1470:1500, 1120:] = 0
        poly, tabs, sh = BOX[i]
        pm_ = np.zeros((FH, FW), np.uint8)
        cv2.fillPoly(pm_, [np.int32(c2f(poly, M))], 255)
        for t in tabs:
            c = c2f([t], M)[0]; cv2.circle(pm_, (int(c[0]), int(c[1])), int(7 * s), 255, -1)
        z[cv2.dilate(pm_, np.ones((9, 9), np.uint8)) > 0] = 0
        spr = (pm_, int(sh * s))
        # the bed behind the old box: the cell's own wrinkles, not the inpaint (ChatGPT's bend is below the tray top, not here)
        bm = np.zeros((FH, FW), np.float32); bm[by0:1482, ex0:1250] = 1
        bm[cv2.dilate(pm_, np.ones((21, 21), np.uint8)) > 0] = 0
        bm = cv2.GaussianBlur(bm, (0, 0), 6)[..., None]
        base = E * (1 - bm) + wp * bm
    zz = cv2.GaussianBlur(z, (0, 0), 8)
    dif = cv2.GaussianBlur(np.abs(wp - base).max(2), (0, 0), 3)
    mk = cv2.dilate((dif > 28).astype(np.uint8), np.ones((31, 31), np.uint8))
    def skin(im):
        h = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV)
        return ((h[..., 0] >= 9) & (h[..., 0] <= 24) & (h[..., 1] > 70) & (h[..., 2] > 130)).astype(np.uint8)
    sk = cv2.morphologyEx(skin(wp) | skin(P), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); sk[1500:] = 0; sk[:950] = 0
    near = cv2.dilate(sk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (201, 201)))   # the bedsheet away from the arm stays the plate's
    if i == 6:
        near[by0:by1, bx0:bx1] = 1
    mk = mk & near
    hand = None
    if i == 7:                                            # her hand lies over the box: the outline is hand-traced on the aligned cell
        hand = np.zeros((FH, FW), np.uint8)
        cv2.fillPoly(hand, [np.int32([(0, 1320), (800, 1345), (920, 1290), (1050, 1285), (1190, 1315), (1202, 1345), (1172, 1366), (1100, 1370), (1052, 1375), (1002, 1388),
                                      (955, 1411), (1010, 1410), (1052, 1413), (1065, 1424), (1057, 1444), (1022, 1455), (972, 1460), (932, 1470), (912, 1483), (870, 1490), (800, 1500), (0, 1500)])], 1)
    mk = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 8) * zz
    comp = base * (1 - mk[..., None]) + wp * mk[..., None]
    if spr:
        pm_, sh = spr
        T = np.float32([[1, 0, sh], [0, 1, 0]])
        # the old box place in the bed band, not under the moved box or her hand: fill from the cell's bed around it
        gap = cv2.dilate(pm_, np.ones((27, 27), np.uint8)); gap[:by0] = 0; gap[1482:] = 0
        if hand is not None:
            gap[hand > 0] = 0
        ga = cv2.GaussianBlur(gap.astype(np.float32) / 255, (0, 0), 3)[..., None]
        comp = comp * (1 - ga) + wp[1392:1404, 985:1015].reshape(-1, 3).mean(0) * ga   # the sheet colour seen between her thumb and fingers
        sp = cv2.warpAffine(wp, T, (FW, FH)); am = cv2.GaussianBlur(cv2.warpAffine(pm_, T, (FW, FH)).astype(np.float32) / 255, (0, 0), 2)
        comp = comp * (1 - am[..., None]) + sp * am[..., None]
        if hand is not None:
            hm = cv2.GaussianBlur(hand.astype(np.float32), (0, 0), 2)[..., None]
            comp = comp * (1 - hm) + wp * hm              # her fingers lie over the box
    frames.append(np.clip(comp + .5, 0, 255).astype(np.uint8))
    log[f'g{i}'] = dict(inliers=n, scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4), shift=[round(float(M[0, 2]), 1), round(float(M[1, 2]), 1)])
for i, f in enumerate(frames, 1):
    cv2.imwrite(os.path.join(UP, f'S1-07g{i}.png'), f); cv2.imwrite(os.path.join(EK, f'S1-07g{i}.png'), cv2.resize(f, (FW // 3, round(FH / 3)), interpolation=cv2.INTER_AREA))
proof = {}
for i, f in enumerate(frames, 1):
    d = np.abs(f.astype(int) - frames[0]).max(2) > 2; yy, xx = np.where(d)
    proof[f'g{i}'] = dict(pct=round(100 * float(d.mean()), 2), bbox=[int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(xx) else None)
print(n1, json.dumps(log)); print(json.dumps(proof))
json.dump(dict(align=log, diff_vs_frame1=proof), open(os.path.join(TMP, 'S1-07g.json'), 'w'), indent=1)
cr = [cv2.resize(f, (345, 613), interpolation=cv2.INTER_AREA) for f in frames]
cv2.imwrite(os.path.join(TMP, 'S1-07g-strip.jpg'), np.vstack([np.hstack(cr[:4]), np.hstack(cr[4:])]), [cv2.IMWRITE_JPEG_QUALITY, 92])
