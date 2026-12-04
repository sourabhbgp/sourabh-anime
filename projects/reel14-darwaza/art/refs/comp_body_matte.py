import cv2, numpy as np, sys
base_p, edit_p, out_p, tag = sys.argv[1:5]
base=cv2.imread(base_p); ed=cv2.imread(edit_p)
H,W=base.shape[:2]
g1=cv2.cvtColor(ed,cv2.COLOR_BGR2GRAY); g2=cv2.cvtColor(base,cv2.COLOR_BGR2GRAY)
# features from the set only: the upper background band and the stool area
m=np.zeros_like(g2); m[:420,:]=255; m[1000:1600,640:941]=255
orb=cv2.ORB_create(8000)
k1,d1=orb.detectAndCompute(g1,None); k2,d2=orb.detectAndCompute(g2,m)
ms=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(d1,d2),key=lambda x:x.distance)[:1000]
p1=np.float32([k1[x.queryIdx].pt for x in ms]); p2=np.float32([k2[x.trainIdx].pt for x in ms])
A,inl=cv2.estimateAffinePartial2D(p1,p2,ransacReprojThreshold=1.5)
print(tag,'affine',np.round(A,4).tolist(),'inliers',int(inl.sum()))
w=cv2.warpAffine(ed,A,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
d=cv2.GaussianBlur(np.abs(w.astype(np.int16)-base.astype(np.int16)).max(axis=2).astype(np.uint8),(0,0),2)
print(tag,'mean set diff top band',d[:300].mean().round(2),'stool',d[1300:1600,700:941].mean().round(2))
mask=(d>28).astype(np.uint8)*255
# keep only the body zone (her and the chair seat area), never the door, window or the photo/stool
zone=np.zeros((H,W),np.uint8)
cv2.fillPoly(zone,[np.int32([[0,150],[700,150],[720,500],[830,560],[860,1000],[760,1040],[650,1040],[640,1672],[0,1672]])],255)
mask=cv2.bitwise_and(mask,zone)
mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
# fill holes
cnts,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
big=[c for c in cnts if cv2.contourArea(c)>3000]
mask=np.zeros_like(mask); cv2.drawContours(mask,big,-1,255,-1)
mask=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
head=np.zeros_like(mask); head[:640,190:720]=255
wide=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))
mask=cv2.bitwise_or(mask,cv2.bitwise_and(wide,head))
mask=cv2.bitwise_and(mask,zone)
alpha=cv2.GaussianBlur(mask.astype(np.float32)/255,(0,0),2.5)
alpha[zone==0]=0
out=(w*alpha[...,None]+base*(1-alpha[...,None])).round().astype(np.uint8)
cv2.imwrite(out_p,out); cv2.imwrite(out_p.replace('.png','-matte.png'),(alpha*255).astype(np.uint8))
outside=(alpha==0)
print(tag,'max diff outside matte',int(np.abs(out.astype(int)-base.astype(int)).max(axis=2)[outside].max()), 'matte area %',round(100*(alpha>0).mean(),1))
ov=base.copy(); ov[alpha>0.02]=(ov[alpha>0.02]*0.5+np.array([0,0,255])*0.5).astype(np.uint8)
cv2.imwrite(out_p.replace('.png','-overlay.png'),cv2.resize(ov,None,fx=0.5,fy=0.5))
