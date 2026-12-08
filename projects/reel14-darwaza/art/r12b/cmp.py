import sys,cv2,numpy as np
# cmp.py out plate raw [x0,y0,x1,y1 crop]
P=cv2.imread(sys.argv[2]);R=cv2.imread(sys.argv[3]);R=cv2.resize(R,(P.shape[1],P.shape[0]))
D=np.abs(P.astype(int)-R.astype(int)).max(2); H=cv2.applyColorMap(np.clip(D*3,0,255).astype(np.uint8),cv2.COLORMAP_JET)
ims=[P,R,H]
if len(sys.argv)>4:
    x0,y0,x1,y1=map(int,sys.argv[4].split(',')); ims=[i[y0:y1,x0:x1] for i in ims]
w=int(sys.argv[5]) if len(sys.argv)>5 else 600
ims=[cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1]))) for i in ims]
cv2.imwrite(sys.argv[1],np.hstack(ims))
