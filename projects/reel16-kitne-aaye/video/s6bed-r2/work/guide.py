"""guide.py: the bat of S5-3-01 (scale .58) laid on top of the quilt in S6-1-02, as a guide for the image edit. Crop = 1254 px square at (150,1560)."""
import cv2, numpy as np
f32=np.float32; O='video/s6bed-r2/work/img/'; A=cv2.imread('video/s6bed/work/fixed/S6-1-02.png'); S=cv2.imread('board/frames/S5-3-01.png'); H,W=A.shape[:2]
CX,CY=100,1560; C=f32([821,2136]); s=.575; an=np.deg2rad(22.); u=f32([np.cos(an),-np.sin(an)]); r=f32([np.sin(an),np.cos(an)])      # u to the handle, r = the bat's own right side (down)
M=np.zeros((2,3),f32); M[:,0]=s*r; M[:,1]=-s*u; M[:,2]=C-M[:,:2]@f32([1006,2271])
P=f32([(114,96),(68,165),(63,955),(265,955),(262,165),(214,96)])/.8+f32([800,2150])
m=np.zeros(S.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P)],255); m=cv2.dilate(m,np.ones((3,3),np.uint8))
q=S.astype(f32); q=np.where(S.max(2,keepdims=True)>70,(q*f32([1.36,1.38,1.33])).clip(0,255),q)
b=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA); a=cv2.GaussianBlur(cv2.warpAffine(m,M,(W,H)).astype(f32)/255,(0,0),.7)[...,None]
o=A.astype(f32); sh=cv2.GaussianBlur(cv2.warpAffine(a[...,0],f32([[1,0,-6],[0,1,16]]),(W,H)),(0,0),2)[...,None]; o=o*(1-sh*.26)
o=o*(1-a)+b*a
at=lambda d,e:tuple((C-u*d+r*e))
F=f32([at(500,-105),at(478,-60),at(486,0),at(470,60),at(492,112),at(560,150),at(700,150),at(720,-60),at(610,-120)]); from scipy.interpolate import splprep,splev
F=np.stack(splev(np.linspace(0,1,200),splprep(np.vstack([F,F[:1]]).T,s=0,per=1)[0]),1); t=np.zeros((H,W),np.uint8); cv2.fillPoly(t,[np.int32(F)],255); t=t[...,None]/255.; o=o*(1-t)+f32([178,160,154])*t; o=o.clip(0,255).astype(np.uint8)
cv2.polylines(o,[np.int32(F[:95])],False,(10,8,8),6,cv2.LINE_AA)
cv2.imwrite(O+'guide.png',o[CY:CY+1254,CX:CX+1254]); cv2.imwrite(O+'c-02.png',A[CY:CY+1254,CX:CX+1254])
b5=S[1400:3344,820:1180]; cv2.imwrite(O+'bat-s5.png',b5)
