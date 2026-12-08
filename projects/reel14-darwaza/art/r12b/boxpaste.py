import sys,cv2,numpy as np
# boxpaste.py base raw out box regexclude-boxes : register on outside of regexclude boxes, paste raw inside box with soft edge
B=cv2.imread(sys.argv[1]); R=cv2.resize(cv2.imread(sys.argv[2]),(B.shape[1],B.shape[0]),interpolation=cv2.INTER_LANCZOS4)
m=np.ones(B.shape[:2],np.uint8)
for b in sys.argv[5].split(';'):
    x0,y0,x1,y1=map(int,b.split(',')); m[y0:y1,x0:x1]=0
g1=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY).astype(np.float32); g2=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY).astype(np.float32)
W=np.eye(2,3,dtype=np.float32)
_,W=cv2.findTransformECC(g1,g2,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),m,5)
R=cv2.warpAffine(R,W,(B.shape[1],B.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
off=np.median(B[m>0].astype(float)-R[m>0].astype(float),0); R=np.clip(R+off,0,255).astype(np.uint8)
ytop=int(sys.argv[4]); H=B.shape[0]
ramp=np.clip((np.arange(H)-ytop)/60.0,0,1).astype(np.float32); Z=(np.arange(H)>=ytop).astype(np.float32)[:,None]*np.ones((1,B.shape[1]),np.float32)
F=(ramp[:,None]*np.ones((1,B.shape[1]),np.float32))[...,None]
# keep the image edges hard (box touching the frame edge)
if len(sys.argv)>6:
    xl=int(sys.argv[6]); W2=B.shape[1]
    rx=np.clip((np.arange(W2)-xl)/40.0,0,1).astype(np.float32)
    F=np.maximum(F,(np.ones((H,1),np.float32)*rx[None,:])[...,None]); Z=np.maximum(Z,(np.arange(W2)>=xl)[None,:].astype(np.float32))
O=(B*(1-F)+R*F).round().astype(np.uint8); cv2.imwrite(sys.argv[3],O)
d=np.abs(O.astype(int)-B.astype(int)).max(2); print('shift',np.round(W[:,2],2),'outside box max',int((d*(1-Z)).max()))
