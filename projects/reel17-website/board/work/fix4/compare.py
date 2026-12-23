"""v4 against v3, all frames: biggest change of any 12 px block, and where. compare.py A B"""
import cv2,sys,numpy as np
a,b=[cv2.VideoCapture(p) for p in sys.argv[1:3]]; R=[]
while True:
    o,x=a.read(); q,y=b.read()
    if not (o and q): break
    d=cv2.absdiff(x,y).max(2); m=cv2.resize(d,(90,160),interpolation=cv2.INTER_AREA); k=m>6; ys,xs=np.where(k); R.append((float(m.max()),(int(xs.min()*12),int(ys.min()*12),int(xs.max()*12+12),int(ys.max()*12+12)) if len(xs) else None))
print(sys.argv[2],'frames',len(R),'both ended',not o and not q); hit=[i for i,r in enumerate(R) if r[1]]; g=[]
for i in hit:
    if g and g[-1][1]==i-1 and R[g[-1][0]][1] and abs(R[g[-1][0]][1][1]-R[i][1][1])<40: g[-1][1]=i
    else: g.append([i,i])
print('changed:',[(p,q,round(max(r[0] for r in R[p:q+1])),R[p][1]) for p,q in g]); print('largest block change elsewhere:',round(max(r[0] for r in R if not r[1]),1))
