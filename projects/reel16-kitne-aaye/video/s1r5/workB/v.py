# contact: v.py out.png scale file:x0,y0,x1,y1 ...
import sys,cv2,numpy as np
o,s=sys.argv[1],float(sys.argv[2]); I=[]
for a in sys.argv[3:]:
    p,b=a.split(':'); i=cv2.imread(p); x,y,X,Y=map(int,b.split(',')); i=i[y:Y,x:X]; I.append(cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC))
if len({i.shape[1] for i in I})==1 and I[0].shape[1]>I[0].shape[0]*1.3: cv2.imwrite(o,np.vstack(I))
else:
    h=max(i.shape[0] for i in I); cv2.imwrite(o,np.hstack([cv2.copyMakeBorder(i,0,h-i.shape[0],0,8,0) for i in I]))
