import sys; sys.path.insert(0,'video/s1r7/workG'); import glide as g, numpy as np
from itertools import product
def row(f):
    w=g.WORDS; W4=np.array([g.proj(f,(w[0]+a*w[2]/2,w[1]+b*w[3]/2,0))[0] for a in(-1,1) for b in(-1,1)]); r,d=g.proj(f,g.CUP[:3]); rr=g.CUP[3]*g.F/d
    return W4[:,0].min(),W4[:,0].max(),W4[:,1].min(),W4[:,1].max(),r[0]+rr,r[1]
print([round(float(c(t)),2) for t in(137,143,150,160,174) for c in g.NEW])
T=(137,143,149,155,161,167,174)
for BX,BH in (((0,0,0,0,0,0,0),(0,)*7),((0,.9,1.8,1.35,.8,.3,0),(0,)*7),((0,.7,1.3,1.0,.6,.2,0),(0,1,1.9,1.5,.9,.3,0)),((0,.8,1.5,1.15,.65,.25,0),(0,.6,1.2,1.0,.6,.2,0))):
    g.BX=tuple(zip(T,BX)); g.BH=tuple(zip(T,BH)); print(BX,BH); p=None
    for f in list(range(139,160))+[162,165,168,171,174]:
        q=np.array(row(f)); print(f,q.round().astype(int),'' if p is None else 'centre step %d %d'%((q[0]+q[1]-p[0]-p[1])/2,(q[2]+q[3]-p[2]-p[3])/2)); p=q
