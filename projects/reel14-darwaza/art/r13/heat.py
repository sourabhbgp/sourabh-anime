"""heat.py out.jpg plate raw [plate raw ...]: registered |raw-plate| heat over the plate, 100 px grid, 300 px wide cells"""
import sys,cv2,numpy as np
cells=[]
a=sys.argv[2:]
for p,r in zip(a[::2],a[1::2]):
    P=cv2.imread(p); R=cv2.imread(r)
    if R is None: continue
    R=cv2.resize(R,(P.shape[1],P.shape[0]),interpolation=cv2.INTER_LANCZOS4)
    g1=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY).astype(np.float32); g2=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY).astype(np.float32)
    W=np.eye(2,3,dtype=np.float32)
    try:
        _,W=cv2.findTransformECC(g1,g2,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,100,1e-5),None,5)
        R=cv2.warpAffine(R,W,(P.shape[1],P.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    except cv2.error: pass
    D=cv2.GaussianBlur(np.abs(P.astype(int)-R.astype(int)).max(2).astype(np.float32),(0,0),3)
    H=(P*0.5).astype(np.uint8); H[...,2]=np.maximum(H[...,2],np.clip(D*4,0,255).astype(np.uint8))
    for x in range(0,P.shape[1],100): cv2.line(H,(x,0),(x,P.shape[0]),(0,255,0),1); cv2.putText(H,str(x),(x+2,30),0,0.8,(0,255,0),2)
    for y in range(0,P.shape[0],100): cv2.line(H,(0,y),(P.shape[1],y),(0,255,0),1); cv2.putText(H,str(y),(2,y-3),0,0.8,(0,255,0),2)
    w=470; c=cv2.resize(H,(w,836))
    cv2.putText(c,r.split('/')[-1][:30],(5,60),0,0.6,(255,255,255),2); cells.append(c)
cv2.imwrite(sys.argv[1],np.hstack(cells))
