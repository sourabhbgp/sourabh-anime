"""S1-09 LAP: thumb stroke states. T1, T2, T3 are single in-place edits of a tight crop of the LAP-N master
(1x box 540,480..1040,761). Each is registered WHOLE (scale + shift) on the plate crop, tone matched, and pasted through
ONE fixed feathered mask (the thumb and the skin it slides over). Everything outside the mask is the plate."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T, numpy as np
from PIL import Image
from scipy import ndimage as ndi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T.plate2x(os.path.join(T.PROJ, 'prod/masters/LAP-N.png'), 'plate.png')
X0, Y0, X1, Y1 = 1080, 960, 2080, 1522                      # crop box in 2x plate px
P = T.load('plate.png')[Y0:Y1, X0:X1]; h, w = P.shape[:2]
# fit zone: everything except the middle where the thumb moves
zone = np.ones((h, w), bool); zone[150:470, 60:640] = False; zone[:12] = zone[-12:] = False; zone[:, :12] = zone[:, -12:] = False
R = {}
for n in ('T1', 'T2', 'T3'):
    a = T.load('LAP-%s.png' % n, (w, h))
    (s, dx, dy, e), b = T.fit_sim(P, a, zone, np.arange(0.97, 1.0301, 0.0025))
    R[n] = T.tone(b, P, zone.astype(np.float32)); print(n, 'scale %.4f shift %.2f,%.2f err %.2f' % (s, dx, dy, e), 'zone rgb err %.2f' % np.abs(R[n] - P)[zone].mean())
D = np.max([T.blur(np.abs(R[n] - P), 2).max(2) for n in R], 0)
T.save(np.clip(D * 4, 0, 255), 'chk-diff.png')
# ONE fixed mask: where any state differs clearly from the plate, inside the hands box, closed and feathered
box = np.zeros((h, w), bool); box[int(os.environ.get('BY0', 150)):int(os.environ.get('BY1', 548)), int(os.environ.get('BX0', 60)):int(os.environ.get('BX1', 982))] = True
m = (D > 22) & box
m = ndi.binary_opening(m, iterations=2); m = ndi.binary_closing(m, iterations=25); m = ndi.binary_fill_holes(m)
lab, k = ndi.label(m); sz = ndi.sum(m, lab, range(1, k + 1)); m = lab == (1 + int(np.argmax(sz)))
m = ndi.binary_dilation(m, iterations=10)
m = ndi.gaussian_filter(m.astype(np.float32), 14) > 0.35          # smooth outline, no ragged edge
M = np.clip(ndi.gaussian_filter(m.astype(np.float32), 5), 0, 1)
# fix round 1 (check-G3 item 1): the mask used to end ON the thumb's shadow band, where the states and the plate disagree
# (a soft step in the band and its ink line). It now follows the whole band out to where the drawings meet again, and
# fades to nothing 16 px inside the crop border, so no edge of it sits on a contour that differs.
_yy, _xx = np.mgrid[0:h, 0:w]
M = M * np.clip(np.minimum.reduce([_xx, _yy, w - 1 - _xx, h - 1 - _yy]) / 16.0, 0, 1)
ys, xs = np.where(M > 0.004); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
os.makedirs('out', exist_ok=True); strip = [P]
for n in R:
    comp = R[n] * M[..., None] + P * (1 - M[..., None]); strip.append(comp)
    T.save_rgba(R[n][y0:y1, x0:x1], M[y0:y1, x0:x1], 'out/%s.png' % n)
json.dump({'x': int(X0 + x0), 'y': int(Y0 + y0), 'w': int(x1 - x0), 'h': int(y1 - y0)}, open('out/box.json', 'w'))
T.save(np.hstack(strip)[:, :], 'chk-states.png'); T.save(np.dstack([M * 255] * 3), 'chk-mask.png')
v = P.copy(); v[..., 1] = np.clip(v[..., 1] + 90 * M, 0, 255); T.save(v, 'chk-mask-on.png')
print('mask box', x0, y0, x1, y1, 'outside-mask max diff of comps vs plate: 0 by construction')
