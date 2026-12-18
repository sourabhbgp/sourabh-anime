"""S2-01 room plate in code from the approved S2-hall-right: horizon 41%, TV edge behind her hair on the right, table edge at 73%."""
import cv2,numpy as np
F='../frames/'; H,W=1672,941
r=cv2.imread(F+'S2-hall-right.png').astype(np.float32); z=1.6; X0=690-402*z; Y0=687-885*z
room=cv2.warpAffine(r,np.float32([[z,0,X0],[0,z,Y0]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
hsv=room.max(2); wall=np.array([105,155,205],np.float32); k=np.clip((95-hsv)/60,0,1)[:,:,None]*.16; room=room*(1-k)+wall*k   # haze on the TV
room[1178:1216]=room[1150:1151]; room=cv2.GaussianBlur(room,(0,0),5.5)
wood=cv2.resize(r[1206:1560,170:780],(W,H-1216),interpolation=cv2.INTER_CUBIC); im=room.copy(); im[1216:]=wood
im[1213:1217]=im[1213:1217]*.35; g=np.linspace(0,1,W)[None,:,None]; im[1217:]*=(.93+.07*g)
cv2.imwrite('plate-01.png',np.clip(im,0,255).astype(np.uint8))
# layout: her head from the sheet (drawing 3), the cup from the cup sheet
m=cv2.imread(F+'S2-mummy-chai.png').astype(np.float32)[180:745,756:1203]; s=1.8; m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
bg=np.array([214,214,223],np.float32); d=np.abs(m-m[5,5]).max(2); a=(d>14).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); 
c,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a[:]=0; cv2.drawContours(a,[max(c,key=cv2.contourArea)],-1,1,-1)
x0=int(.55*W-(982-756)*s); y0=int(602-(440-180)*s); L=im.copy()
yy=min(H,1216)-y0; hh=min(m.shape[0],yy)
for y in range(max(0,-y0),hh):
    for_x=np.arange(m.shape[1])+x0; ok=(for_x>=0)&(for_x<W)&(a[y]>0); L[y+y0,for_x[ok]]=m[y,ok]
L[1216:]=im[1216:]
yr=y0+int((592-180)*s)
body=L[yr-2:1216].copy(); ok=np.zeros((1216-yr+2,W),bool); ok[:,120:910]=1; col=np.zeros_like(body); col[:,:430]=(35,160,235); col[:,430:640]=(95,150,215); col[:,640:]=(100,75,135); body[ok]=col[ok]; L[yr-2:1216]=body
for hx in (300,690): cv2.ellipse(L,(hx,1180),(95,70),0,0,360,(95,160,235),-1); cv2.ellipse(L,(hx,1180),(95,70),0,0,360,(20,20,20),4)
cp=cv2.imread(F+'S2-cup.png').astype(np.float32)[300:664,560:1042]; k=320/376; cp=cv2.resize(cp,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); d=(np.abs(cp-cp[2,2]).max(2)>14).astype(np.uint8); c,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); d[:]=0; cv2.drawContours(d,[max(c,key=cv2.contourArea)],-1,1,-1)
cx=int(.52*W-188*k); cy=1037-int(20*k); h,w=d.shape; s_=L[cy:cy+h,cx:cx+w]; s_[d>0]=cp[d>0]
cv2.imwrite('layout-01a.png',np.clip(L,0,255).astype(np.uint8))
