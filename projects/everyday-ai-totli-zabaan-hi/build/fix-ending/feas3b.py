import numpy as np, itertools
exec(open('build/fix-ending/feas3.py').read().split("if __name__")[0])
R = []
for pi, p in enumerate(PAN):
    for rho_e in (0.9, 1.0, 1.1, 1.2):
        for D in np.linspace(0.1, 0.8, 8):
            for fx, fy in itertools.product(np.linspace(0.1, 0.9, 5), np.linspace(0.1, 0.9, 5)):
                cam0 = np.array([p[0] + (p[2] - p[0]) * fx, p[1] + (p[3] - p[1]) * fy])
                for gam in (0.5, 1.0, 2.0):
                    r = run(rho_e, D, cam0, gam, n=20)
                    if r is None: continue
                    R.append((round(r['margin'], 1), r['ok'], pi, rho_e, round(D, 3), gam, np.round(cam0).tolist(), round(r['s_w0'], 1), np.round(r['fm']).tolist(), np.round(r['fs']).tolist(), np.round(r['hd']).tolist()))
print(len(R)); R.sort(key=lambda z: -z[0])
for r in R[:12]: print(r)
print('ok ones'); 
for r in [r for r in R if r[1]][:12]: print(r)
