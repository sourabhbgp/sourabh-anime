"""S1-11d: S1-11c with him removed. board/chatgpt/s1-fix/S1-11d-raw.png upscaled x4, aligned to the 11c x3 plate on everything but his area, pasted only inside his area (feathered).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_11d.py"""
import os, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 'pats')
P = cv2.imread(os.path.join(PRJ, 'build/up/S1-11c.png')); PH, PW = P.shape[:2]
src = os.path.join(PRJ, 'board/chatgpt/s1-fix/S1-11d-raw.png'); up = os.path.join(T, 'S1-11d-x4.png')
if not os.path.exists(up):
    subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
im = cv2.resize(cv2.imread(up), (PW, int(round(PW * 1674 / 940))), interpolation=cv2.INTER_AREA)
Z = np.int32([[1000, 570], [1262, 570], [1262, 955], [1365, 955], [1365, 1110], [1262, 1110], [1262, 1755], [990, 1755], [990, 1110], [912, 1110], [912, 760], [1000, 740]])
sift = cv2.SIFT_create(12000); k = .5
a = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); b = cv2.resize(P, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
fm = np.full(b.shape[:2], 255, np.uint8); cv2.fillPoly(fm, [(Z * k).astype(np.int32)], 0)
k1, d1 = sift.detectAndCompute(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), None); k2, d2 = sift.detectAndCompute(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), fm)
g = [p for p, q in cv2.BFMatcher().knnMatch(d1, d2, k=2) if p.distance < .75 * q.distance]
M, inl = cv2.estimateAffinePartial2D(np.float32([k1[p.queryIdx].pt for p in g]), np.float32([k2[p.trainIdx].pt for p in g]), ransacReprojThreshold=2.5, maxIters=20000); M = M.copy(); M[:, 2] /= k
wp = cv2.warpAffine(im, M, (PW, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
m = np.zeros((PH, PW), np.float32); cv2.fillPoly(m, [Z], 1); m = cv2.GaussianBlur(m, (0, 0), 6)[..., None]
out = np.clip(P * (1 - m) + wp * m + .5, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(PRJ, 'build/up/S1-11d.png'), out); cv2.imwrite(os.path.join(PRJ, 'board/ekonte/S1-11d.png'), cv2.resize(out, (467, 832), interpolation=cv2.INTER_AREA))
d = np.abs(out.astype(int) - P).max(2) > 0; y, x = np.where(d); print(int(inl.sum()), np.hypot(M[0, 0], M[1, 0]).round(4), 'bbox', x.min(), y.min(), x.max(), y.max(), 'pct', round(100 * d.mean(), 2))
