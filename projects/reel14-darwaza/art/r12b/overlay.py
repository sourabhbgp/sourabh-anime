"""overlay.py base raw out [--thr 40] [--zone x0,y0,x1,y1] [--minarea 3000] : register raw to base, paste only the strongly changed object (hand/figure) as a filled feathered mask."""
import sys,argparse,cv2,numpy as np
ap=argparse.ArgumentParser(); ap.add_argument('base'); ap.add_argument('raw'); ap.add_argument('out')
ap.add_argument('--thr',type=int,default=40); ap.add_argument('--zone',default=None); ap.add_argument('--minarea',type=int,default=3000)
ap.add_argument('--grow',type=int,default=4); ap.add_argument('--feather',type=float,default=2); ap.add_argument('--close',type=int,default=15)
a=ap.parse_args()
B=cv2.imread(a.base); R=cv2.imread(a.raw)
if R.shape!=B.shape: R=cv2.resize(R,(B.shape[1],B.shape[0]),interpolation=cv2.INTER_LANCZOS4)
Z=np.zeros(B.shape[:2],np.uint8)
if a.zone: x0,y0,x1,y1=map(int,a.zone.split(',')); Z[y0:y1,x0:x1]=1
else: Z[:]=1
g1=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY).astype(np.float32); g2=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY).astype(np.float32)
W=np.eye(2,3,dtype=np.float32)
try:
    _,W=cv2.findTransformECC(g1,g2,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),(1-Z).astype(np.uint8) if a.zone else None,5)
    R=cv2.warpAffine(R,W,(B.shape[1],B.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
except cv2.error: print('ECC failed')
print('affine shift',round(float(W[0,2]),2),round(float(W[1,2]),2))
out=(1-Z).astype(bool)
off=np.median(B[out].astype(float)-R[out].astype(float),0) if out.any() else np.zeros(3)
R=np.clip(R.astype(float)+off,0,255).astype(np.uint8)
D=cv2.GaussianBlur(np.abs(B.astype(int)-R.astype(int)).max(2).astype(np.uint8),(5,5),0)
M=((D>a.thr)&(Z>0)).astype(np.uint8)
M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((a.close,a.close),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(M); K=np.zeros_like(M)
for i in range(1,n):
    if st[i,4]>=a.minarea: K[l==i]=1
cs,_=cv2.findContours(K,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(K,cs,-1,1,-1)
K=cv2.dilate(K,np.ones((a.grow*2+1,)*2,np.uint8))*Z
F=cv2.GaussianBlur(K.astype(np.float32),(0,0),a.feather)[...,None]
O=(B*(1-F)+R*F).round().astype(np.uint8); cv2.imwrite(a.out,O); cv2.imwrite(a.out.replace('.png','-mask.png'),(F[...,0]*255).astype(np.uint8))
d=np.abs(O.astype(int)-B.astype(int)).max(2); print('changed px',int((d>8).sum()),'outside zone max',int((d*(1-Z)).max()))
