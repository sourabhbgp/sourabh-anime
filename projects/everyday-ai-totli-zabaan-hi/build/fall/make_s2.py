"""Scene 2 in-betweens (reel-art method). For a set: one fixed plate (start key x3); end key registered to it (reg.json). Each cell of the 4x2 is cut, upscaled
x4, aligned to the plate crop on what must not move, pasted only inside the moving zone by difference. First frame = the plate. Last frame = the real end key inside
the zone, unless end_from_cell. Writes build/up/<name>N.png, board/ekonte/<name>N.png, build/fall/s2/<name>-strip.jpg, <name>.json.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_s2.py K1 [K2 ...]"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 's2'); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
SH = json.load(open(os.path.join(PRJ, 'board/upl/s2-keys/sheets.json'))); REG = json.load(open(os.path.join(T, 'reg.json'))); C = json.load(open(os.path.join(HERE, 's2.json')))
sift = cv2.SIFT_create(12000)
def runs(fr, L):
    idx = np.where(fr < .93)[0]; out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - out[-1][1] <= 2: out[-1][1] = i
        else: out.append([i, i])
    return [(int(a), int(b)) for a, b in out if b - a > L / 10]
def run(key):
    c = C[key]; s = SH[c.get('sheet', key)]; name = c['name']
    P = cv2.imread(os.path.join(PRJ, c.get('plate', 'build/up/%s.png' % s['start']))); PH, PW = P.shape[:2]
    X0, Y0, X1, Y1 = s['region']; RW, RH = X1 - X0, Y1 - Y0
    g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/s2-keys', c['raw'])); w = g.min(2) > 235
    XS = runs(w.mean(0), g.shape[1]); YS = runs(w.mean(1), g.shape[0]); assert len(XS) == 4 and len(YS) == 2, (XS, YS)
    cells = [g[a + 2:b - 1, x + 2:y - 1] for a, b in YS for x, y in XS]
    if c.get('raw2'):                                       # cells 9 to 16 = cells 1 to 8 of a second grid
        g2 = cv2.imread(os.path.join(PRJ, 'board/chatgpt/s2-keys', c['raw2'])); w2 = g2.min(2) > 235
        X2 = runs(w2.mean(0), g2.shape[1]); Y2 = runs(w2.mean(1), g2.shape[0]); cells += [g2[a + 2:b - 1, x + 2:y - 1] for a, b in Y2 for x, y in X2]
    k = 900.0 / RW
    Rg = cv2.resize(P[Y0:Y1, X0:X1], None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    fm = np.zeros(Rg.shape[:2], np.uint8)
    for a, b, cc, d in c['fixed']: fm[int(b * fm.shape[0]):int(d * fm.shape[0]), int(a * fm.shape[1]):int(cc * fm.shape[1])] = 255
    kp, dp = sift.detectAndCompute(cv2.cvtColor(Rg, cv2.COLOR_BGR2GRAY), fm)
    z = np.zeros((PH, PW), np.float32)
    for a, b, cc, d in c['zones']: z[Y0 + int(b * RH):Y0 + int(d * RH), X0 + int(a * RW):X0 + int(cc * RW)] = 1
    sig = max(6, RW / 180); zone = cv2.GaussianBlur(z, (0, 0), sig * 1.5)
    ks = int(RW / 40) | 1
    frames = []; log = {}
    order = c.get('order', list(range(1, 9)))
    for n, ci in enumerate(order, 1):
        src = os.path.join(T, f'{key}-c{ci}.png'); up = src[:-4] + '-x4.png'; cv2.imwrite(src, cells[ci - 1])
        if not os.path.exists(up) or os.path.getmtime(up) < os.path.getmtime(src):
            subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
        im = cv2.imread(up)
        if c.get('stretch'): im = cv2.resize(im, (im.shape[1], int(round(im.shape[1] * RH / RW))), interpolation=cv2.INTER_AREA)   # ChatGPT returned narrower, taller cells
        hh = int(round(im.shape[0] * 900 / im.shape[1])); ih = cv2.resize(im, (900, hh), interpolation=cv2.INTER_AREA)
        kc, dc = sift.detectAndCompute(cv2.cvtColor(ih, cv2.COLOR_BGR2GRAY), None)
        gg = [a for a, b in cv2.BFMatcher().knnMatch(dc, dp, k=2) if a.distance < .8 * b.distance]
        M, inl = cv2.estimateAffinePartial2D(np.float32([kc[a.queryIdx].pt for a in gg]), np.float32([kp[a.trainIdx].pt for a in gg]), ransacReprojThreshold=3.0, maxIters=20000)
        if c.get('lmeds') or not .8 < np.hypot(M[0, 0], M[1, 0]) < 1.25:
            A_ = np.float32([kc[a.queryIdx].pt for a in gg]); B_ = np.float32([kp[a.trainIdx].pt for a in gg]); M, inl = cv2.estimateAffinePartial2D(A_, B_, method=cv2.LMEDS)
        Mf = M.copy(); Mf[:, :2] = M[:, :2] * (900.0 / im.shape[1]) / k; Mf[:, 2] = M[:, 2] / k + [X0, Y0]
        wp = cv2.warpAffine(im, Mf, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        if n == 1 and c.get('first_is_plate', True): frames.append(P.copy()); log[f'{n}'] = dict(cell=ci, plate=True); continue
        if n == 8 and c.get('end_key', True):
            B = cv2.imread(os.path.join(UP, s['end'] + '.png')); wp = cv2.warpAffine(B, np.float64(REG[c.get('sheet', key)]), (PW, PH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        dif = cv2.GaussianBlur(np.abs(wp - P).max(2), (0, 0), 3)
        mk = cv2.dilate((dif > c.get('th', 28)).astype(np.uint8), np.ones((ks, ks), np.uint8))
        mk = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), sig) * zone
        if str(n) in c.get('sheet_fixed', {}):
            # the keys' sheets differ (01b's hem is narrower): over the plate's sheet only her arm is taken (hand traced polygon per frame), the sheet stays the plate's
            hp = cv2.cvtColor(P, cv2.COLOR_BGR2HSV); pk = (((hp[..., 0] <= 7) | (hp[..., 0] >= 170)) & (hp[..., 1] > 70)).astype(np.uint8)
            pk = cv2.morphologyEx(pk, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); pk = cv2.GaussianBlur(pk.astype(np.float32), (0, 0), 3)
            arm = np.zeros((PH, PW), np.uint8)
            cv2.fillPoly(arm, [np.int32(c['sheet_fixed'][str(n)])], 1)
            arm = cv2.GaussianBlur(arm.astype(np.float32), (0, 0), 2.5)
            mk = mk * (1 - pk * (1 - arm))
        frames.append(np.clip(P * (1 - mk[..., None]) + wp * mk[..., None] + .5, 0, 255).astype(np.uint8))
        log[f'{n}'] = dict(cell=ci, inliers=int(inl.sum()), scale=round(float(np.hypot(Mf[0, 0], Mf[1, 0])) * im.shape[1] / RW, 4), pasted=round(100 * float((mk > .5).mean()), 2))
    if c.get('stable'):                                    # one drawing of what must not move in the pasted band, taken from the last frame
        a, b, cc, d = c['stable']; q = np.zeros((PH, PW), np.float32); q[Y0 + int(b * RH):Y0 + int(d * RH), X0 + int(a * RW):X0 + int(cc * RW)] = 1; q = cv2.GaussianBlur(q, (0, 0), 7)[..., None]
        L = cv2.imread(os.path.join(PRJ, c['stable_src'])).astype(np.float32) if c.get('stable_src') else P.astype(np.float32) if c.get('stable_plate') else frames[-1].astype(np.float32); out = []
        for f in frames:                                     # her arm stays over it
            hv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); sk = ((hv[..., 0] >= 8) & (hv[..., 0] <= 22) & (hv[..., 1] > 108) & (hv[..., 2] > 150)).astype(np.uint8)
            r0, r1 = c.get('sk_rows', [.05, .46]); sk[:Y0 + int(r0 * RH)] = 0; sk[Y0 + int(r1 * RH):] = 0
            sk = cv2.morphologyEx(sk, cv2.MORPH_OPEN, np.ones((21, 21), np.uint8)); nl_, lb_, st_, _ = cv2.connectedComponentsWithStats(sk, 8); sk = (lb_ == 1 + int(np.argmax(st_[1:, 4]))).astype(np.uint8)
            sk = cv2.morphologyEx(sk, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
            sk = cv2.GaussianBlur(cv2.dilate(sk, np.ones((23, 23), np.uint8)).astype(np.float32), (0, 0), 2)[..., None]
            qq = q * (1 - sk); out.append(np.clip(f * (1 - qq) + L * qq + .5, 0, 255).astype(np.uint8))
        frames = out
    for n, f in enumerate(frames, 1):
        cv2.imwrite(os.path.join(UP, f'{name}{n}.png'), f); cv2.imwrite(os.path.join(EK, f'{name}{n}.png'), cv2.resize(f, (PW // 3, PH // 3), interpolation=cv2.INTER_AREA))
    proof = {}
    out = cv2.dilate((z == 0).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    zz = cv2.dilate((z > 0).astype(np.uint8), np.ones((int(sig * 9) | 1,) * 2, np.uint8)) > 0
    for n, f in enumerate(frames, 1):
        d = np.abs(f.astype(int) - frames[0]).max(2) > 2; yy, xx = np.where(d)
        proof[n] = dict(bbox=[int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())] if len(xx) else None, changed_outside_zone=int((d & ~zz).sum()))
    print(key, json.dumps(log)); print(json.dumps(proof)); json.dump(dict(align=log, diff=proof), open(os.path.join(T, name + '.json'), 'w'), indent=1)
    cr = [cv2.resize(f[Y0:Y1, X0:X1], (400, int(400 * RH / RW)), interpolation=cv2.INTER_AREA) for f in frames]
    cols = 4; rows = [np.hstack(cr[i:i + cols]) for i in range(0, len(cr), cols)]
    cv2.imwrite(os.path.join(T, name + '-strip.jpg'), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
for key in sys.argv[1:]:
    run(key)
