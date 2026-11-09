"""Feasibility search for the one-camera dolly (wall at distance x, room card at x + D)."""
import json, numpy as np, itertools
G = json.load(open('build/fix-ending/geom.json'))
W, H = 1080, 1920; C = np.array([540., 960.])
k = G['k_house_per_Wn']; T = np.array(G['T_house'])
f = W / 941 * k; cam_e = (np.array([470.5, 836.]) - T) / k
PAN = np.array(G['panes_Wn']); bb = G['glass_bbox_Wn']; PW = np.array([(bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2])
S_e = C + f * (PW - cam_e)
z_old = 1.45 * np.exp(-0.00963); s_r0 = z_old * W / 941
c_old = np.array([470.5, 835.]) + (np.array([418., 1035.]) - np.array([470.5, 835.])) * (z_old - 1) / 0.45
FACE_M = np.array([172., 866.]); FACE_S = np.array([498., 874.]); HANDS = np.array([408., 1070.])
print('f', f, 'cam_e', cam_e, 'S_e', S_e, 's_r0', s_r0, 'c_old', c_old)
def model(rho_e, t_e, D, kpow, n=120):
    rho_c = rho_e * (1 + D); tc = t_e * (1 + D) - D * cam_e
    x0 = f * rho_c / s_r0 - D
    if x0 <= 0: return None
    cam0 = rho_c * c_old + tc; s_w0 = f / x0
    S_0 = C + s_w0 * (PW - cam0)
    res = dict(x0=x0, s_w0=s_w0, cam0=cam0)
    # wall hidden at start? cam0 inside a pane that covers the screen
    half = np.array([540, 960]) / s_w0
    cover = [p for p in PAN if p[0] <= cam0[0] - half[0] and p[2] >= cam0[0] + half[0] and p[1] <= cam0[1] - half[1] and p[3] >= cam0[1] + half[1]]
    res['hidden_start'] = len(cover) > 0
    worst = 1e9
    for u in np.linspace(0, 1, n):
        x = x0 ** (1 - u) * 1.0 ** u; s_w = f / x
        kk = 1 - (1 - u) ** kpow if kpow > 0 else u
        S = S_0 + (S_e - S_0) * kk; cam = PW - (S - C) / s_w
        s_r = f * rho_c / (x + D)
        # room screen map: screen = C + f/(x+D) * (rho_c q + tc - cam)
        for p in PAN:
            a = C + s_w * (np.array(p[:2]) - cam); b = C + s_w * (np.array(p[2:]) - cam)
            a = np.maximum(a, 0); b = np.minimum(b, [W, H])
            if (b <= a).any(): continue
            for scr in (a, b):
                world = cam + (scr - C) * (x + D) / f
                q = (world - tc) / rho_c
                m = min(q[0], 941 - q[0], q[1], 1670 - q[1]) * s_r     # margin in screen px
                worst = min(worst, m)
    res['margin'] = worst
    return res
best = []
for rho_e, D, kpow, fy, fx in itertools.product([0.9, 1.0, 1.1, 1.2, 1.3, 1.4], [0.2, 0.35, 0.5, 0.7, 1.0, 1.5], [1, 2, 3], [760, 800, 860, 905], [230, 260, 300]):
    t_e = np.array([fx, fy]) - rho_e * FACE_M
    r = model(rho_e, t_e, D, kpow)
    if r is None: continue
    son = rho_e * FACE_S + t_e; hands = rho_e * HANDS + t_e
    best.append((r['margin'], r['hidden_start'], rho_e, D, kpow, fx, fy, round(r['s_w0'], 2), np.round(son), np.round(hands)))
best.sort(key=lambda z: -z[0])
for b in best[:25]: print(b)
