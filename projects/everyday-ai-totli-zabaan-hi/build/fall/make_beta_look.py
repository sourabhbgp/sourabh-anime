"""Scene 1 C4 (2026-11-04, round 20b): Beta's look after the fall, from board/chatgpt/fall-fix/beta-09r-faces.png
(2x2 of one frame: 1 glares down at the box, a little angry; 2 looks toward her, lips closed; 3 mouth "aa"; 4 mouth "oo").
- cell 2 is the base plate (board/ekonte/S1-09q.png); cell 1 is warped onto cell 2's geometry (similarity on the room,
  RANSAC on SIFT, his body and her face excluded) and saved as board/ekonte/S1-09g.png, so the cut 09g -> 09q changes
  only what was redrawn;
- the mouth set for S1-09q (video-lip/mouths/S1-09q/, same format as the others: box.json [x, y, size] on the x3 plate,
  RGBA patches): closed = cell 2's own mouth, open = cell 3's, round = cell 4's (each aligned on his HEAD), slight =
  cell 4's small opening (a 55 % blend of cell 3 over cell 2 doubled the lip line).
Run from the repo root after the x3 upscales exist in build/up/ (S1-09q, and the helper upscales of cells 1, 3, 4):
  lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_beta_look.py
"""
import os, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE))
FF = os.path.join(PRJ, 'board/chatgpt/fall-fix'); EK = os.path.join(PRJ, 'board/ekonte'); UP = os.path.join(PRJ, 'build/up')
TMP = os.path.join(HERE, 'beta'); os.makedirs(TMP, exist_ok=True)
LIP = os.path.join(PRJ, 'video-lip/mouths/S1-09q'); os.makedirs(LIP, exist_ok=True)
g = cv2.imread(os.path.join(FF, 'beta-09r-faces.png'))
XS = [(0, 467), (475, 942)]; YS = [(0, 830), (839, 1669)]
cells = [g[y0:y1, x0:x1] for y0, y1 in YS for x0, x1 in XS]
H, W = cells[1].shape[:2]
HEAD = (0.48, 0.10, 0.72, 0.30)          # his head, cell fractions (for the mouth alignment)
BODY = (0.40, 0.08, 0.92, 0.90)          # his whole figure (excluded from the room alignment)
HERFACE = (0.0, 0.42, 0.30, 0.66)
sift = cv2.SIFT_create(8000)

