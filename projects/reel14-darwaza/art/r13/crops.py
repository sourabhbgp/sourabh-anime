"""crops.py out.jpg x0,y0,x1,y1 scale file[:label] ..."""
import sys,cv2,numpy as np
box=tuple(map(int,sys.argv[2].split(','))); s=float(sys.argv[3]); cells=[]
for a in sys.argv[4:]:
    p,_,lab=a.partition(':'); im=cv2.imread(p)
    if im is None: continue
    x0,y0,x1,y1=box; c=cv2.resize(im[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    cv2.putText(c,lab or p.split('/')[-1][:14],(5,25),0,0.8,(255,255,255),3); cv2.putText(c,lab or p.split('/')[-1][:14],(5,25),0,0.8,(0,0,0),1); cells.append(c)
cv2.imwrite(sys.argv[1],np.hstack(cells))
