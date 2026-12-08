import cv2,numpy as np,sys
# armover.py base raw out zone : register raw to base; paste raw where skin/gold in raw OR in base (within zone)
B=cv2.imread(sys.argv[1]); R=cv2.imread(sys.argv[2]); out=sys.argv[3]; x0,y0,x1,y1=map(int,sys.argv[4].split(','))
if R.shape!=B.shape: R=cv2.resize(R,(B.shape[1],B.shape[0]),interpolation=cv2.INTER_LANCZOS4)
Z=np.zeros(B.shape[:2],np.uint8); Z[y0:y1,x0:x1]=1
g1=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY).astype(np.float32); g2=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY).astype(np.float32)
W=np.eye(2,3,dtype=np.float32)
_,W=cv2.findTransformECC(g1,g2,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),(1-Z).astype(np.uint8),5)
R=cv2.warpAffine(R,W,(B.shape[1],B.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def skin(I):
    h,s,v=cv2.split(cv2.cvtColor(I,cv2.COLOR_BGR2HSV))
    m=(((h>=8)&(h<=32)&(s>60)&(v>140))).astype(np.uint8)*Z
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>4000: k[l==i]=1
    cs,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(k,cs,-1,1,-1); return k
M=np.clip(skin(R)+skin(B),0,1); M=cv2.dilate(M,np.ones((15,15),np.uint8))*Z
F=(cv2.GaussianBlur(M.astype(np.float32),(0,0),3)*Z)[...,None]
O=(B*(1-F)+R*F).round().astype(np.uint8); cv2.imwrite(out,O); cv2.imwrite(out.replace('.png','-mask.png'),(F[...,0]*255).astype(np.uint8))
print('shift',np.round(W[:,2],2),'outside max',int((np.abs(O.astype(int)-B.astype(int)).max(2)*(1-Z)).max()))
