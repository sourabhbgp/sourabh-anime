"""R1 E3 clean room + 30 % plate. room = the raw no-Papa drawing registered to E3-master-d, taken WHOLE left of a seam
(x 53 % above the hair, x 42 % through hair/shawl), so no Papa-shaped matte exists any more = no ghost."""
import sys; sys.path.insert(0, '.')
from lib import *
D = load('E3-master-d.png'); E = load('E3-master-e.png'); old = load('E3-master-f.png'); H, W = D.shape[:2]
N, w = align(old, load('E3-nopapa.png'), [[0, 0, 0.47, 0.62]])
print('N vs old on the boy (x 42-53, y 20-60): median/95pct', np.percentile(np.abs(N - old).max(axis=2)[int(.2*H):int(.6*H), int(.42*W):int(.53*W)], [50, 95]))
m = np.zeros((H, W), np.uint8); m[:int(.155*H), :int(.53*W)] = 1; m[:int(.612*H), :int(.42*W)] = 1
mf = feather(m, 6)
# plate 30 %
BOX = [0.02, 0.62, 0.43, 0.78]
Ea, _ = align(D, E, [BOX]); pm = solid(diffmask(D, Ea, BOX, thr=26), close=21, grow=1)
ys, xs = np.nonzero(pm); cx, cy = (xs.min()+xs.max())/2, (ys.min()+ys.max())/2
S = 0.30 * W / (xs.max() - xs.min())
pl, plm = affine_layer(D, feather(pm, 1), S, (cx, cy), (0.235 * W, 0.715 * H))
table = paste(old, Ea, box_mask(D.shape, [BOX], 10))      # still has the edit's tiny plate: covered below
base = paste(paste(table, N, mf), pl, plm)
np.save('r1/masks/E3-room.npy', np.maximum.reduce([mf, plm, box_mask(D.shape, [BOX], 10)])); save(base, 'r1/E3-empty.png'); rgba(D * 0 + pl, plm, 'r1/layers/E3-plate.png')
ys, xs = np.nonzero(plm > .5); print('scale', round(S, 3), 'plate %', xs.min()/W*100, xs.max()/W*100, ys.min()/H*100, ys.max()/H*100)
