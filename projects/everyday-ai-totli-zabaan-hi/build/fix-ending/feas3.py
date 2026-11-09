import json, numpy as np, itertools
exec(open('build/fix-ending/feas.py').read().split('def model')[0])
exec(open('build/fix-ending/feas2.py').read().split('def run')[0].split('exec(')[0] + 'def bars_hit' + open('build/fix-ending/feas2.py').read().split('def bars_hit')[1].split('def run')[0])
def run(rho_e, D, cam0, gam, n=60):
    rho_c = rho_e * (1 + D); A_e = (cam0 + D * cam_e) / (1 + D); t_e = A_e - rho_e * c_old; tc = t_e * (1 + D) - D * cam_e
    x0 = f * rho_c / s_r0 - D
    if x0 <= 0: return None
    s_w0 = f / x0; half = np.array([540, 960]) / s_w0
    if not any(p[0] <= cam0[0] - half[0] and p[2] >= cam0[0] + half[0] and p[1] <= cam0[1] - half[1] and p[3] >= cam0[1] + half[1] for p in PAN): return None
    worst = 1e9; wvis = None
    for x in np.r_[np.geomspace(x0, 0.2, n), np.linspace(0.2, 1, n)]:
        h = ((x - x0) / (1 - x0)) ** gam; cam = cam0 + (cam_e - cam0) * h
        s_w = f / x; s_r = f * rho_c / (x + D)
        for p in PAN:
            a = np.maximum(C + s_w * (np.array(p[:2]) - cam), 0); b = np.minimum(C + s_w * (np.array(p[2:]) - cam), [W, H])
            if (b <= a).any(): continue
            for scr in (a, b):
                q = (cam + (scr - C) * (x + D) / f - tc) / rho_c
                worst = min(worst, min(q[0], 941 - q[0], q[1], 1670 - q[1]) * s_r)
    fm = rho_e * FACE_M + t_e; fs = rho_e * FACE_S + t_e; hd = rho_e * HANDS + t_e
    hands_ok = not bars_hit(hd, 18 * rho_e)
    return dict(margin=worst, s_w0=s_w0, x0=x0, fm=fm, fs=fs, hd=hd, ok=(not bars_hit(fm, 30 * rho_e)) and (not bars_hit(fs, 30 * rho_e)) and hands_ok)
if __name__ == '__main__':
    R = []
    for pi, p in enumerate(PAN):
        for rho_e in (0.95, 1.0, 1.05, 1.1, 1.2):
            for D in np.linspace(0.1, 0.8, 15):
                for fx, fy in itertools.product(np.linspace(0.1, 0.9, 9), np.linspace(0.1, 0.9, 9)):
                    cam0 = np.array([p[0] + (p[2] - p[0]) * fx, p[1] + (p[3] - p[1]) * fy])
                    for gam in (0.5, 1.0, 1.5):
                        r = run(rho_e, D, cam0, gam, n=25)
                        if r is None or r['margin'] < 15 or not r['ok']: continue
                        R.append((round(r['margin'], 1), pi, rho_e, round(D, 3), gam, np.round(cam0).tolist(), round(r['s_w0'], 1), np.round(r['fm']).tolist(), np.round(r['fs']).tolist(), np.round(r['hd']).tolist()))
    R.sort(key=lambda z: -z[0]); print(len(R))
    for r in R[:30]: print(r)
