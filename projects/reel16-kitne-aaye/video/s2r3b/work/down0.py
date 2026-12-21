"""E3: the arm starts to sink. The approved thumb-up arm (E3b-empty) as one layer, moved straight down as a whole; what it uncovers is the
room from E3b-down2 (no arm there) above the shawl, and the shawl's own colour grown in beside the forearm."""
import cv2,numpy as np
F='board/frames/S2-E3b-';A=cv2.imread(F+'empty-r1.png');B=cv2.imread(F+'down2-r1.png').astype(np.float32);H,Wd=A.shape[:2]
h,s,v=cv2.split(cv2.cvtColor(A,cv2.COLOR_BGR2HSV));K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
sk=((h>6)&(h<22)&(s>85)&(v>170)).astype(np.uint8);z=np.zeros_like(sk);z[1050:2040,480:815]=1;z[1050:1240,:700]=0;sk=cv2.morphologyEx(sk*z,cv2.MORPH_OPEN,K(5))
n,l,st,_=cv2.connectedComponentsWithStats(sk,8);m=np.isin(l,[l[1700,600],l[1140,770],l[1330,700]]).astype(np.uint8)*(l>0)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(21)).astype(np.uint8);f=np.pad(m,1);cv2.floodFill(f,None,(0,0),2);m=(f[1:-1,1:-1]!=2).astype(np.uint8)
ys,xs=np.nonzero(m);print('arm box',xs.min(),ys.min(),xs.max(),ys.max());m=cv2.dilate(m,K(11))
g=lambda x:cv2.GaussianBlur(x.astype(np.float32),(5,5),1)[...,None]
b=(slice(1000,2120),slice(430,900));hole=cv2.dilate(m,K(9));In=A.copy();In[b]=cv2.inpaint(A[b],hole[b],9,cv2.INPAINT_TELEA);In=In.astype(np.float32)
low=np.zeros((H,Wd),np.float32);low[1650:]=1;low[1440:,700:]=1;low=cv2.GaussianBlur(low,(0,0),4)[...,None];fill=B*(1-low)+In*low
for name,dy in (('a',26),('b',62)):
    M=np.float32([[1,0,0],[0,1,dy]]);m2=cv2.warpAffine(m,M,(Wd,H));m2[2070:]=0
    o=A*(1-g(hole))+fill*g(hole);o=o*(1-g(m2))+cv2.warpAffine(A,M,(Wd,H))*g(m2)
    cv2.imwrite(f'video/s2r3b/work/src2x/E3b-down0{name}.png',o.clip(0,255).round().astype(np.uint8))
