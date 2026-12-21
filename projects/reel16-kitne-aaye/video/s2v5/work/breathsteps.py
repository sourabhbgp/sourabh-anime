"""Builder copy of the art agent's breath.py (board/work-s2v5-r2), only to make in-betweens of the SAME lift:
LIFT x FRAC for FRAC in argv; reads push3-clean from the art folder; writes only video/s2v5/work/clean-r2/breath-<frac>.png.
Masks are not written. Original docstring follows.
B10 breath: push3-clean (builder's 2x, 1882x3342) with his shoulders and shawl up about 1 % of the frame height.
Codex edits did not move the shoulders at all (h-breath-a/b: 0 px measured), so the lift is made here, on the 2x still:
- body = the boy's silhouette (shawl, shirt, neck, upper arms): everything in the box not reachable from its top/sides
  without crossing the ink outline; the head (hair, face, down to the chin) is held exactly as push3-clean.
- a smooth expansion about a point at the table edge below his chest: weight 1 at the shoulder line, falling to 0 at the
  shawl's bottom edge, so hands, forearms, table, plate and book never move. Expansion only covers background, never
  uncovers it (checked: exposed pixels printed and must be 0).
- outside the body the picture is push3-clean byte for byte (printed).
Run: .venv-parler/bin/python breath.py
"""
import numpy as np, cv2, sys, os
from PIL import Image
FRAC = float(sys.argv[1]); OUTP = f'video/s2v5/work/clean-r2/breath-{FRAC:.3f}.png'
assert not os.path.exists(OUTP), 'never overwrite: ' + OUTP

A = np.asarray(Image.open('board/work-s2v5-r2/push3-clean.png').convert('RGB')).astype(np.float32)
H, W = A.shape[:2]
LIFT = 0.01 * H * FRAC                     # 33.4 px at the shoulder line
X0, Y0, X1, Y1 = 560, 1000, 1600, 1960          # silhouette box (2x)
SH, BOT = 1500, 1900                # shoulder line, shawl bottom (weight 1 -> 0)
CHIN = 1478                         # head (held) is the silhouette above this line
C = np.array([1040.0, 1960.0])      # expansion centre, table edge below his chest
S = LIFT / (C[1] - SH)              # scale step so the shoulder line rises LIFT

# silhouette by ink flood
c = A[Y0:Y1, X0:X1]
ink = c.mean(axis=2) < 70
n, lab = cv2.connectedComponents((~ink).astype(np.uint8), connectivity=4)
hh, ww = lab.shape
seeds = set(lab[0, :].tolist()) | set(lab[:hh - 120, 0].tolist()) | set(lab[:hh - 120, -1].tolist())
# closed background regions the border flood cannot reach (2x points): door frame strip, door, sofa arm, sofa seat
for (sx, sy) in [(790, 1300), (790, 1500), (930, 1040), (1390, 1700), (1450, 1880), (1500, 1650), (1360, 1620)]:
    l = lab[sy - Y0, sx - X0]
    print('seed', (sx, sy), 'label', int(l))
    seeds.add(int(l))
seeds.discard(0)
bg = cv2.dilate(np.isin(lab, list(seeds)).astype(np.uint8), np.ones((7, 7), np.uint8))
body = (1 - bg).astype(np.uint8)
body = cv2.morphologyEx(body, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
n2, l2, st, _ = cv2.connectedComponentsWithStats(body, 8)
body = (l2 == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
nh, lh, sh_, _ = cv2.connectedComponentsWithStats((1 - body).astype(np.uint8), 4)
for i in range(1, nh):
    x, y, w_, h_ = sh_[i, :4]
    if x > 0 and y > 0 and x + w_ < ww and y + h_ < hh:
        body[lh == i] = 1                                  # a hole inside the body
M = np.zeros((H, W), np.uint8); M[Y0:Y1, X0:X1] = body
# the door between the hair and his left shoulder is closed in by ink: flood it from a door seed and take it out
img8 = np.clip(A, 0, 255).astype(np.uint8).copy(); fm = np.zeros((H + 2, W + 2), np.uint8)
for seed in [(880, 1460), (779, 1568)]:          # the door, and the door-frame wedge below his left shoulder
    cv2.floodFill(img8, fm, seed, (0, 0, 0), (14, 14, 14), (14, 14, 14), 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
door = cv2.dilate(fm[1:-1, 1:-1], np.ones((5, 5), np.uint8)) > 0
print('door px removed', int((door & (M > 0)).sum()))
M[door] = 0
inkfull = np.clip(A, 0, 255).mean(axis=2) < 95
doorz = door
grow = (cv2.dilate(M, np.ones((11, 11), np.uint8)) > 0) & inkfull & ~doorz
grow[:, :X0] = False
M = ((M > 0) | grow).astype(np.uint8)                       # the shawl's own outline moves with it

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
S = np.float32(S); C = C.astype(np.float32)
def wgt(y):
    return np.clip((BOT - y) / np.float32(BOT - SH), 0, 1).astype(np.float32)
def disp(x, y):
    w = wgt(y) * S
    return w * (x - C[0]), w * (y - C[1])
# inverse map by fixed-point iteration: q = p + d(p)  ->  p = q - d(p)
px, py = xx.copy(), yy.copy()
for _ in range(6):
    dx, dy = disp(px, py); px, py = (xx - dx).astype(np.float32), (yy - dy).astype(np.float32)
src_body = cv2.remap(M.astype(np.float32), px, py, cv2.INTER_LINEAR) > 0.5
fm2 = np.zeros((H + 2, W + 2), np.uint8); img9 = np.clip(A, 0, 255).astype(np.uint8).copy()
cv2.floodFill(img9, fm2, (1000, 1450), (0, 0, 0), (22, 22, 22), (22, 22, 22), 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
face = cv2.dilate(fm2[1:-1, 1:-1], np.ones((13, 13), np.uint8)) > 0
print('face px', int(face.sum()), 'face y range', np.nonzero(face)[0].min(), np.nonzero(face)[0].max())
head = ((M > 0) & (yy < 1462)) | face
moving = src_body & ~(cv2.remap(head.astype(np.float32), px, py, cv2.INTER_LINEAR) > 0.5)
warped = cv2.remap(A, px, py, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
m = moving.astype(np.float32)
m = cv2.GaussianBlur(m, (3, 3), 0.7) * (cv2.dilate(moving.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
m[head] = 0                                         # the head is held: never covered
out = A * (1 - m[..., None]) + warped * m[..., None]
exposed = (M > 0) & ~head & ~moving & (yy < BOT)    # old body pixels the moved body no longer covers
if exposed.any():                                    # a few px between jaw and shawl: inpaint from their neighbours
    ex = cv2.dilate(exposed.astype(np.uint8), np.ones((3, 3), np.uint8))
    out = cv2.inpaint(np.clip(out, 0, 255).astype(np.uint8), ex, 3, cv2.INPAINT_TELEA).astype(np.float32)
    m = np.maximum(m, ex.astype(np.float32))
# the foot of the door-frame line rides up with the shawl edge as a short dark tick above it: give that spot back to the room
R = (slice(1540, 1563), slice(750, 759))
tick = (out[R].mean(axis=2) < 70) & (A[R].mean(axis=2) >= 70)
out[R][tick] = A[R][tick]; print('tick px restored', int(tick.sum()))
print('lift px', round(LIFT, 1), 'scale step', round(S, 4), 'exposed px', int(exposed.sum()))
print('outside body+move max diff', float(np.abs(out - A).max(axis=2)[(m == 0)].max()))
cv2.imwrite(OUTP, cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