def box_mask(h, w, boxes, inside):
    m = np.full((h, w), 0 if inside else 255, np.uint8)
    for x0, y0, x1, y1 in boxes:
        m[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 255 if inside else 0
    return m

def fit(src, ref, mask_ref, up=2.0):
    a = cv2.resize(src, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
    b = cv2.resize(ref, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
    mb = cv2.resize(mask_ref, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_NEAREST)
    ka, da = sift.detectAndCompute(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), None)
    kb, db = sift.detectAndCompute(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), mb)
    m = cv2.BFMatcher().knnMatch(da, db, k=2)
    gg = [x for x, y in m if x.distance < 0.75 * y.distance]
    S = np.float32([ka[x.queryIdx].pt for x in gg]) / up; D = np.float32([kb[x.trainIdx].pt for x in gg]) / up
    M, inl = cv2.estimateAffinePartial2D(S, D, ransacReprojThreshold=1.5, maxIters=10000)
    return M, int(inl.sum())

log = {}
base = cells[1]
cv2.imwrite(os.path.join(EK, 'S1-09q.png'), base)
room = box_mask(H, W, [BODY, HERFACE], inside=False)
M1, n1 = fit(cells[0], base, room)
c1 = cv2.warpAffine(cells[0], M1, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite(os.path.join(EK, 'S1-09g.png'), c1)
log['09g'] = dict(inliers=n1, scale=round(float(np.hypot(M1[0, 0], M1[1, 0])), 4), shift=M1[:, 2].round(2).tolist())
# helper x3 upscales of cells 3 and 4 (as the plates), aligned on his head to the x3 plate of cell 2
for i, nm in ((2, 'c3'), (3, 'c4')):
    cv2.imwrite(os.path.join(TMP, f'{nm}.png'), cells[i])
for nm in ('c3', 'c4'):
    if not os.path.exists(os.path.join(TMP, f'{nm}-x3.png')):
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', os.path.join(TMP, f'{nm}.png'), '-o', os.path.join(TMP, f'{nm}-x3.png'),
                        '-m', 'models', '-n', 'realesr-animevideov3-x3', '-s', '3'],
                       cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
P = cv2.imread(os.path.join(UP, 'S1-09q.png')); u = P.shape[1] / W
head = box_mask(P.shape[0], P.shape[1], [HEAD], inside=True)
# the mouth box on the x3 plate: found on cell 2 (his mouth at about x 0.615, y 0.225 of the cell)
MX, MY = 0.6331, 0.2549          # measured on the x3 plate: mouth centre (887, 640)
S = int(round(0.075 * W * u))                      # patch side on the x3 plate (about the lower face)
bx, by = int(round(MX * W * u - S / 2)), int(round(MY * H * u - S / 2))
yy, xx = np.mgrid[0:S, 0:S]
ell = (((xx - S / 2) / (S * 0.42)) ** 2 + ((yy - S * 0.55) / (S * 0.30)) ** 2)
alpha = np.clip((1.0 - ell) / 0.35, 0, 1).astype(np.float32)          # feathered ellipse around the mouth
def patch(img, a=1.0):
    crop = img[by:by + S, bx:bx + S].astype(np.float32)
    return np.dstack([crop, alpha * 255 * a]).astype(np.uint8)
mouths = {'closed': patch(P)}
# cells 3 and 4 hold the head a little lower: place each mouth by a translation search that matches the face AROUND the
# mouth (nose, cheeks, chin line; the mouth itself masked out) to the plate's
ring = np.zeros((P.shape[0], P.shape[1]), np.float32)
R2 = S
ring[by - R2 // 2:by + S + R2 // 2, bx - R2 // 2:bx + S + R2 // 2] = 1
yy2, xx2 = np.mgrid[0:P.shape[0], 0:P.shape[1]]
inner = (((xx2 - (bx + S / 2)) / (S * 0.45)) ** 2 + ((yy2 - (by + S * 0.55)) / (S * 0.34)) ** 2) < 1
ring[inner] = 0
def edges(im):
    gr = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.5)
    return np.hypot(cv2.Sobel(gr, cv2.CV_32F, 1, 0), cv2.Sobel(gr, cv2.CV_32F, 0, 1))
EP = edges(P)
for nm, state in (('c3', 'open'), ('c4', 'round')):
    src = cv2.imread(os.path.join(TMP, f'{nm}-x3.png'))
    ES = edges(src); best = None
    y0, y1, x0, x1 = by - S, by + 2 * S, bx - S, bx + 2 * S          # search window (the ring lies inside it)
    tgt = EP[y0:y1, x0:x1]; rg = ring[y0:y1, x0:x1]
    for dy in range(-45, 46, 1):
        for dx in range(-45, 46, 1):
            sh = ES[y0 - dy:y1 - dy, x0 - dx:x1 - dx]      # the source moved by (dx, dy)
            e = float((np.abs(sh - tgt) * rg).sum())
            if best is None or e < best[0]:
                best = (e, dx, dy)
    e, dx, dy = best
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    al = cv2.warpAffine(src, M, (P.shape[1], P.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    log[state] = dict(shift_x3_px=[dx, dy], ring_err=round(e / ring.sum(), 2))
    mouths[state] = patch(al)
    if state == 'open':
        op = al
# slight: a 55 % blend of cell 3's mouth over the plate's showed a doubled lip line at full size (first try), so slight
# uses cell 4's small "oo" opening: three drawn mouths (closed, small, open), no blend
mouths['slight'] = mouths['round'].copy()
for k, v in mouths.items():
    cv2.imwrite(os.path.join(LIP, f'{k}.png'), v)
json.dump(dict(panel='S1-09q.png', box=[bx, by, S], names=list(mouths), log=log), open(os.path.join(LIP, 'box.json'), 'w'), indent=1, default=float)
# check: the plate's face with each mouth composited, at full size
face = P[by - S:by + S, bx - S // 2:bx + S + S // 2]
row = []
for k in ('closed', 'slight', 'open', 'round'):
    c = P.copy().astype(np.float32); pt = mouths[k].astype(np.float32); a = pt[..., 3:] / 255
    c[by:by + S, bx:bx + S] = c[by:by + S, bx:bx + S] * (1 - a) + pt[..., :3] * a
    row.append(c[by - S:by + S, bx - S // 2:bx + S + S // 2].astype(np.uint8))
cv2.imwrite(os.path.join(LIP, 'check.png'), np.hstack(row))
print(json.dumps(log, default=float), 'box', bx, by, S)
