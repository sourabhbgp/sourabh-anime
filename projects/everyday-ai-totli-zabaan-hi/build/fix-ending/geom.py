"""Geometry for the ending (build/fix-ending): window grid of S9-window and S9-house (2x plates in build/up-s78), the house -> window
registration (one global similarity on the glass edges + a local warp inside the window so every glass edge lands exactly), and the
glass holes. Out: geom.json. Coordinates: 'Wn' = S9-window native px (941x1672), house native px, wide native px."""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
g = json.load(open(f'{HERE}/grid.json')); gw = dict(g['S9-window_2x']); gh = dict(g['S9-house_2x'])
gh['L'] = 622.5          # the automatic edge for the house left stile caught the curtain (28/106 lines agree); read off the 2.1x overlay
XK = ['L', 'm1a', 'm1b', 'ca', 'cb', 'R']
YK = ['Ttop', 'r1a', 'r1b', 'r2a', 'r2b', 'B']
wx = np.array([gw[k] for k in XK]) / 2; hx = np.array([gh[k] for k in XK]) / 2           # native px
wyL = np.array([gw[k + '_L'] for k in YK]) / 2; hyL = np.array([gh[k + '_L'] for k in YK]) / 2
wyR = np.array([gw[k + '_R'] for k in YK]) / 2; hyR = np.array([gh[k + '_R'] for k in YK]) / 2
# similarity house = k * Wn + T, least squares on all knots (x knots fit x, y knots fit y)
A = []; b = []
for w, h in zip(wx, hx): A.append([w, 1, 0]); b.append(h)
for w, h in zip(np.r_[wyL, wyR], np.r_[hyL, hyR]): A.append([w, 0, 1]); b.append(h)
(k, tx, ty), *_ = np.linalg.lstsq(np.array(A), np.array(b), rcond=None)
res_x = hx - (k * wx + tx); res_yL = hyL - (k * wyL + ty); res_yR = hyR - (k * wyR + ty)
print('house = %.5f * Wn + (%.2f, %.2f)' % (k, tx, ty))
print('residual house px  x', res_x.round(2), '\n  yL', res_yL.round(2), '\n  yR', res_yR.round(2))
# panes (Wn native px, x0, y0, x1, y1): left sash 2 columns x 3 rows, right sash 1 column x 3 rows
def panes(x, yL, yR):
    P = []
    for (a, c) in ((x[0], x[1]), (x[2], x[3])):
        for (t, u) in ((yL[0], yL[1]), (yL[2], yL[3]), (yL[4], yL[5])): P.append([a, t, c, u])
    for (t, u) in ((yR[0], yR[1]), (yR[2], yR[3]), (yR[4], yR[5])): P.append([x[4], t, x[5], u])
    return P
out = dict(k_house_per_Wn=k, T_house=[tx, ty], panes_Wn=panes(wx, wyL, wyR),
           knots=dict(Wn_x=wx.tolist(), house_x=hx.tolist(), Wn_yL=wyL.tolist(), house_yL=hyL.tolist(), Wn_yR=wyR.tolist(), house_yR=hyR.tolist()),
           residual_house_px=dict(x=res_x.tolist(), yL=res_yL.tolist(), yR=res_yR.tolist()),
           glass_bbox_Wn=[float(wx[0]), float(min(wyL[0], wyR[0])), float(wx[-1]), float(max(wyL[-1], wyR[-1]))])
json.dump(out, open(f'{HERE}/geom.json', 'w'), indent=1)
print('panes', np.round(out['panes_Wn'], 1).tolist())
