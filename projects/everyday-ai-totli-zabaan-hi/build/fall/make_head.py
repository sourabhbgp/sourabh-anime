"""Scene 1 his look: head turn drawn in board/chatgpt/pats-s1/H1-head-turn.png (4x2, the S1-09d head crop). Cell 1 = head down to
picture-right, eyes on the box on the floor; cell 8 = S1-09d. Each cell upscaled x4, aligned to the S1-09d x3 plate on the wall, shirt and
strap, only head and neck pasted (hand-free soft mask around the hair + neck), h8 = the plate itself.
Writes build/up/S1-09h1..8.png, board/ekonte/S1-09h1..8.png, build/fall/pats/S1-09h-strip.jpg.
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_head.py"""
import os, json, subprocess, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
TMP = os.path.join(HERE, 'pats'); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
RAW = sys.argv[1] if len(sys.argv) > 1 else 'H2-head-turn.png'
ORDER = [int(c) for c in sys.argv[2]] if len(sys.argv) > 2 else [1, 2, 3, 4, 5, 6, 7, 8]
g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/pats-s1', RAW))
def runs(fr, L):
    idx = np.where(fr < .93)[0]; out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - out[-1][1] <= 2: out[-1][1] = i
        else: out.append([i, i])
    return [r for r in out if r[1] - r[0] > L / 10]
w_ = g.min(2) > 235
XS = runs(w_.mean(0), g.shape[1]); YS = runs(w_.mean(1), g.shape[0]); print(g.shape, XS, YS)
cells = [g[a + 2:b - 1, c + 2:d - 1] for a, b in YS for c, d in XS]
P = cv2.imread(os.path.join(UP, 'S1-09d.png')); PH, PW = P.shape[:2]
RX0, RY0, RX1, RY1 = 570, 270, 1050, 906; RW, RH = RX1 - RX0, RY1 - RY0
sift = cv2.SIFT_create(8000)
# fixed parts in the crop: lower half (shirt, strap, phone) and the door frame at the right
fm = np.zeros((RH, RW), np.uint8); fm[int(.72 * RH):, :] = 255; fm[:, int(.9 * RW):] = 255; fm[:int(.06 * RH), :] = 255
kp, dp = sift.detectAndCompute(cv2.cvtColor(P[RY0:RY1, RX0:RX1], cv2.COLOR_BGR2GRAY), fm)

def sim(a, b, ma=None, mb=None, th=3.0):
    k1, d1 = sift.detectAndCompute(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), ma); k2, d2 = sift.detectAndCompute(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), mb)
    m = cv2.BFMatcher().knnMatch(d1, d2, k=2); gg = [p for p, q in m if p.distance < .8 * q.distance]
    M, inl = cv2.estimateAffinePartial2D(np.float32([k1[p.queryIdx].pt for p in gg]), np.float32([k2[p.trainIdx].pt for p in gg]), ransacReprojThreshold=th, maxIters=20000)
    return M, int(inl.sum())

def cat(A, B):      # A after B
    return (np.vstack([A, [0, 0, 1]]) @ np.vstack([B, [0, 0, 1]]))[:2]

REF = None
if RAW.startswith('H2'):
    # ChatGPT zoomed out in H2. Its cell 1 is the same drawing as H1 cell 1, so H2 -> H1 on the head, H1 -> plate on shirt and door
    h1 = cv2.imread(os.path.join(TMP, 'H1-cell1-x4.png')); h1 = cv2.resize(h1, (RW, int(round(h1.shape[0] * RW / h1.shape[1]))), interpolation=cv2.INTER_AREA)
    kc, dc = sift.detectAndCompute(cv2.cvtColor(h1, cv2.COLOR_BGR2GRAY), None)
    m = cv2.BFMatcher().knnMatch(dc, dp, k=2); gg = [a for a, b in m if a.distance < .8 * b.distance]
    Mh, _ = cv2.estimateAffinePartial2D(np.float32([kc[a.queryIdx].pt for a in gg]), np.float32([kp[a.trainIdx].pt for a in gg]), ransacReprojThreshold=3.0, maxIters=20000)
    REF = dict(h1=h1, Mh=Mh)
