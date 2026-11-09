"""opt.py with the end composition free too (faces and hands must sit clear of the bars at the end)."""
import json, sys, numpy as np
from scipy.optimize import differential_evolution
sys.path.insert(0, 'build/fix-ending'); from model import *
RHO_E = float(sys.argv[1]); PANE = int(sys.argv[2]); SWMAX = float(sys.argv[3]) if len(sys.argv) > 3 else 300
FM = np.array([172., 866.]); FS = np.array([498., 874.]); HD = np.array([408., 1070.])
SW_H = 1.35; VS = np.linspace(0, 1, 90)
def clear(pt, rx, ry):
    return any(p[0] <= pt[0] - rx and pt[0] + rx <= p[2] and p[1] <= pt[1] - ry and pt[1] + ry <= p[3] for p in PAN)
def build(z):
    lsw0, fx, fy, a1, b1, a2, b2, c1, d1, c2, d2, mx, my = z
    p = PAN[PANE]; pc0 = [p[0] + (p[2] - p[0]) * fx, p[1] + (p[3] - p[1]) * fy]
    return dict(rho_e=RHO_E, t_e=(np.array([mx, my]) - RHO_E * FM).tolist(), s_w0=float(np.exp(lsw0)), pc0=pc0,
                e1=[a1, a1 + (1 - a1) * b1, c1, c1 + (1 - c1) * d1], e2=[a2, a2 + (1 - a2) * b2, c2, c2 + (1 - c2) * d2])
def score(z, full=False):
    P = build(z)
    try: R = Rig(P)
    except Exception: return 1e6
    if R.D <= 0: return 1e6
    p = PAN[PANE]; half = np.array([540, 960]) / R.s_w0
    if not (p[0] <= R.pc0[0] - half[0] and p[2] >= R.pc0[0] + half[0] and p[1] <= R.pc0[1] - half[1] and p[3] >= R.pc0[1] + half[1]): return 1e5
    te = np.array(P['t_e']); pen = 0
    for pt, rx, ry in ((FM, 30, 36), (FS, 30, 36), (HD, 20, 16)):
        if not clear(RHO_E * pt + te, rx * RHO_E, ry * RHO_E): pen += 200
    vh0 = R.v_of_sw(SW_H * 1.08); vh1 = R.v_of_sw(SW_H / 1.08); mc = 1e9
    for v in VS:
        a, bw, bh = margins(R, v); mc = min(mc, a)
        if v <= vh1: pen += max(0, 6 - bw) * 10
        if v >= vh0: pen += max(0, -0.5 - bh) * 10
    if full: return mc, pen, R
    return -min(mc, 60) + pen
if __name__ == '__main__':
    b = [(np.log(9), np.log(SWMAX)), (.05, .95), (.05, .95), (.1, .9), (.02, .98), (.1, .9), (.02, .98), (.02, .98), (.02, .98), (.02, .98), (.02, .98), (190, 300), (700, 900)]
    r = differential_evolution(score, b, seed=int(sys.argv[4]) if len(sys.argv) > 4 else 1, maxiter=80, popsize=24, tol=1e-7, workers=8, updating='deferred', polish=False)
    mc, pen, R = score(r.x, True); P = build(r.x)
    te = np.array(P['t_e'])
    print('rho_e', RHO_E, 'pane', PANE, 'margin', round(mc, 1), 'pen', round(pen, 2), 'D', round(R.D, 3), 's_w0', round(R.s_w0, 1), 'faces', (RHO_E * FM + te).round(), (RHO_E * FS + te).round(), 'hands', (RHO_E * HD + te).round())
    json.dump(P, open('build/fix-ending/rig_opt2_%s_%d.json' % (RHO_E, PANE), 'w'))
