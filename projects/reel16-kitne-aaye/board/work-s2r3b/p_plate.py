"""P: the plate as a layer. base = P-master-d (contact). P-noplate registered gives the bare table. The plate (with its
food, unchanged pixels) slides a hand's width toward us: mid (-3 %, +3.5 %, x1.02), end (-6 %, +7 %, x1.04).
Writes P-plate-mid.png / P-plate-end.png (bare table + moved plate, old hand still there: Codex then redraws only the
hand and forearm at the new rim), layers/P-table.png, layers/P-plate.png."""
from lib import *
B = load('P-master-d.png'); H, W = B.shape[:2]
BOX = [0.08, 0.50, 0.55, 0.73]
N, w = align(B, load('P-noplate.png'), [BOX]); print('warp', np.round(w, 4).tolist())
m = diffmask(B, N, BOX, thr=30)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
m = solid(m, close=7, grow=1)          # the hand is the same in both drawings: it stays out of the matte
ys, xs = np.nonzero(m); bb = (xs.min(), ys.min(), xs.max(), ys.max()); print('plate bbox', bb, 'w%', round((bb[2]-bb[0])/W*100,1))
cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2; print('centre %', round(cx/W*100,1), round(cy/H*100,1))
mf = feather(m, 1)
table = paste(B, N, feather(cv2.dilate(m, np.ones((7, 7), np.uint8)), 2))    # bare table where the plate was, the hand kept
save(table, 'layers/P-table.png'); rgba(B, mf, 'layers/P-plate.png')
for name, dx, dy, s in [('mid', -0.03, 0.035, 1.02), ('end', -0.06, 0.07, 1.04)]:
    pl, pm = affine_layer(B, mf, s, (cx, cy), (cx + dx * W, cy + dy * H))
    save(paste(table, pl, pm), f'P-plate-{name}.png'); cv2.imwrite(f'masks/P-plate-{name}.png', (pm * 255).astype(np.uint8))
    print(name, 'centre %', round((cx + dx * W) / W * 100, 1), round((cy + dy * H) / H * 100, 1))
