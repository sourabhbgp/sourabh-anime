"""S2-03 room plate from the approved S2-hall-left: bat at 19 % across, 15.5 % down, soft; table from 71 %."""
import cv2,numpy as np
F='../frames/'; H,W=1672,941; z=1.35
r=cv2.imread(F+'S2-hall-left.png').astype(np.float32)
room=cv2.warpAffine(r,np.float32([[z,0,179-155*z],[0,z,259-355*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); room=cv2.GaussianBlur(room,(0,0),3.2)
t=cv2.imread(F+'S2-hall-right.png').astype(np.float32); wood=cv2.resize(t[1206:1560,170:780],(W,H-1190),interpolation=cv2.INTER_CUBIC); im=room.copy(); im[1190:]=wood; im[1187:1191]*=.35
cv2.imwrite('plate-03.png',np.clip(im,0,255).astype(np.uint8)); cv2.imwrite('room-03.png',np.clip(room,0,255).astype(np.uint8))
l=cv2.imread(F+'S1-lead.png').astype(np.float32)[90:783,1218:1668]; s=1.66; l=cv2.resize(l,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
d=(np.abs(l-l[5,5]).max(2)>16).astype(np.uint8); c,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); d[:]=0; cv2.drawContours(d,[max(c,key=cv2.contourArea)],-1,1,-1)
x0=int(414-(1465-1218)*s); y0=int(635-(400-90)*s); L=im.copy()
ys,xs=np.nonzero(d); X=xs+x0; Y=ys+y0; ok=(X>=0)&(X<W)&(Y>=0)&(Y<1190); L[Y[ok],X[ok]]=l[ys[ok],xs[ok]]
b=cv2.imread(F+'S2-cup.png').astype(np.float32)[280:740,1105:1635]; b=cv2.resize(b,(330,190)); dm=(np.abs(b-b[2,2]).max(2)>16); bx,by=120,1150; s_=L[by:by+190,bx:bx+330]; s_[dm]=b[dm]
cv2.imwrite('layout-03.png',np.clip(L,0,255).astype(np.uint8))
