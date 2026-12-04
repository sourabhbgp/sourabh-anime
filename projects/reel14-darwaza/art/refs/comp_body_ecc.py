import cv2, numpy as np, sys
base=cv2.imread(sys.argv[1]); ed=cv2.imread(sys.argv[2]); outp=sys.argv[3]
H,W=base.shape[:2]
if ed.shape[:2]!=(H,W): ed=cv2.copyMakeBorder(ed,0,max(0,H-ed.shape[0]),0,max(0,W-ed.shape[1]),cv2.BORDER_REPLICATE)[:H,:W]
g1=cv2.cvtColor(ed,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g2=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
m=np.zeros((H,W),np.uint8); m[100:760,0:190]=255; m[1050:1672,600:941]=255; m[1450:1672,0:941]=255
m[1250:1672,0:520]=0  # feet/saree hem
A=np.eye(2,3,dtype=np.float32)
mf=(m>0).astype(np.float32)
cc,A=cv2.findTransformECC(g2,g1,A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-6),m,5)
print('ecc',round(cc,4),np.round(A,4).tolist())
w=cv2.warpAffine(ed,A,(W,H),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
d=cv2.GaussianBlur(np.abs(w.astype(np.int16)-base.astype(np.int16)).max(axis=2).astype(np.uint8),(0,0),2)
print('set diff door',d[100:760,0:190].mean().round(2),'chair legs',d[1100:1672,620:941].mean().round(2))
mask=(d>28).astype(np.uint8)*255
# body zone: her figure area in both drawings; never the door, window wall or chair legs on the right
zone=np.zeros((H,W),np.uint8)
cv2.fillPoly(zone,[np.int32([[200,0],[760,0],[900,250],[941,480],[941,720],[700,760],[560,900],[520,1300],[560,1672],[0,1672],[0,1300],[60,1000],[200,600]])],255)
mask=cv2.bitwise_and(mask,zone)
mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))
cnts,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
mask=np.zeros_like(mask); cv2.drawContours(mask,[c for c in cnts if cv2.contourArea(c)>3000],-1,255,-1)
mask=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); mask[815:1030,385:600]=255; zone[815:1030,385:600]=255; mask=cv2.bitwise_and(mask,zone)
alpha=cv2.GaussianBlur(mask.astype(np.float32)/255,(0,0),2.5); alpha[zone==0]=0
out=(w*alpha[...,None]+base*(1-alpha[...,None])).round().astype(np.uint8)
cv2.imwrite(outp,out)
print('max diff outside matte',int(np.abs(out.astype(int)-base.astype(int)).max(axis=2)[alpha==0].max()),'matte %',round(100*(alpha>0).mean(),1))
ov=base.copy(); ov[alpha>0.02]=(ov[alpha>0.02]*0.5+np.array([0,0,255])*0.5).astype(np.uint8)
s=np.hstack([out,ov]); cv2.imwrite(outp.replace('.png','-check.png'),cv2.resize(s,None,fx=0.5,fy=0.5))
