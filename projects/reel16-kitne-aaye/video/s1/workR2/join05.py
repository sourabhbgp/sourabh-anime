# S1-05, first state: hands round the blade, join cleaned, on the locked plate (bat lowest). Writes out/05-hands.png
import cv2,numpy as np
W='video/s1/workR2/'; S='/private/tmp/claude-501/s/891374620254/scratchpad/'; rd=lambda p:cv2.imread(p).astype(np.float32)
o=rd(W+'in/05-hands0.png'); low=rd(W+'in/05-low.png'); x,y,n=420,960,460; st=cv2.resize(rd(W+'out/05-J.png'),(n,n),interpolation=cv2.INTER_AREA); bs=o[y:y+n,x:x+n]
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6),(0,0),.8); keep=np.ones((n,n),np.uint8); keep[150:300]=0
cc,M=cv2.findTransformECC(g(bs),g(st),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),keep,5); st=cv2.warpAffine(st,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); d=np.abs(st-bs).max(2); print('ecc',cc,M.round(3).tolist(),'p95 outside',np.percentile(d[keep>0],95))
z=cv2.fillPoly(np.zeros((n,n),np.uint8),[np.array([(48,130),(90,120),(230,150),(290,130),(440,70),(452,20),(420,0),(459,0),(459,330),(48,330)],np.int32)],1); m=cv2.GaussianBlur(z.astype(np.float32),(0,0),1.)[:,:,None]
bs[:]=bs*(1-m)+st*m; cv2.imwrite(W+'out/05-hands.png',o.clip(0,255)); cv2.imwrite(S+'j.png',np.hstack([cv2.resize(o[700:1460,300:900],None,fx=1.5,fy=1.5,interpolation=2),cv2.resize(np.repeat(np.abs(o-low).max(2)[700:1460,300:900,None]*3,3,2),None,fx=1.5,fy=1.5)]).clip(0,255))
