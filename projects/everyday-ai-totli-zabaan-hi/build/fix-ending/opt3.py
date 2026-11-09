"""Rig2 search: fixed end composition (rho_e, faces), free start pane point, start wall scale, room/wall zoom ratio ramp and the two
lateral eases. Objective: the room card always fills the visible glass (margin), the wall plates cover the frame, faces not under a bar
for long while the bars are sharp."""
import json, sys, numpy as np
from scipy.optimize import differential_evolution
sys.path.insert(0, 'build/fix-ending'); from model import *
RHO_E, MX, MY, PANE = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); SEED = int(sys.argv[5]) if len(sys.argv) > 5 else 1
FM = np.array([172., 866.]); FS = np.array([498., 874.]); HD = np.array([408., 1070.])
T_E = np.array([MX, MY]) - RHO_E * FM
SW_H = 1.35; VS = np.linspace(0, 1, 100)
def build(z):
    lsw0, fx, fy, a1, b1, a2, b2, c1, d1, c2, d2, a, u0, du = z
    p = PAN[PANE]; pc0 = [p[0] + (p[2] - p[0]) * fx, p[1] + (p[3] - p[1]) * fy]
    return dict(rho_e=RHO_E, t_e=T_E.tolist(), s_w0=float(np.exp(lsw0)), pc0=pc0, a=a, u0=u0, u1=min(u0 + du, 1.0),
                e1=[a1, a1 + (1 - a1) * b1, c1, c1 + (1 - c1) * d1], e2=[a2, a2 + (1 - a2) * b2, c2, c2 + (1 - c2) * d2])
def face_hits(R, v):
    """how many of the two faces sit under wood (screen px of overlap > 0) at v, weighted by how sharp the bars are"""
    m = R.maps(v); sw, ow = m['wall']; sr, orr = m['room']; n = 0
    for fc in (FM, FS):
        pw = (sr * fc + orr - ow) / sw; r = 28 * m['rho']                 # face centre on the window plane, half width
        inside = any(p[0] <= pw[0] - r and pw[0] + r <= p[2] and p[1] <= pw[1] - r and pw[1] + r <= p[3] for p in PAN)
        onscreen = 0 < sr * fc[0] + orr[0] < W and 0 < sr * fc[1] + orr[1] < H
        gx, gy = pw[0] - P_W[0], pw[1] - P_W[1]
        inglass = abs(gx) < (BB[2] - BB[0]) / 2 + 40 and abs(gy) < (BB[3] - BB[1]) / 2 + 40
        if onscreen and inglass and not inside: n += 1
    return n
def score(z, full=False):
    P = build(z)
    try: R = Rig2(P)
    except Exception: return 1e6
    if not np.isfinite(R.c) or R.c < 0: return 1e6
    p = PAN[PANE]; half = np.array([540, 960]) / R.s_w0
    if not (p[0] <= R.pc0[0] - half[0] and p[2] >= R.pc0[0] + half[0] and p[1] <= R.pc0[1] - half[1] and p[3] >= R.pc0[1] + half[1]): return 1e5
    vh0 = R.v_of_sw(SW_H * 1.08); vh1 = R.v_of_sw(SW_H / 1.08); mc = 1e9; pen = 0; hits = 0
    for v in VS:
        a, bw, bh = margins(R, v); mc = min(mc, a)
        if v <= vh1: pen += max(0, 6 - bw) * 10
        if v >= vh0: pen += max(0, -0.5 - bh) * 10
        hits += face_hits(R, v)
    if full: return mc, pen, hits, R
    return -min(mc, 40) + pen + 0.6 * hits
if __name__ == '__main__':
    b = [(np.log(9), np.log(60)), (.05, .95), (.05, .95), (.1, .9), (.02, .98), (.1, .9), (.02, .98), (.02, .98), (.02, .98), (.02, .98), (.02, .98),
         (0.03, 0.4), (0.0, 0.6), (0.1, 0.9)]
    r = differential_evolution(score, b, seed=SEED, maxiter=120, popsize=24, tol=1e-8, workers=8, updating='deferred', polish=False)
    mc, pen, hits, R = score(r.x, True); P = build(r.x)
    print('rho_e', RHO_E, 'pane', PANE, 'seed', SEED, 'margin', round(mc, 1), 'pen', round(pen, 2), 'face-hit samples', hits, 's_w0', round(R.s_w0, 1), 'a', round(P['a'], 3), 'u0,u1', round(P['u0'], 2), round(P['u1'], 2))
    json.dump(P, open('build/fix-ending/rig3_%s_%d_%d.json' % (RHO_E, PANE, SEED), 'w'))
