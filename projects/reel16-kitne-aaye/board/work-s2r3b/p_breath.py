"""P breath: P-slide-end with both shoulders and the shawl over them up ~1 % of the height (as r2's breath: Codex does
not move shoulders). Smooth upward expansion: weight 1 at the shoulder line, 0 at the table edge and 0 over the neck,
collar and face column, so head, neck, both hands, forearm, plate, book and table never move. Expansion only covers the
wall above the shoulders, never uncovers. Prints the changed pixels outside the shoulder zone (must be 0)."""
from lib import *
A = load('out/P-slide-end.png'); H, W = A.shape[:2]
L = 0.010 * H
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
YS, YT = 0.305 * H, 0.455 * H                     # shoulder line, table edge
wy = np.clip((YT - yy) / (YT - YS), 0, 1) * (yy >= YS - 2.5 * L)
wy = np.where(yy < YS, np.clip((yy - (YS - 2.5 * L)) / (2.5 * L), 0, 1), wy)
NX = 0.655 * W                                    # neck column (collar, chin)
gx = np.clip((np.abs(xx - NX) - 0.10 * W) / (0.12 * W), 0, 1)
w = cv2.GaussianBlur((wy * gx).astype(np.float32), (31, 31), 8)
w[yy > YT] = 0
mapy = (yy + L * w).astype(np.float32); mapx = xx.astype(np.float32)
out = cv2.remap(A, mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# the shawl: one connected piece of rose-brown / dark-brown border colour through the shoulders, holes filled
hsv = cv2.cvtColor(np.clip(A, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
sh = (((hsv[..., 0] < 14) | (hsv[..., 0] > 168)) & (hsv[..., 1] > 45) & (hsv[..., 2] > 45)).astype(np.uint8)
ink = (A.mean(axis=2) < 32).astype(np.uint8)
sh = cv2.morphologyEx(sh, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
sh = sh | (ink & cv2.dilate(sh, np.ones((9, 9), np.uint8)))   # its own outline only
sh[:int(YS - 3 * L)] = 0; sh[int(YT):] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(sh, 8)
seeds = {lab[int(0.36 * H), int(0.35 * W)], lab[int(0.36 * H), int(0.92 * W)]} - {0}
print('shawl seeds', seeds)
body = np.isin(lab, list(seeds)).astype(np.uint8)
body = solid(body, close=9, grow=0) if False else cv2.morphologyEx(body, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
bsrc = cv2.remap(body.astype(np.float32), mapx, mapy, cv2.INTER_LINEAR)   # where the moved picture shows the shawl
take = np.clip(np.maximum(bsrc, body.astype(np.float32)), 0, 1)
take = feather((take > 0.5).astype(np.uint8), 1)
out = A * (1 - take[..., None]) + out * take[..., None]
# the right forearm and hand (on the table, out of the shawl) and anything under y=YT stay exactly
keep = np.zeros((H, W), np.float32); keep[int(YT):, :] = 1
arm = cv2.imread('masks/P-slide-end.png', 0) / 255.0; arm[:int(0.40 * H)] = 0
keep = np.maximum(keep, (arm > 0.01).astype(np.float32))
out = A * keep[..., None] + out * (1 - keep[..., None])
save(out, 'out/P-breath.png')
ch = np.abs(out - A).max(axis=2) > 1
ys, xs = np.nonzero(ch); print('changed px', int(ch.sum()), 'rows', ys.min(), ys.max(), 'lift px', round(L, 1))
