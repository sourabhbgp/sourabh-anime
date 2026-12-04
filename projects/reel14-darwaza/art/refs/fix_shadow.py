import cv2, numpy as np
P=cv2.imread('h3a-f2.png'); H,W=P.shape[:2]
def warp(f):
    ed=cv2.imread(f); ed=cv2.copyMakeBorder(ed,0,max(0,H-ed.shape[0]),0,0,cv2.BORDER_REPLICATE)[:H]
    g1=cv2.cvtColor(ed,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g2=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    m=np.zeros((H,W),np.uint8); m[0:1000,0:200]=255; m[0:1000,870:]=255; m[1450:,:]=255
    A=np.eye(2,3,dtype=np.float32)
    _,A=cv2.findTransformECC(g2,g1,A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,400,1e-6),m,5)
    return cv2.warpAffine(ed,A,(W,H),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
box=np.zeros((H,W),np.float32); box[1185:1455,590:885]=1
box=cv2.GaussianBlur(box,(0,0),10); box[box<0.003]=0
for cur,ed,out in [('h3b-final2.png','h3b-h.png','h3b-final3.png'),('h3c-final2.png','h3c-d.png','h3c-final3.png')]:
    C=cv2.imread(cur).astype(np.float32); w=warp(ed).astype(np.float32)
    a=box[...,None]; R=(w*a+C*(1-a)).round().astype(np.uint8); cv2.imwrite(out,R)
    print(out,'changed vs cur outside box', int(np.abs(R.astype(int)-C.astype(int)).max(axis=2)[box==0].max()))
