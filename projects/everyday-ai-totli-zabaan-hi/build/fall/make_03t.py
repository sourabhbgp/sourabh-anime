"""S1-03t1..6: his head turning from S1-03bL (eyes down at her) to S1-03b (eyes on the phone), mouth closed, on the S1-03b plate, method as make_w.py: cells 2 to 7 of
board/chatgpt/s1-fix/T1-head-turn.png, upscaled x4, aligned on shirt, strap and door, only head and neck pasted over a head-free plate (fitted wall, shirt always the plate's).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_03t.py [raw.png] [cell order, default 234567]"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 'pats'); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
RAW = sys.argv[1] if len(sys.argv) > 1 else 'T2-head-turn.png'; ORDER = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '234567')]
P = cv2.imread(os.path.join(UP, 'S1-03b.png')); PH, PW = P.shape[:2]; X0, Y0, X1, Y1 = 640, 340, 1120, 976; RW, RH = X1 - X0, Y1 - Y0
g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/s1-fix', RAW)); w = g.min(2) > 235
def runs(fr, L):
    idx = np.where(fr < .93)[0]; out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - out[-1][1] <= 2: out[-1][1] = i
        else: out.append([i, i])
    return [(int(a), int(b)) for a, b in out if b - a > L / 10]
XS = runs(w.mean(0), g.shape[1]); YS = runs(w.mean(1), g.shape[0]); assert len(XS) == 4 and len(YS) == 2, (XS, YS)
cells = [g[a + 2:b - 1, x + 2:y - 1] for a, b in YS for x, y in XS]
wall = np.float32(P[400:470, 640:700].reshape(-1, 3).mean(0))
def sil(im, y1=800):
    d = np.abs(im.astype(np.float32) - wall).max(2) > 30; b = np.zeros(d.shape, np.uint8); b[390:y1, 640:1000] = 1
    s = (d & (b > 0)).astype(np.uint8); s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(s, 8); s = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    c, _ = cv2.findContours(s, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(s, c, -1, 1, -1); return s
def shirt(im):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); t = ((h[..., 0] > 88) & (h[..., 0] < 118) & (h[..., 2] < 125) & (h[..., 2] > 38) & (h[..., 1] > 45)).astype(np.uint8); t[:700] = 0
    return cv2.morphologyEx(t, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
sh = cv2.morphologyEx(shirt(P), cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
sP = sil(P); old = cv2.dilate(sP, np.ones((9, 9), np.uint8)); old[735:] = 0; old[sh > 0] = 0
v = np.zeros((PH, PW), np.float32); v[250:760, 520:990] = 1; v[cv2.dilate(sP, np.ones((81, 81), np.uint8)) > 0] = 0; v[cv2.dilate(sh, np.ones((31, 31), np.uint8)) > 0] = 0
num = cv2.GaussianBlur(P.astype(np.float32) * v[..., None], (0, 0), 70); den = cv2.GaussianBlur(v, (0, 0), 70)
fit = (num / np.maximum(den, 1e-4)[..., None])[320:860, 560:1100]                 # the wall's own colour carried in from around the head
base = P.astype(np.float32).copy(); ao = np.maximum(cv2.GaussianBlur(old.astype(np.float32), (0, 0), 2), np.clip(cv2.GaussianBlur(cv2.dilate(old, np.ones((51, 51), np.uint8)).astype(np.float32), (0, 0), 8), 0, 1) * np.clip((722 - np.arange(PH, dtype=np.float32)) / 12, 0, 1)[:, None])
lim = np.ones_like(ao); lim[700:, 960:] = 0; ao = ao * cv2.GaussianBlur(lim, (0, 0), 12); ao[:, 992:] = 0; ao = ao * cv2.GaussianBlur((1 - sh).astype(np.float32), (0, 0), 2)
ao = ao[320:860, 560:1100, None]; base[320:860, 560:1100] = base[320:860, 560:1100] * (1 - ao) + fit * ao
cv2.imwrite(os.path.join(T, 'S1-03b-headfree.png'), np.clip(base, 0, 255).astype(np.uint8))
sift = cv2.SIFT_create(8000); fm = np.zeros((RH, RW), np.uint8); fm[int(.72 * RH):, :] = 255; fm[:, int(.8 * RW):] = 255
kp, dp = sift.detectAndCompute(cv2.cvtColor(P[Y0:Y1, X0:X1], cv2.COLOR_BGR2GRAY), fm); frames = []; log = {}
for n, ci in enumerate(ORDER, 1):
    src = os.path.join(T, f'{RAW[:2]}-c{ci}.png'); up = src[:-4] + '-x4.png'; cv2.imwrite(src, cells[ci - 1])
    if not os.path.exists(up) or os.path.getmtime(up) < os.path.getmtime(src):
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
    im = cv2.resize(cv2.imread(up), (RW, RH), interpolation=cv2.INTER_AREA); kc, dc = sift.detectAndCompute(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), None)
    gg = [a for a, b in cv2.BFMatcher().knnMatch(dc, dp, k=2) if a.distance < .8 * b.distance]
    M, inl = cv2.estimateAffinePartial2D(np.float32([kc[a.queryIdx].pt for a in gg]), np.float32([kp[a.trainIdx].pt for a in gg]), ransacReprojThreshold=3, maxIters=20000); M = M.copy(); M[:, 2] += [X0, Y0]
    wp = cv2.warpAffine(im, M, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    s = sil(wp, 830); hv = cv2.cvtColor(wp, cv2.COLOR_BGR2HSV); skin = ((hv[..., 0] >= 6) & (hv[..., 0] <= 22) & (hv[..., 1] > 90) & (hv[..., 2] > 150)).astype(np.uint8)
    low = cv2.dilate(cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), np.ones((7, 7), np.uint8))
    s[745:] &= low[745:]; s[745:, :770] = 0; s[745:, 950:] = 0; s[sh > 0] = 0; c_, _ = cv2.findContours(s, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(s, c_, -1, 1, -1); s[sh > 0] = 0
    nl, l, st, _ = cv2.connectedComponentsWithStats(s, 8); s = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    a = cv2.GaussianBlur(s.astype(np.float32), (0, 0), 1.2)[..., None]; o = np.clip(base * (1 - a) + wp.astype(np.float32) * a + .5, 0, 255).astype(np.uint8); frames.append(o)
    d = np.abs(o.astype(int) - P).max(2) > 0; y, x = np.where(d); log[f't{n}'] = dict(cell=ci, inliers=int(inl.sum()), scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4), bbox=[int(x.min()), int(y.min()), int(x.max()), int(y.max())])
    cv2.imwrite(os.path.join(UP, f'S1-03t{n}.png'), o); cv2.imwrite(os.path.join(EK, f'S1-03t{n}.png'), cv2.resize(o, (466, 832), interpolation=cv2.INTER_AREA))
print(json.dumps(log)); json.dump(log, open(os.path.join(T, 'S1-03t.json'), 'w'), indent=1)
cr = [cv2.resize(f_[380:880, 640:1100], None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA) for f_ in frames]
cv2.imwrite(os.path.join(T, 'S1-03t-strip.jpg'), np.vstack([np.hstack(cr[:3]), np.hstack(cr[3:])]), [cv2.IMWRITE_JPEG_QUALITY, 92])
