"""look.py OUT cols cellw x0 y0 x1 y1(percent) f f a-b ... : numbered crops of frames, from CACHE env or made now"""
import sys,os; sys.path.insert(0,'video/s5r3/work'); import cv2,numpy as np
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); X=[float(v)/100 for v in sys.argv[4:8]]; F=[]
for a in sys.argv[8:]: p=a.split('-'); F+=range(int(p[0]),int(p[-1])+1)
C=os.environ.get('CACHE')
if not C: import build as b
def one(f):
    i=cv2.imread(f'{C}/{f:04d}.png') if C else b.frame(f); h,k=i.shape[:2]; i=i[int(X[1]*h):int(X[3]*h),int(X[0]*k):int(X[2]*k)]; i=cv2.resize(i,(w,round(w*i.shape[0]/i.shape[1])),interpolation=3 if i.shape[1]>w else 2)
    for q,t in(((0,0,0),3),((255,255,255),1)): cv2.putText(i,f'{f} {f/30:.2f}',(4,16),0,.5,q,t,16)
    return i
I=[one(f) for f in F]; I+=[I[0]*0]*(-len(I)%c); cv2.imwrite(o,np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]))
