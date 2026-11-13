"""S1-29-B round 6b eyes (F4 row 1): the head tip f74 to f83 keeps the eyes LEVEL on the lane (card).
The base drawing's level eyes (lids + irises, under the brows) are fitted onto each tipped head (t1, t2) by a similarity
transform (scale + turn + shift, RANSAC on SIFT outside the eye band: hair, bindi, nose, ear, jaw) and pasted through one
feathered eye mask. Brows, head, hair, body stay the tipped drawing. Writes assets/amma-t1e.png, amma-t2e.png and
chk/r6f-eyes.png (base | t1 | t1e | t2 | t2e, head crop 4x).
Run from the project root: python3 prod/cuts/S1-29-B/r6f.py"""
import os
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
A = 'prod/cuts/S1-29-B/assets/'; C = 'prod/cuts/S1-29-B/chk/'
HB = (0, 30, 180, 200)            # head box in asset px (face, hair, ear)
K = 4                             # work at 4x
EYE = [(66, 100), (100, 96), (112, 103), (130, 101), (150, 101), (155, 108), (148, 120), (112, 117), (98, 121), (66, 118)]  # base asset px, under the brows
def load(n):
    a = np.asarray(Image.open(A + 'amma-%s.png' % n).convert('RGBA'), np.float32); return a
def up(a): return cv2.resize(a, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
def gray(a):
    rgb = a[..., :3] * (a[..., 3:] / 255) + 255 * (1 - a[..., 3:] / 255)
    return cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
base = load('base'); x0, y0, x1, y1 = HB
bH = up(base[y0:y1, x0:x1])
em = Image.new('L', (base.shape[1] * K, base.shape[0] * K), 0)
ImageDraw.Draw(em).polygon([(x * K, y * K) for x, y in EYE], fill=255)
emask = ndi.gaussian_filter(np.asarray(em, np.float32) / 255, 2.0 * K)[y0 * K:y1 * K, x0 * K:x1 * K]
excl = ndi.binary_dilation(emask > 0.02, iterations=6 * K)
sift = cv2.SIFT_create(4000)
kb, db = sift.detectAndCompute(gray(bH), None)
out = {}
for n in ('t1', 't2'):
    t = load(n); tH = up(t[y0:y1, x0:x1])
    kt, dt = sift.detectAndCompute(gray(tH), None)
    m = cv2.BFMatcher().knnMatch(db, dt, k=2); good = [a for a, b in m if a.distance < 0.75 * b.distance]
    pb = np.float32([kb[a.queryIdx].pt for a in good]); pt = np.float32([kt[a.trainIdx].pt for a in good])
    keep = ~excl[np.clip(pb[:, 1].astype(int), 0, excl.shape[0] - 1), np.clip(pb[:, 0].astype(int), 0, excl.shape[1] - 1)]
    M, inl = cv2.estimateAffinePartial2D(pb[keep], pt[keep], method=cv2.RANSAC, ransacReprojThreshold=3 * K / 2)
    inl = inl.ravel().astype(bool); r = np.linalg.norm(pb[keep][inl] @ M[:, :2].T + M[:, 2] - pt[keep][inl], axis=1)
    s = np.hypot(M[0, 0], M[1, 0]); ang = np.degrees(np.arctan2(M[1, 0], M[0, 0]))
    print('%s: scale %.3f turn %.1f deg shift %.1f,%.1f (asset px) inliers %d/%d resid %.2f asset px' % (
        n, s, ang, M[0, 2] / K, M[1, 2] / K, inl.sum(), keep.sum(), r.mean() / K))
    h, w = tH.shape[:2]
    wb = cv2.warpAffine(bH, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    wm = cv2.warpAffine(emask, M, (w, h), flags=cv2.INTER_LINEAR)[..., None]
    # tone: match the pasted eyes to the tipped head on a ring just outside the mask (low frequency, small)
    ring = (wm[..., 0] > 0.02) & (wm[..., 0] < 0.35)
    for c in range(3): wb[..., c] += (tH[..., c][ring].mean() - wb[..., c][ring].mean())
    comp = tH.copy(); comp[..., :3] = wb[..., :3] * wm + tH[..., :3] * (1 - wm)
    small = cv2.resize(comp, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    ws = cv2.resize(wm[..., 0], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None]
    o = t.copy(); o[y0:y1, x0:x1, :3] = small[..., :3] * ws + t[y0:y1, x0:x1, :3] * (1 - ws)   # alpha untouched
    Image.fromarray(np.clip(o, 0, 255).astype(np.uint8), 'RGBA').save(A + 'amma-%se.png' % n); out[n] = (t, o)
    d = np.abs(o - t).max(2); ys, xs = np.where(d > 2)
    print('   changed px box (asset px): x %d..%d y %d..%d' % (xs.min(), xs.max(), ys.min(), ys.max()))
os.makedirs(C, exist_ok=True)
def show(a):
    bg = np.full(a.shape[:3], 255, np.float32); bg = a[..., :3] * (a[..., 3:] / 255) + bg[..., :3] * (1 - a[..., 3:] / 255)
    return Image.fromarray(np.clip(bg[10:170, 20:180], 0, 255).astype(np.uint8)).resize((640, 640), Image.LANCZOS)
row = [base, out['t1'][0], out['t1'][1], out['t2'][0], out['t2'][1]]
S = Image.new('RGB', (640 * 5, 640), 'white')
for i, a in enumerate(row): S.paste(show(a), (640 * i, 0))
S.save(C + 'r6f-eyes.png'); print('ok')
