"""figpaste.py base raw out regmask(x0,y0,x1,y1 excluded boxes ;-sep) [thr] : register raw to base on everything outside the excluded boxes,
paste only strong-change components (filled) with a tight feathered mask."""
import sys,cv2,numpy as np
B=cv2.imread(sys.argv[1]); R=cv2.resize(cv2.imread(sys.argv[2]),(B.shape[1],B.shape[0]),interpolation=cv2.INTER_LANCZOS4); out=sys.argv[3]
thr=int(sys.argv[5]) if len(sys.argv)>5 else 40
m=np.ones(B.shape[:2],np.uint8)
for b in sys.argv[4].split(';'):
    x0,y0,x1,y1=map(int,b.split(',')); m[y0:y1,x0:x1]=0
g1=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY).astype(np.float32); g2=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY).astype(np.float32)
W=np.eye(2,3,dtype=np.float32)
_,W=cv2.findTransformECC(g1,g2,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),m,5)
R=cv2.warpAffine(R,W,(B.shape[1],B.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
off=np.median(B[m>0].astype(float)-R[m>0].astype(float),0); R=np.clip(R+off,0,255).astype(np.uint8)
D=cv2.GaussianBlur(np.abs(B.astype(int)-R.astype(int)).max(2).astype(np.uint8),(7,7),0)
M=(D>thr).astype(np.uint8)*(1-m)   # only inside the excluded (= moving) boxes
M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(M); K=np.zeros_like(M)
for i in range(1,n):
    if st[i,4]>=6000: K[l==i]=1
cs,_=cv2.findContours(K,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(K,cs,-1,1,-1)
K=cv2.dilate(K,np.ones((11,11),np.uint8))
if len(sys.argv)>6: K=np.clip(K+(cv2.imread(sys.argv[6],0)>128).astype(np.uint8),0,1)
K=K*(1-m)
F=(cv2.GaussianBlur(K.astype(np.float32),(0,0),3)*(1-m))[...,None]
O=(B*(1-F)+R*F).round().astype(np.uint8); cv2.imwrite(out,O); cv2.imwrite(out.replace('.png','-mask.png'),(F[...,0]*255).astype(np.uint8))
d=np.abs(O.astype(int)-B.astype(int)).max(2)
print('shift',np.round(W[:,2],2),'mask px',int(K.sum()),'outside-boxes max diff',int((d*m).max()))
