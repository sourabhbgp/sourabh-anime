import cv2,sys,numpy as np
# crop.py out cols w x0 y0 x1 y1 files
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);x0,y0,x1,y1=map(int,sys.argv[4:8]);I=[]
for f in sys.argv[8:]:
    i=cv2.imread(f)[y0:y1,x0:x1];i=cv2.resize(i,(w,round(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA if w<x1-x0 else cv2.INTER_CUBIC)
    cv2.putText(i,f.split('/')[-1][:-4],(6,22),0,.6,(0,0,255),2);I.append(i)
while len(I)%c:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]))
