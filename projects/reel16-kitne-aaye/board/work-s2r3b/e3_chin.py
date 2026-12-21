"""E3 chin: Papa's head (hair, face, glasses, neck top) from the aligned chin drawing on the master; body locked."""
from lib import *
B = load('E3-master-f.png'); H, W = B.shape[:2]
HEAD = [0.07, 0.03, 0.31, 0.21]
C, w = align(B, load('E3-papa-chin.png'), [HEAD]); print('chin warp', np.round(w, 4).tolist())
m = diffmask(B, C, HEAD, thr=30)
top = np.zeros((H, W), np.uint8); top[:148, :] = 1
m = solid(m * (1 - top), close=21, grow=4) * (1 - top)
mf = feather(m, 2)
out = paste(B, C, mf); save(out, 'E3-chin-comp.png'); cv2.imwrite('masks-E3-chin.png', (mf * 255).astype(np.uint8))
ys, xs = np.nonzero(m); print('head matte bbox', xs.min(), ys.min(), xs.max(), ys.max(), 'outside', outside_diff(out, B, mf))
