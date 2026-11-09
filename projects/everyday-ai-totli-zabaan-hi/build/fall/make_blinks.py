"""Blinks for S1-08a and S1-13a from board/chatgpt/pats-s1/B1-blinks.png (2x2: rows 08a, 13a; cols half, closed). Each cell is upscaled x4, aligned
to the plate crop (similarity on the unchanged face), skin matched in a ring, and only the two eye ellipses kept.
Writes video-lip/blinks/<panel>/{half,closed}.png (RGBA, crop size), rest.png (crop), box.json (box = [x, y, size] on build/up/<panel>.png, same
format as video-lip/mouths), check.png."""
import os, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); TMP = os.path.join(HERE, 'pats')
g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/pats-s1/B1-blinks.png')); w = g.min(2) > 235
def runs(fr, L):
    idx = np.where(fr < .93)[0]; out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - out[-1][1] <= 2: out[-1][1] = i
        else: out.append([i, i])
    return [r for r in out if r[1] - r[0] > L / 10]
XS = runs(w.mean(0), g.shape[1]); YS = runs(w.mean(1), g.shape[0]); print(XS, YS)
SETS = {'S1-08a': ((210, 1050, 360), [((74, 186), (58, 36), -14), ((190, 155), (46, 36), -12)]),
        'S1-13a': ((810, 540, 360), [((110, 213), (58, 48), -18), ((253, 163), (48, 44), -22)])}
sift = cv2.SIFT_create(6000)
for r, (p, ((x, y, S), eyes)) in enumerate(SETS.items()):
    P = cv2.imread(os.path.join(PRJ, 'build/up', p + '.png'))[y:y + S, x:x + S]
    d = os.path.join(PRJ, 'video-lip/blinks', p); os.makedirs(d, exist_ok=True)
    m = np.zeros((S, S), np.float32)
    for c, a, ang in eyes: cv2.ellipse(m, c, a, ang, 0, 360, 1, -1)
    fm = (cv2.dilate(m, np.ones((15, 15), np.uint8)) == 0).astype(np.uint8) * 255
    k2, d2 = sift.detectAndCompute(cv2.cvtColor(cv2.resize(P, None, fx=2, fy=2), cv2.COLOR_BGR2GRAY), cv2.resize(fm, None, fx=2, fy=2))
    strip = [P]
    for cidx, name in enumerate(('half', 'closed')):
        a, b = YS[r]; c, e = XS[cidx]; src = os.path.join(TMP, f'B1-{p}-{name}.png'); up = src[:-4] + '-x4.png'
        cv2.imwrite(src, g[a + 2:b - 1, c + 2:e - 1])
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
        im = cv2.resize(cv2.imread(up), (2 * S, 2 * S), interpolation=cv2.INTER_AREA)
        k1, d1 = sift.detectAndCompute(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), None)
        mt = cv2.BFMatcher().knnMatch(d1, d2, k=2); gg = [q for q, t in mt if q.distance < .8 * t.distance]
        M, inl = cv2.estimateAffinePartial2D(np.float32([k1[q.queryIdx].pt for q in gg]), np.float32([k2[q.trainIdx].pt for q in gg]), ransacReprojThreshold=3, maxIters=20000)
        M = M / 2.0; M[:, :2] = M[:, :2]; A = M.copy(); A[:, :2] = M[:, :2] * 1.0
        wp = cv2.warpAffine(im, np.float64([[A[0, 0] * 1, A[0, 1], A[0, 2]], [A[1, 0], A[1, 1] * 1, A[1, 2]]]), (S, S), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        ring = (cv2.dilate(m, np.ones((21, 21), np.uint8)) > 0) & (m == 0)
        wp = np.clip(wp + (P[ring].astype(np.float32).mean(0) - wp[ring].mean(0)), 0, 255)
        al = cv2.GaussianBlur(m, (0, 0), 4)
        rgba = np.dstack([wp, al * 255]).astype(np.uint8)
        cv2.imwrite(os.path.join(d, name + '.png'), rgba)
        strip.append((P * (1 - al[..., None]) + wp * al[..., None]).astype(np.uint8))
        print(p, name, int(inl.sum()), round(float(np.hypot(M[0, 0], M[1, 0])), 3))
    cv2.imwrite(os.path.join(d, 'rest.png'), P); cv2.imwrite(os.path.join(d, 'check.png'), np.hstack(strip))
    json.dump(dict(panel=p + '.png', box=[x, y, S], states=['rest', 'half', 'closed', 'half', 'rest']), open(os.path.join(d, 'box.json'), 'w'), indent=1)
