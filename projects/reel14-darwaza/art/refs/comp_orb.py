import cv2, numpy as np, sys
# comp_orb.py base edit out zx0 zy0 zx1 zy1 [thr]  : ORB affine (any size) + ECC refine, silhouette matte in zone
base=cv2.imread(sys.argv[1]); ed=cv2.imread(sys.argv[2]); outp=sys.argv[3]; z=list(map(int,sys.argv[4:8])); thr=int(sys.argv[8]) if len(sys.argv)>8 else 30
H,W=base.shape[:2]
g1=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY); g2=cv2.cvtColor(ed,cv2.COLOR_BGR2GRAY)
zone=np.zeros((H,W),np.uint8); zone[z[1]:z[3],z[0]:z[2]]=255
orb=cv2.ORB_create(6000); k1,d1=orb.detectAndCompute(g1,cv2.bitwise_not(zone) if zone.mean()<200 else None); k2,d2=orb.detectAndCompute(g2,None)
m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(d2,d1)
src=np.float32([k2[x.queryIdx].pt for x in m]); dst=np.float32([k1[x.trainIdx].pt for x in m])
A,inl=cv2.estimateAffine2D(src,dst,ransacReprojThreshold=2.5)
w=cv2.warpAffine(ed,A,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
# ECC refine on warped
mk=cv2.bitwise_not(zone); B=np.eye(2,3,dtype=np.float32)
try:
    cc,B=cv2.findTransformECC(g1.astype(np.float32)/255,cv2.cvtColor(w,cv2.COLOR_BGR2GRAY).astype(np.float32)/255,B,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-6),mk,5)
    w=cv2.warpAffine(w,B,(W,H),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
except cv2.error as e: cc=-1
d=cv2.GaussianBlur(np.abs(w.astype(np.int16)-base.astype(np.int16)).max(axis=2).astype(np.uint8),(0,0),3)
print(outp,'inliers',int(inl.sum()),'ecc',round(float(cc),4),'bg diff',round(float(d[mk>0].mean()),2))
M=(d>thr).astype(np.uint8)*255; M=cv2.bitwise_and(M,zone)
M=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))
cnts,_=cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
M=np.zeros_like(M); cv2.drawContours(M,[c for c in cnts if cv2.contourArea(c)>800],-1,255,-1)
M=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
core=cv2.erode(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
alpha=cv2.GaussianBlur(core.astype(np.float32)/255,(0,0),2.5); alpha[M==0]=0; alpha[zone==0]=0
out=(w*alpha[...,None]+base*(1-alpha[...,None])).round().astype(np.uint8)
cv2.imwrite(outp,out); cv2.imwrite(outp.replace('.png','-warp.png'),w); cv2.imwrite(outp.replace('.png','-alpha.png'),(alpha*255).astype(np.uint8))
print('  max diff outside matte',int(np.abs(out.astype(int)-base.astype(int)).max(axis=2)[alpha==0].max()),'matte %',round(100*(alpha>0).mean(),1))
ov=out.copy(); e=cv2.dilate(cv2.Canny(M,50,150),None); ov[e>0]=(0,0,255); cv2.imwrite(outp.replace('.png','-ov.png'),cv2.resize(ov,None,fx=0.4,fy=0.4))
