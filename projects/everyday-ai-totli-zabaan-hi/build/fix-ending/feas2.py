import json, numpy as np, itertools
exec(open('build/fix-ending/feas.py').read().split('def model')[0])
def bars_hit(pt, r):
    """True if a box of half-size r around pt (Wn) touches wood or leaves the glass"""
    x0, y0, x1, y1 = pt[0] - r, pt[1] - r * 1.2, pt[0] + r, pt[1] + r * 1.2
    for p in PAN:
        if p[0] <= x0 and x1 <= p[2] and p[1] <= y0 and y1 <= p[3]: return False
    return True
def run(rho_e, D, cam0, kpow, n=90):
    rho_c = rho_e * (1 + D); A_e = (cam0 + D * cam_e) / (1 + D); t_e = A_e - rho_e * c_old; tc = t_e * (1 + D) - D * cam_e
    x0 = f * rho_c / s_r0 - D
    if x0 <= 0: return None
    s_w0 = f / x0; S_0 = C + s_w0 * (PW - cam0)
    half = np.array([540, 960]) / s_w0
    if not any(p[0] <= cam0[0] - half[0] and p[2] >= cam0[0] + half[0] and p[1] <= cam0[1] - half[1] and p[3] >= cam0[1] + half[1] for p in PAN): return None
    worst = 1e9
    for u in np.linspace(0, 1, n):
        x = x0 ** (1 - u); s_w = f / x
        kk = 1 - (1 - u) ** kpow
        S = S_0 + (S_e - S_0) * kk; cam = PW - (S - C) / s_w; s_r = f * rho_c / (x + D)
        for p in PAN:
            a = np.maximum(C + s_w * (np.array(p[:2]) - cam), 0); b = np.minimum(C + s_w * (np.array(p[2:]) - cam), [W, H])
            if (b <= a).any(): continue
            for scr in (a, b):
                q = (cam + (scr - C) * (x + D) / f - tc) / rho_c
                worst = min(worst, min(q[0], 941 - q[0], q[1], 1670 - q[1]) * s_r)
    fm = rho_e * FACE_M + t_e; fs = rho_e * FACE_S + t_e; hd = rho_e * HANDS + t_e
    return dict(margin=worst, s_w0=s_w0, D=D, x0=x0, fm=fm, fs=fs, hd=hd, faces_clear=not bars_hit(fm, 30 * rho_e) and not bars_hit(fs, 30 * rho_e), t_e=t_e)
R = []
for pi, p in enumerate(PAN):
    for rho_e in (0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.6):
        for D in np.linspace(0.1, 1.2, 23):
            for fx, fy in itertools.product(np.linspace(0.1, 0.9, 9), np.linspace(0.1, 0.9, 9)):
                cam0 = np.array([p[0] + (p[2] - p[0]) * fx, p[1] + (p[3] - p[1]) * fy])
                for kpow in (1, 2, 3):
                    r = run(rho_e, D, cam0, kpow, n=40)
                    if r is None or r['margin'] < 10: continue
                    R.append((round(r['margin'], 1), r['faces_clear'], pi, rho_e, round(D, 2), kpow, np.round(cam0).tolist(), round(r['s_w0'], 1), np.round(r['fm']).tolist(), np.round(r['fs']).tolist(), np.round(r['hd']).tolist()))
R.sort(key=lambda z: (-z[1], -z[0]))
print(len(R))
for r in R[:30]: print(r)
