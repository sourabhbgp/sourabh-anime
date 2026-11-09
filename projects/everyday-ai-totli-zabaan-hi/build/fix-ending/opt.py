"""Pick the start pane point, start wall scale and the two eases for the most containment margin (room card always fills the visible glass)."""
import json, sys, numpy as np
from scipy.optimize import differential_evolution
sys.path.insert(0, 'build/fix-ending'); from model import *
RHO_E = float(sys.argv[1]) if len(sys.argv) > 1 else 1.05
FM = np.array([172., 866.]); FS = np.array([498., 874.]); HD = np.array([408., 1070.])
MX = float(sys.argv[2]) if len(sys.argv) > 2 else 255; MY = float(sys.argv[3]) if len(sys.argv) > 3 else 777
T_E = np.array([MX, MY]) - RHO_E * FM
PANE = int(sys.argv[4]) if len(sys.argv) > 4 else 8
SW_H = 1.35                                                    # handover centre (wall scale)
VS = np.linspace(0, 1, 90)
def build(z):
    sw0, fx, fy, a1, b1, a2, b2, c1, d1, c2, d2 = z
    p = PAN[PANE]; pc0 = [p[0] + (p[2] - p[0]) * fx, p[1] + (p[3] - p[1]) * fy]
    return dict(rho_e=RHO_E, t_e=T_E.tolist(), s_w0=sw0, pc0=pc0, e1=[a1, a1 + (1 - a1) * b1, c1, c1 + (1 - c1) * d1], e2=[a2, a2 + (1 - a2) * b2, c2, c2 + (1 - c2) * d2])
def score(z, full=False):
    try: R = Rig(build(z))
    except Exception: return 1e6
    if R.D <= 0: return 1e6
    p = PAN[PANE]; half = np.array([540, 960]) / R.s_w0
    if not (p[0] <= R.pc0[0] - half[0] and p[2] >= R.pc0[0] + half[0] and p[1] <= R.pc0[1] - half[1] and p[3] >= R.pc0[1] + half[1]): return 1e5
    vh = R.v_of_sw(SW_H); vh0 = R.v_of_sw(SW_H * 1.08); vh1 = R.v_of_sw(SW_H / 1.08)
    mc = 1e9; pen = 0
    for v in VS:
        a, bw, bh = margins(R, v)
        mc = min(mc, a)
        if v <= vh1: pen += max(0, 6 - bw) * 10
        if v >= vh0: pen += max(0, -0.5 - bh) * 10
    if full: return mc, pen, R
    return -min(mc, 80) + pen
if __name__ == '__main__':
    b = [(9, 40), (.05, .95), (.05, .95), (.15, .85), (.05, .95), (.15, .85), (.05, .95), (.05, .95), (.05, .95), (.05, .95), (.05, .95)]
    r = differential_evolution(score, b, seed=1, maxiter=60, popsize=20, tol=1e-6, workers=8, updating='deferred', polish=False)
    mc, pen, R = score(r.x, True)
    print('rho_e', RHO_E, 'pane', PANE, 'margin', round(mc, 1), 'pen', round(pen, 2), 'D', round(R.D, 3), 'x0', round(R.x0, 4))
    P = build(r.x); print(json.dumps(P))
    json.dump(P, open('build/fix-ending/rig_opt_%s_%d.json' % (RHO_E, PANE), 'w'))
