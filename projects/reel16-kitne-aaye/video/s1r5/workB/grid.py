# grid.py out scale x0,y0,x1,y1 step files...
import sys,cv2,numpy as np
o,s,b,st=sys.argv[1],int(sys.argv[2]),list(map(int,sys.argv[3].split(','))),int(sys.argv[4]); I=[]
for p in sys.argv[5:]:
    i=cv2.resize(cv2.imread(p)[b[1]:b[3],b[0]:b[2]],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    for x in range(b[0]-b[0]%st+st,b[2],st): cv2.line(i,((x-b[0])*s,0),((x-b[0])*s,i.shape[0]),(255,0,255),1); cv2.putText(i,str(x),((x-b[0])*s+2,10),0,.38,(0,0,255),1)
    for y in range(b[1]-b[1]%st+st,b[3],st): cv2.line(i,(0,(y-b[1])*s),(i.shape[1],(y-b[1])*s),(255,0,255),1); cv2.putText(i,str(y),(2,(y-b[1])*s-2),0,.38,(0,0,255),1)
    I.append(i)
cv2.imwrite(o,np.hstack(I))
