"""Scene 1 C4 (2026-11-04): the finger release as drawn in-betweens (reel-art in-between method).
Input: board/chatgpt/mouths-s1/E1-finger-release.png (4x2 from upl/mouths-s1/sheet-E1.png, region per extras.json E1:
x3-plate px [0, 90, 1284, 1794] of S1-10c/10d/10e). Play order 1, 2, 3, 5, 4, 6, 7, 8 (cell 5's hand is nearer her
fingers than cell 4's). Each cell is upscaled x4 (Real-ESRGAN animevideov3), aligned to the S1-10c x3 plate on the parts
that must not move (lamp, nightstand, bed rail: similarity, RANSAC on SIFT), and only the two hands' regions are pasted
over the ONE fixed plate (S1-10c), feathered by where the aligned cell differs from the plate.
Writes build/up/S1-10r1..r8.png (x3 plates, play order) and board/ekonte/S1-10r1..r8.png (their 1/3 size, for the builder's
size bookkeeping), build/fall/release/check-*.jpg.
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_release.py
"""
import os, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
TMP = os.path.join(HERE, 'release'); os.makedirs(TMP, exist_ok=True)
UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/mouths-s1/E1-finger-release.png'))
XS = [(9, 383), (393, 767), (777, 1151), (1161, 1536)]; YS = [(0, 507), (517, 1024)]
T = 2
cells = [g[y0 + T:y1 - T, x0 + T:x1 - T] for y0, y1 in YS for x0, x1 in XS]
ORDER = [1, 2, 3, 4, 5, 6, 7, 8]   # brief: 1,2,3,5,4,... but measured on the aligned frames cell 4's hand is LOWER (nearer her fingers) than cell 5's, so 5 before 4 made the hand bounce
P = cv2.imread(os.path.join(UP, 'S1-10c.png')); PH, PW = P.shape[:2]
RX0, RY0, RX1, RY1 = 0, 90, 1284, 1794
FIXED = [(0.0, 0.0, 0.45, 0.50)]                         # region fractions: rail, lamp, nightstand (no hands there)
ZONES = [(0.40, 0.0, 1.0, 0.78), (0.0, 0.45, 0.80, 0.99)]  # his hand and arm; her hand with the button
sift = cv2.SIFT_create(10000)

def frac_mask(boxes, h, w, x0=0, y0=0, rw=None, rh=None):
    m = np.zeros((h, w), np.float32)
    rw = rw or w; rh = rh or h
    for a, b, c, d in boxes:
        m[y0 + int(b * rh):y0 + int(d * rh), x0 + int(a * rw):x0 + int(c * rw)] = 1
    return m

fixed_p = (frac_mask(FIXED, PH, PW, RX0, RY0, RX1 - RX0, RY1 - RY0) * 255).astype(np.uint8)
# the lamp and the rail are drawn out of focus (few features): match the WHOLE cell against the plate region at half
# size (RANSAC keeps the static parts; the hands are outliers), then scale the fit back up
RH = cv2.resize(P[RY0:RY1, RX0:RX1], None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
kp_p, d_p = sift.detectAndCompute(cv2.cvtColor(RH, cv2.COLOR_BGR2GRAY), None)
zone = cv2.GaussianBlur(frac_mask(ZONES, PH, PW, RX0, RY0, RX1 - RX0, RY1 - RY0), (0, 0), 12)
log = {}
for k, ci in enumerate(ORDER, start=1):
    src = os.path.join(TMP, f'cell{ci}.png'); up = os.path.join(TMP, f'cell{ci}-x4.png')
    cv2.imwrite(src, cells[ci - 1])
    if not os.path.exists(up):
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'],
                       cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
    c = cv2.imread(up)
    c = cv2.resize(c, (RX1 - RX0, int(round(c.shape[0] * (RX1 - RX0) / c.shape[1]))), interpolation=cv2.INTER_AREA)
    ch = cv2.resize(c, (c.shape[1] // 2, c.shape[0] // 2), interpolation=cv2.INTER_AREA)
    kc, dc = sift.detectAndCompute(cv2.cvtColor(ch, cv2.COLOR_BGR2GRAY), None)
    m = cv2.BFMatcher().knnMatch(dc, d_p, k=2)
    gg = [a for a, b in m if a.distance < 0.8 * b.distance]
    S = np.float32([kc[a.queryIdx].pt for a in gg]); D = np.float32([kp_p[a.trainIdx].pt for a in gg])
    Mh, inl = cv2.estimateAffinePartial2D(S, D, ransacReprojThreshold=3.0, maxIters=20000)
    M = Mh.copy(); M[:, 2] = Mh[:, 2] * 2 + np.array([RX0, RY0])      # half-size fit -> plate px
    wp = cv2.warpAffine(c, M, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    cov = cv2.warpAffine(np.full(c.shape[:2], 255, np.uint8), M, (PW, PH), flags=cv2.INTER_LINEAR)
    cov = cv2.erode(cov, np.ones((25, 25), np.uint8)).astype(np.float32) / 255
    dif = cv2.GaussianBlur(np.abs(wp.astype(np.float32) - P.astype(np.float32)).max(2), (0, 0), 3)
    mk = cv2.dilate((dif > 30).astype(np.uint8), np.ones((41, 41), np.uint8))
    mk = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 10) * zone * cov
    if k == 1:
        mk = mk * 0                                        # frame 1 = the plate itself (S1-10c, as held through his line)
    comp = np.clip(P.astype(np.float32) * (1 - mk[..., None]) + wp.astype(np.float32) * mk[..., None] + 0.5, 0, 255).astype(np.uint8)
    cv2.imwrite(os.path.join(UP, f'S1-10r{k}.png'), comp)
    cv2.imwrite(os.path.join(EK, f'S1-10r{k}.png'), cv2.resize(comp, (PW // 3, PH // 3), interpolation=cv2.INTER_AREA))
    fx = (fixed_p > 0) & (cov > 0.99)
    log[f'r{k}'] = dict(cell=ci, inliers=int(inl.sum()), scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4),
                        fixed_err=round(float(np.abs(wp.astype(np.float32) - P.astype(np.float32)).max(2)[fx].mean()), 1),
                        pasted_pct=round(100 * float((mk > 0.5).mean()), 1))
    cv2.imwrite(os.path.join(TMP, f'check-r{k}.jpg'), cv2.resize(comp[RY0:RY1, RX0:RX1], None, fx=0.5, fy=0.5))
print(json.dumps(log))
json.dump(log, open(os.path.join(TMP, 'align.json'), 'w'), indent=1)
ims = [cv2.resize(cv2.imread(os.path.join(UP, f'S1-10r{k}.png'))[RY0:RY1, RX0:RX1], (321, 426)) for k in range(1, 9)]
cv2.imwrite(os.path.join(TMP, 'check-release.jpg'), np.hstack(ims))
