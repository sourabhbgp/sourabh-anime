import sys, json, numpy as np
sys.path.insert(0, 'build/f2'); import s2d
from j2ref import ref
X=[];Y=[]
for nj in (1140, 1170, 1200, 1230, 1260):
    F=s2d.frame(nj, s2d.OLD).astype(np.float32)[::4,::4].reshape(-1,3); Rr=ref(nj)[::4,::4].reshape(-1,3); X.append(F); Y.append(Rr)
X=np.concatenate(X); Y=np.concatenate(Y); fit=[]
for c in range(3):
    A=np.vstack([X[:,c],np.ones(len(X))]).T; fit.append(np.linalg.lstsq(A,Y[:,c],rcond=None)[0].tolist())
print(fit); json.dump(fit, open('build/f2/s2d_fit.json','w'))
for nj in (1136, 1190, 1250, 1288):
    F=s2d.frame(nj, s2d.OLD).astype(np.float32); G=np.stack([F[...,c]*fit[c][0]+fit[c][1] for c in range(3)],-1); Rr=ref(nj)
    print(nj, 10*np.log10(255**2/((G-Rr)**2).mean()).round(2), 10*np.log10(255**2/((F-Rr)**2).mean()).round(2))
