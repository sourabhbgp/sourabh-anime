from lib import *
D = load('E3-master-d.png'); E = load('E3-master-e.png')
BOX = [0.02, 0.62, 0.43, 0.78]          # the big plate and its surround
Ea, warp = align(D, E, [BOX])
print('warp', np.round(warp, 4).tolist())
# plate = where d differs from the bare-table edit, inside the box, minus the small new plate's area
m = diffmask(D, Ea, BOX, thr=26)
m = solid(m, close=21, grow=1)
x0, y0, x1, y1 = px(D, BOX)
ys, xs = np.nonzero(m); print('plate bbox', xs.min(), ys.min(), xs.max(), ys.max())
cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
H, W = D.shape[:2]
# the bare table: d outside the plate, the edit's table inside the old plate (where the edit's small plate is, use d's own far table... check)
table = paste(D, Ea, feather(cv2.dilate(m, np.ones((9, 9), np.uint8)), 3))
S = 0.72
pl, pm = affine_layer(D, feather(m, 1), S, (cx, cy), (0.23 * W, 0.715 * H))
out = paste(table, pl, pm)
save(table, 'E3-table-noplate.png'); save(out, 'E3-master-f.png'); save(pm * 255, 'masks-E3-plate.png')
ys, xs = np.nonzero(pm > 0.5); print('new plate px', xs.min(), ys.min(), xs.max(), ys.max(), 'width %', round((xs.max() - xs.min()) / W * 100, 1), 'centre', round((xs.min() + xs.max()) / 2 / W * 100, 1), round((ys.min() + ys.max()) / 2 / H * 100, 1))
