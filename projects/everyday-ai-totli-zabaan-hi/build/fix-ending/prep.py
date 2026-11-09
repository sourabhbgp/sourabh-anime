"""Layers for the ending (no new drawings; only the existing 2x plates in build/up-s78):
  HW.png  S9-house 2x, warped locally (only in and around the window) so its glass edges land exactly on the S9-window grid under the
          global similarity house = KH * Wn + TH (geom.json). Outside the window the plate is untouched.
  gain.npy  smooth per-channel gain (quadratic in x, y, fitted on the pink wall in both plates) that brings the S9-window wall to the
          house wall's colour, so the window -> house handover changes only texture.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fix-ending/prep.py"""
import json, os, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..')
G = json.load(open(f'{HERE}/geom.json')); KH = G['k_house_per_Wn']; TH = np.array(G['T_house']); K = G['knots']
hp = cv2.imread(f'{HERE}/H_rep.png'); Hh, Hw = hp.shape[:2]          # repair.py output (bars restored), 2x: native = px / 2
# target (house native) of each knot = KH * Wn + TH ; source = measured house knot
tx = KH * np.array(K['Wn_x']) + TH[0]; sx = np.array(K['house_x'])
tyL = KH * np.array(K['Wn_yL']) + TH[1]; syL = np.array(K['house_yL'])
tyR = KH * np.array(K['Wn_yR']) + TH[1]; syR = np.array(K['house_yR'])
def pl(t, kt, ks):
    """piecewise-linear displacement (source - target) through the knots, constant outside"""
    return np.interp(t, kt, ks - kt)
X, Y = np.meshgrid((np.arange(Hw) + 0.5) / 2, (np.arange(Hh) + 0.5) / 2)              # target native coords of each 2x px centre
dx = pl(X, tx, sx)
cx0, cx1 = KH * K['Wn_x'][3] + TH[0], KH * K['Wn_x'][4] + TH[0]                       # centre stile (wood): left/right y-maps blend across it
wR = np.clip((X - cx0) / (cx1 - cx0), 0, 1)
dy = pl(Y, tyL, syL) * (1 - wR) + pl(Y, tyR, syR) * wR
# weight: 1 inside the window frame (glass bbox + 12 native px), smooth to 0 over the next 30 px
x0, x1 = tx[0] - 12, tx[-1] + 12; y0, y1 = min(tyL[0], tyR[0]) - 12, max(tyL[-1], tyR[-1]) + 12
ddx = np.maximum(np.maximum(x0 - X, X - x1), 0); ddy = np.maximum(np.maximum(y0 - Y, Y - y1), 0)
u = np.clip(np.hypot(ddx, ddy) / 30, 0, 1); w = 1 - u * u * (3 - 2 * u)
mapx = ((X + dx * w) * 2 - 0.5).astype(np.float32); mapy = ((Y + dy * w) * 2 - 0.5).astype(np.float32)
hw = cv2.remap(hp, mapx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
cv2.imwrite(f'{HERE}/HW.png', hw)
print('house warp: max |d| native px', float(np.abs(dx * w).max()), float(np.abs(dy * w).max()))
# ---- gain: compare both walls in Wn coords at native resolution
wp = cv2.imread(f'{HERE}/W_rep.png')
wn = cv2.resize(wp, (941, 1672), interpolation=cv2.INTER_AREA).astype(np.float32)
A = np.float32([[KH * 2, 0, TH[0] * 2 - 0.5 + KH], [0, KH * 2, TH[1] * 2 - 0.5 + KH]])     # Wn native px centre -> house 2x px
hn = cv2.warpAffine(hw, A, (941, 1672), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def pink(im):
    hsv = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(float)
    return ((hsv[..., 0] > 135) | (hsv[..., 0] < 8)) & (hsv[..., 1] > 30) & (hsv[..., 1] < 140) & (hsv[..., 2] > 110)
m = pink(cv2.GaussianBlur(wn, (0, 0), 3)) & pink(cv2.GaussianBlur(hn, (0, 0), 3))
bb = G['glass_bbox_Wn']; yy, xx = np.mgrid[0:1672, 0:941]
m &= ~((xx > bb[0] - 40) & (xx < bb[2] + 40) & (yy > bb[1] - 40) & (yy < bb[3] + 60))        # not the window and sill
wb = cv2.GaussianBlur(wn, (0, 0), 6); hb = cv2.GaussianBlur(hn, (0, 0), 6)
xs, ys = (xx[m] - 470.) / 470., (yy[m] - 836.) / 836.
Bm = np.stack([np.ones_like(xs), xs, ys, xs * xs, xs * ys, ys * ys], 1)
coef = []
for c in range(3):
    r = np.log(hb[..., c][m] + 1) - np.log(wb[..., c][m] + 1)
    cf = np.linalg.lstsq(Bm, r, rcond=None)[0]; coef.append(cf.tolist())
    print('ch', c, 'mean gain %.3f' % np.exp(r.mean()), 'fit resid %.3f' % np.std(r - Bm @ cf))
X2, Y2 = (xx - 470.) / 470., (yy - 836.) / 836.
Bf = np.stack([np.ones_like(X2), X2, Y2, X2 * X2, X2 * Y2, Y2 * Y2], -1)
gain = np.exp(np.stack([Bf @ np.array(cf) for cf in coef], -1)).astype(np.float32)          # Wn native grid, BGR
np.save(f'{HERE}/gain.npy', gain)
print('wall px used', int(m.sum()), 'gain range', gain.reshape(-1, 3).min(0).round(3), gain.reshape(-1, 3).max(0).round(3))
cv2.imwrite(f'{HERE}/chk_gainmask.png', (m * 255).astype(np.uint8))
cv2.imwrite(f'{HERE}/chk_reg.png', np.hstack([np.clip(wn * gain, 0, 255), hn]).astype(np.uint8))
