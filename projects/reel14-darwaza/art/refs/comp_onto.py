import cv2, numpy as np, sys
# usage: comp_onto.py base edit out mode [x0 y0 x1 y1]   mode=box (diff inside box) | sil (whole-figure silhouette)
base=cv2.imread(sys.argv[1]); ed=cv2.imread(sys.argv[2]); outp=sys.argv[3]; mode=sys.argv[4]
H,W=base.shape[:2]
if abs(ed.shape[0]-H)>3: 
    ed=cv2.resize(ed,(W,round(ed.shape[0]*W/ed.shape[1])),interpolation=cv2.INTER_LANCZOS4)
ed=cv2.copyMakeBorder(ed,0,max(0,H-ed.shape[0]),0,0,cv2.BORDER_REPLICATE)[:H,:W]
g1=cv2.cvtColor(ed,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g2=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
m=np.full((H,W),255,np.uint8)
if mode=='box':
    x0,y0,x1,y1=map(int,sys.argv[5:9]); m[max(0,y0-60):y1+60,max(0,x0-60):x1+60]=0
else:
    z=list(map(int,sys.argv[5:9])); m[z[1]:z[3],z[0]:z[2]]=0
A=np.eye(2,3,dtype=np.float32)
cc,A=cv2.findTransformECC(g2,g1,A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,400,1e-6),m,5)
w=cv2.warpAffine(ed,A,(W,H),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
d=cv2.GaussianBlur(np.abs(w.astype(np.int16)-base.astype(np.int16)).max(axis=2).astype(np.uint8),(0,0),3)
print(outp,'ecc',round(cc,4),'bg diff mean',round(float(d[m>0].mean()),2))
M=(d>30).astype(np.uint8)*255
zone=np.zeros((H,W),np.uint8)
if mode=='box': zone[y0:y1,x0:x1]=255
else: zone[z[1]:z[3],z[0]:z[2]]=255
M=cv2.bitwise_and(M,zone)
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
