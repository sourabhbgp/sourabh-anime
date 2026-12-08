"""featpaste.py key.png target.png out.png kx0,ky0,kx1,ky1 fx0,fy0,fx1,fy1[+...]
Register the key's face box onto the target's (ECC affine, searched from the target's matching place), then paste only the
feature boxes (eyes/brows, mouth) of the key, feathered. Prints scale/rotation of the fit."""
import sys,cv2,numpy as np
K=cv2.imread(sys.argv[1]); T=cv2.imread(sys.argv[2]); out=sys.argv[3]
kx0,ky0,kx1,ky1=map(int,sys.argv[4].split(','))
feats=[tuple(map(int,b.split(','))) for b in sys.argv[5].split('+')]
g=lambda a:cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),1.5)
tpl=g(K)[ky0:ky1,kx0:kx1]
# coarse: template match the key face in the target
res=cv2.matchTemplate(g(T),tpl,cv2.TM_CCOEFF_NORMED); _,mv,_,loc=cv2.minMaxLoc(res); print('match',round(mv,3),loc)
W=np.array([[1,0,loc[0]-kx0],[0,1,loc[1]-ky0]],np.float32)   # key -> target
m=np.zeros(K.shape[:2],np.uint8); m[ky0:ky1,kx0:kx1]=1
try:
    # find W with T(W*x) ~ K(x) over the key face box
    _,W=cv2.findTransformECC(g(K),g(T),W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-6),m,1)
except cv2.error as e: print('ecc fail',e)
s=np.sqrt(abs(np.linalg.det(W[:,:2]))); print('scale %.3f rot %.1f deg shift'%(s,np.degrees(np.arctan2(W[1,0],W[0,0]))),W[:,2].round(1))
# warp the key into target coords
Wi=cv2.invertAffineTransform(W)
Kw=cv2.warpAffine(K,Wi,(T.shape[1],T.shape[0]),flags=cv2.INTER_LANCZOS4)
M=np.zeros(K.shape[:2],np.float32)
for x0,y0,x1,y1 in feats: cv2.ellipse(M,((x0+x1)//2,(y0+y1)//2),((x1-x0)//2,(y1-y0)//2),0,0,360,1,-1)
M=cv2.GaussianBlur(M,(0,0),6)
Mw=cv2.warpAffine(M,Wi,(T.shape[1],T.shape[0]))[...,None]
# tone: match the key's skin to the target's around the features
ring=(cv2.dilate((Mw[...,0]>0.05).astype(np.uint8),np.ones((31,31)))>0)&(Mw[...,0]<0.05)
off=np.median(T[ring].astype(float)-Kw[ring].astype(float),0); Kw=np.clip(Kw+off,0,255)
O=T*(1-Mw)+Kw*Mw
cv2.imwrite(out,O.round().astype(np.uint8)); print(out,'tone off',off.round(1))
