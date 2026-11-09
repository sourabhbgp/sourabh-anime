import sys, json, itertools, numpy as np
base = json.load(open(sys.argv[1]))
sys.argv = ['x', sys.argv[1]]
src = open('ana.py').read().split("rows = []")[0]
exec(src)
def run(P):
    R = RigM(P); V = make_clock(R, P.get('pex', 1.5)); out = []
    for fr in range(F_JOIN, F_LAST + 1):
        m = R.maps(V(fr)); out.append((fr, m['sw'], m['rho'], m['dof'], occl(m, FM), occl(m, FS), occl(m, HD), room_margin(m), cover(*m['wall'], (941, 1672))))
    return R, np.array(out)
res = []
AW={16:[212.5,794.],18:[210.,790.],20:[207.4,790.4],24:[205,790]}
for sw0, g0, v0, v1, me, bM in itertools.product([16], [0.035, 0.045], [0.4, 0.45, 0.5], [0.64, 0.68, 0.72], [(187,777,0.765)], [(1,1),(2,1.5),(2.6,1.5),(2.6,2.2)]):
    if v1 <= v0 + 0.1: continue
    P = dict(base, s_w0=sw0, ramp=[g0, v0, v1], aw0=AW[sw0], me=list(me[:2]), rho_e=me[2], bM=list(bM))
    m0x = base['aw0'][0]
    try: R, A = run(P)
    except AssertionError: continue
    if R.g1 > 1.0: continue
    ok = A[:, 8] >= 2; last = int(A[np.where(~ok)[0][0] - 1, 0]) if (~ok).any() else 1409
    res.append((round(A[:, 7].min(),1), bM, round(A[A[:,0]==last,1][0],2), sw0, g0, v0, v1, round(R.g1, 3), int((A[:, 4] > .05).sum()), int(((A[:, 5] > .05) & (A[:, 3] < 1.5)).sum()), int(((A[:, 6] > .05) & (A[:, 3] < 1.5)).sum()), last))
res.sort(reverse=True)
print('margin sw0 g0 v0 v1 g1 | mother son_sharp hands_sharp | wallcover_last')
for r in res[:15]: print(r)
