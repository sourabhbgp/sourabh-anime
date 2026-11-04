"""Scene 2 faces: each cell of the 2x2 return is cut, upscaled x4, aligned to its plate's head crop on what must not move in that cell (hair, ear, background;
the face is an outlier), and pasted on its OWN plate through a feathered ellipse around the face. New file names, originals untouched.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_faces.py F1 [F2]"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 's2'); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
SH = json.load(open(os.path.join(PRJ, 'board/upl/s2-keys/sheets.json'))); C = json.load(open(os.path.join(HERE, 'faces.json')))
sift = cv2.SIFT_create(8000)
def runs(fr, L):
    idx = np.where(fr < .93)[0]; out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - out[-1][1] <= 2: out[-1][1] = i
        else: out.append([i, i])
    return [(int(a), int(b)) for a, b in out if b - a > L / 10]
log = {}
for key in sys.argv[1:]:
    c = C[key]
    g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/s2-keys', c['raw'])); w = g.min(2) > 235
    XS = runs(w.mean(0), g.shape[1]); YS = runs(w.mean(1), g.shape[0]); assert len(XS) == 2 and len(YS) == 2, (XS, YS)
    cells = [g[a + 2:b - 1, x + 2:y - 1] for a, b in YS for x, y in XS]
    for i, cc in enumerate(c['cells']):
        X0, Y0, X1, Y1 = cc.get('region') or SH[key]['region']; S = X1 - X0; i = cc.get('cell', i)
        P = cv2.imread(os.path.join(PRJ, cc.get('plate') or 'build/up/%s.png' % SH[key]['plates'][i])); PH, PW = P.shape[:2]
        src = os.path.join(T, f"{cc['name']}-cell.png"); up = src[:-4] + '-x4.png'; cv2.imwrite(src, cells[i])
        if not os.path.exists(up) or os.path.getmtime(up) < os.path.getmtime(src):
            subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
        im = cv2.resize(cv2.imread(up), (S, S), interpolation=cv2.INTER_AREA); R = P[Y0:Y1, X0:X1]
        cx, cy, ax, ay, ang = cc['face']                     # plate px
        fm = np.full((S, S), 255, np.uint8); cv2.ellipse(fm, (cx - X0, cy - Y0), (ax + 10, ay + 10), ang, 0, 360, 0, -1)
        k1, d1 = sift.detectAndCompute(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), None); k2, d2 = sift.detectAndCompute(cv2.cvtColor(R, cv2.COLOR_BGR2GRAY), fm)
        gg = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < .8 * b.distance]
        M, inl = cv2.estimateAffinePartial2D(np.float32([k1[a.queryIdx].pt for a in gg]), np.float32([k2[a.trainIdx].pt for a in gg]), ransacReprojThreshold=3, maxIters=20000)
        M = M.copy(); M[:, 2] += cc.get('shift', [0, 0])      # bindi kept at one spot across a set
        wp = cv2.warpAffine(im, M, (S, S), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        if cc.get('sharp_mouth'):                            # the x4 model smears thin lip lines: mouth and chin straight from the raw cell (Lanczos), lightly sharpened
            raw = cv2.resize(cv2.imread(src), (S, S), interpolation=cv2.INTER_LANCZOS4)
            w2 = cv2.warpAffine(raw, M, (S, S), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            w2 = np.clip(w2 + .7 * (w2 - cv2.GaussianBlur(w2, (0, 0), 2.2)), 0, 255)
            ex, ey, eax, eay, eg = cc['sharp_mouth']; q = np.zeros((S, S), np.float32); cv2.ellipse(q, (ex - X0, ey - Y0), (eax, eay), eg, 0, 360, 1, -1); q = cv2.GaussianBlur(q, (0, 0), 9)[..., None]
            wp = wp * (1 - q) + w2 * q
        m = np.zeros((S, S), np.float32); cv2.ellipse(m, (cx - X0, cy - Y0), (ax, ay), ang, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 14)
        if cc.get('fade_bottom'): m = m * np.clip((S - 3 - cc.get('cut', 0) - np.arange(S, dtype=np.float32)) / cc['fade_bottom'], 0, 1)[:, None]
        if cc.get('clip'):                                   # head area only: outside this polygon (rail, coil, sleeve) stays the plate's
            q = np.zeros((S, S), np.float32); cv2.fillPoly(q, [np.int32(cc['clip']) - [X0, Y0]], 1); m = m * cv2.GaussianBlur(q, (0, 0), 5)
        if cc.get('keep_sleeve'):                            # the plate's sleeve stays: never take the cell's sleeve (no smear at the chin)
            hv = cv2.cvtColor(np.clip(wp, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV)
            bl = ((hv[..., 0] > 90) & (hv[..., 0] < 135) & (hv[..., 1] > 35) & (hv[..., 2] > 110)).astype(np.uint8); bl[:int(.72 * S)] = 0   # bright blue only: her dark lip line is not sleeve
            nb, lb_, sb, _ = cv2.connectedComponentsWithStats(bl, 8); bl = np.isin(lb_, [j for j in range(1, nb) if sb[j, 4] > 1500]).astype(np.uint8)
            bl = cv2.morphologyEx(bl, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
            m = m * (1 - cv2.GaussianBlur(cv2.dilate(bl, np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 2))
        ring = (m > .02) & (m < .5); wp = np.clip(wp + (R[ring].astype(np.float32).mean(0) - wp[ring].mean(0)), 0, 255)
        out = P.copy(); out[Y0:Y1, X0:X1] = np.clip(R * (1 - m[..., None]) + wp * m[..., None] + .5, 0, 255).astype(np.uint8)
        if cc.get('clean'):                                  # the old open lip that lies below the sheet crop: painted back to chin skin
            a, b, e, f_ = cc['clean']; mm = np.zeros((PH, PW), np.uint8); mm[b:f_, a:e] = 255
            ip = cv2.GaussianBlur(cv2.inpaint(out, mm, 15, cv2.INPAINT_TELEA), (0, 0), 9).astype(np.float32)
            am = cv2.GaussianBlur(mm.astype(np.float32) / 255, (0, 0), 7)[..., None]
            out = np.clip(out * (1 - am) + ip * am + .5, 0, 255).astype(np.uint8)
        cv2.imwrite(os.path.join(UP, cc['name'] + '.png'), out); cv2.imwrite(os.path.join(EK, cc['name'] + '.png'), cv2.resize(out, (PW // 3, PH // 3), interpolation=cv2.INTER_AREA))
        d = np.abs(out.astype(int) - P).max(2) > 0; yy, xx = np.where(d)
        log[cc['name']] = dict(inliers=int(inl.sum()), scale=round(float(np.hypot(M[0, 0], M[1, 0])), 4), bbox=[int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())])
print(json.dumps(log)); p = os.path.join(T, 'faces-proof.json'); o = json.load(open(p)) if os.path.exists(p) else {}; o.update(log); json.dump(o, open(p, 'w'), indent=1)
