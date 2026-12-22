"""crops.py OUT cols cellw x0 y0 x1 y1 name... : pixel crops of the prepared pictures (work/mid)"""
import sys,cv2,numpy as np
o,c,w,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:8]); T=[]
for n in sys.argv[8:]:
    i=cv2.imread((n if '/' in n else 'video/s5r3/work/mid/'+n)+'.png')[y0:y1,x0:x1]; k=w/(x1-x0); i=cv2.resize(i,None,fx=k,fy=k,interpolation=3 if k<1 else 2); cv2.putText(i,n[-14:],(4,18),0,.6,(0,0,0),4); cv2.putText(i,n[-14:],(4,18),0,.6,(255,255,255),2); T.append(i)
T+=[T[0]*0]*(-len(T)%c); cv2.imwrite(o,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
