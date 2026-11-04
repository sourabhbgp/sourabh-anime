"""S1-03bL eyes: board/chatgpt/s1-fix/S1-03bL-eyes.png (in-place edit of the head crop x 640..1120, y 420..900) aligned on the head and pasted through two eye ellipses only.
Run after make_03bL.py. Keeps the pre-edit frame as build/fall/pats/S1-03bL-up-v1.png. Mouth set unchanged."""
import os, shutil, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 'pats')
f = os.path.join(PRJ, 'build/up/S1-03bL.png'); v1 = os.path.join(T, 'S1-03bL-up-v1.png')
if not os.path.exists(v1): shutil.copy(f, v1)
P = cv2.imread(v1); X0, Y0, S = 640, 420, 480
up = os.path.join(T, 'S1-03bL-eyes-x4.png')
if not os.path.exists(up):
    subprocess.run(['./realesrgan-ncnn-vulkan', '-i', os.path.join(PRJ, 'board/chatgpt/s1-fix/S1-03bL-eyes.png'), '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
im = cv2.resize(cv2.imread(up), (S * 2, S * 2), interpolation=cv2.INTER_AREA); R = P[Y0:Y0 + S, X0:X0 + S]; R2 = cv2.resize(R, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
E = [((812 - X0, 662 - Y0), (46, 28), -14), ((875 - X0, 640 - Y0), (50, 28), -14)]
m = np.zeros((S, S), np.float32)
for c, a, g in E: cv2.ellipse(m, c, a, g, 0, 360, 1, -1)
fm = cv2.resize(((cv2.dilate(m, np.ones((15, 15), np.uint8)) == 0) * 255).astype(np.uint8), (S * 2, S * 2))
sf = cv2.SIFT_create(6000); k1, d1 = sf.detectAndCompute(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), None); k2, d2 = sf.detectAndCompute(cv2.cvtColor(R2, cv2.COLOR_BGR2GRAY), fm)
g = [p for p, q in cv2.BFMatcher().knnMatch(d1, d2, k=2) if p.distance < .8 * q.distance]
M, inl = cv2.estimateAffinePartial2D(np.float32([k1[p.queryIdx].pt for p in g]), np.float32([k2[p.trainIdx].pt for p in g]), ransacReprojThreshold=3, maxIters=20000)
M = M / 2.0; M[:, :2] = M[:, :2]
wp = cv2.warpAffine(im, np.float64([[M[0, 0], M[0, 1], M[0, 2]], [M[1, 0], M[1, 1], M[1, 2]]]), (S, S), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
ring = (cv2.dilate(m, np.ones((15, 15), np.uint8)) > 0) & (m == 0); wp = np.clip(wp + (R[ring].astype(np.float32).mean(0) - wp[ring].mean(0)), 0, 255)
a = cv2.GaussianBlur(m, (0, 0), 4)[..., None]
o = P.copy(); o[Y0:Y0 + S, X0:X0 + S] = np.clip(R * (1 - a) + wp * a + .5, 0, 255).astype(np.uint8)
cv2.imwrite(f, o); cv2.imwrite(os.path.join(PRJ, 'board/ekonte/S1-03bL.png'), cv2.resize(o, (466, 832), interpolation=cv2.INTER_AREA))
d = np.abs(o.astype(int) - P).max(2) > 0; y, x = np.where(d); print(int(inl.sum()), round(float(np.hypot(M[0, 0], M[1, 0])) * 2, 4), 'bbox', x.min(), y.min(), x.max(), y.max())
