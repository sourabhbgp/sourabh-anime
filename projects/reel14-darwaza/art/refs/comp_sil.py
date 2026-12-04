import cv2, numpy as np, sys
base=cv2.imread(sys.argv[1]); ed=cv2.imread(sys.argv[2]); outp=sys.argv[3]
H,W=base.shape[:2]; ed=cv2.copyMakeBorder(ed,0,max(0,H-ed.shape[0]),0,max(0,W-ed.shape[1]),cv2.BORDER_REPLICATE)[:H,:W]
g1=cv2.cvtColor(ed,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g2=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
m=np.zeros((H,W),np.uint8); m[0:1000,0:200]=255; m[0:1000,870:]=255; m[1450:,:]=255
A=np.eye(2,3,dtype=np.float32)
cc,A=cv2.findTransformECC(g2,g1,A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,400,1e-6),m,5)
w=cv2.warpAffine(ed,A,(W,H),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
d=cv2.GaussianBlur(np.abs(w.astype(np.int16)-base.astype(np.int16)).max(axis=2).astype(np.uint8),(0,0),3)
print(outp,'ecc',round(cc,4),np.round(A,4).tolist())
M=(d>30).astype(np.uint8)*255
M=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
n,lab,st,_=cv2.connectedComponentsWithStats(M); k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); M=(lab==k).astype(np.uint8)*255
# fill every hole not connected to the background seeds (holes open to the top edge included)
inv=cv2.bitwise_not(M); ff=inv.copy(); fm=np.zeros((H+2,W+2),np.uint8)
for s in [(5,H-5),(W-5,H-5),(5,400),(W-5,400),(5,5),(W-5,5)]:
    if ff[s[1],s[0]]==255: cv2.floodFill(ff,fm,s,128)
M=np.where(ff==128,0,255).astype(np.uint8)
M=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
alpha=cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),3)
out=(w*alpha[...,None]+base*(1-alpha[...,None])).round().astype(np.uint8)
cv2.imwrite(outp,out)
print('  max diff outside matte',int(np.abs(out.astype(int)-base.astype(int)).max(axis=2)[alpha<1e-3].max()),'matte %',round(100*(alpha>0.01).mean(),1))
ov=out.copy(); e=cv2.Canny(M,50,150); e=cv2.dilate(e,None); ov[e>0]=(0,0,255)
cv2.imwrite(outp.replace('.png','-ov.png'),cv2.resize(ov,None,fx=0.4,fy=0.4))