frames = []; log = {}
for n, ci in enumerate(ORDER, 1):
    if ci == 8 and n == 8:
        frames.append(P.copy()); continue
    src = os.path.join(TMP, f'{RAW[:2]}-cell{ci}.png'); up = os.path.join(TMP, f'{RAW[:2]}-cell{ci}-x4.png'); cv2.imwrite(src, cells[ci - 1])
    if not os.path.exists(up) or os.path.getmtime(up) < os.path.getmtime(src):
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
    im = cv2.resize(cv2.imread(up), (RW, int(round(RW * cells[ci - 1].shape[0] / cells[ci - 1].shape[1]))), interpolation=cv2.INTER_AREA)
    if REF is None:
        kc, dc = sift.detectAndCompute(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), None)
        m = cv2.BFMatcher().knnMatch(dc, dp, k=2); gg = [a for a, b in m if a.distance < .8 * b.distance]
        S = np.float32([kc[a.queryIdx].pt for a in gg]); D = np.float32([kp[a.trainIdx].pt for a in gg])
        M, inl = cv2.estimateAffinePartial2D(S, D, ransacReprojThreshold=3.0, maxIters=20000)
    else:
        if n == 1:
            REF['c1'] = im; REF['M21'], inl = sim(im, REF['h1'], th=4.0); REF['M21'] = REF['M21']; Mc = np.float32([[1, 0, 0], [0, 1, 0]])
            hm = np.zeros(im.shape[:2], np.uint8); hm[int(.62 * im.shape[0]):, :int(.6 * im.shape[1])] = 255; hm[:int(.1 * im.shape[0]), :] = 255; hm[:, int(.88 * im.shape[1]):] = 255
            REF['hm'] = hm
        else:
            Mc, inl = sim(im, REF['c1'], None, REF['hm'])
        inl = np.ones(int(inl) if np.isscalar(inl) else 1) if False else inl
        M = cat(REF['Mh'], cat(REF['M21'], Mc))
    M = M.copy(); M[:, 2] += [RX0, RY0]
    G = float(os.environ.get('HEADK', '1.04'))                # the cells' head is a little smaller than the plate's: grow it about the neck base
    Mg = np.float64([[G, 0, 800 * (1 - G)], [0, G, 735 * (1 - G)]]); M = cat(Mg, M)
    wp = cv2.warpAffine(im, M, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    # head mask: everything that is not the wall in the cell OR the plate, above the collar
    wall = np.float32(P[RY0 + 40:RY0 + 120, RX0 + 20:RX0 + 120].reshape(-1, 3).mean(0))
    dw = np.maximum(np.abs(wp.astype(np.float32) - wall).max(2), np.abs(P.astype(np.float32) - wall).max(2))
    head = (dw > 24).astype(np.uint8)
    roi = np.zeros((PH, PW), np.uint8); roi[RY0 + 40:RY0 + int(.72 * RH), RX0 + 20:RX0 + int(.86 * RW)] = 1
    head &= roi
    head = cv2.morphologyEx(head, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    nl, lb, st, _ = cv2.connectedComponentsWithStats(head, 8); head = (lb == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    head[640:790, RX0 + int(.24 * RW):RX0 + int(.72 * RW)] = 1      # chin, neck, collar: the plate's jaw must not show through
    mk = cv2.GaussianBlur(cv2.dilate(head, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 3)
    # fade out below the collar so the shirt stays the plate's
    ys = np.arange(PH, dtype=np.float32)[:, None]; mk = mk * np.clip((790 - ys) / 30, 0, 1)
    ring = (cv2.dilate(head, np.ones((45, 45), np.uint8)) > 0) & (cv2.dilate(head, np.ones((15, 15), np.uint8)) == 0) & (ys < 640)
    wp = np.clip(wp.astype(np.float32) + (P[ring].astype(np.float32).mean(0) - wp[ring].astype(np.float32).mean(0)), 0, 255)   # the cell's wall tone to the plate's
    frames.append(np.clip(P * (1 - mk[..., None]) + wp * mk[..., None] + .5, 0, 255).astype(np.uint8))
    log[f'h{n}'] = dict(cell=ci, inliers=int(np.sum(inl)), scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4), shift=[round(float(M[0, 2]), 1), round(float(M[1, 2]), 1)])
for n, f in enumerate(frames, 1):
    cv2.imwrite(os.path.join(UP, f'S1-09h{n}.png'), f); cv2.imwrite(os.path.join(EK, f'S1-09h{n}.png'), cv2.resize(f, (466, 829), interpolation=cv2.INTER_AREA))
print(json.dumps(log))
out = {}
for n, f in enumerate(frames, 1):
    d = np.abs(f.astype(int) - P).max(2) > 2; yy, xx = np.where(d)
    out[f'h{n}'] = [int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(xx) else None
print(json.dumps(out)); json.dump(dict(align=log, bbox_vs_plate=out), open(os.path.join(TMP, 'S1-09h.json'), 'w'), indent=1)
cr = [cv2.resize(f[RY0 - 40:RY1 + 60, RX0 - 60:RX1 + 60], None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA) for f in frames]
cv2.imwrite(os.path.join(TMP, 'S1-09h-strip.jpg'), np.vstack([np.hstack(cr[:4]), np.hstack(cr[4:])]), [cv2.IMWRITE_JPEG_QUALITY, 92])
