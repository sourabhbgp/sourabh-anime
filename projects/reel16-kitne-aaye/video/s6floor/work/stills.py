"""Grades the two 2x stills to the colours of S6-3-02 (floor only) and cuts the pyjama layer. Writes S6-5-01.png, S6-5-02.png, pyj.png (BGRA), under.png here."""
import cv2, numpy as np
B='board/work-s65/'; O='video/s6floor/work/'; W,H=1882,3344
def rd(n): im=cv2.imread(B+n+'-2x.png'); return cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC) if im.shape[:2]!=(H,W) else im
def grade(im,tile):                                             # tile = its floor colour now (BGR); target 157,172,197
    f=im.astype(np.float32); s=f.sum(2)+1; q=f/s[...,None]; t=np.float32(tile); t/=t.sum()
    d=np.abs(q-t).sum(2); w=np.clip((.055-d)/.025,0,1)*np.clip((s-90)/120,0,1)*np.clip((655-s)/50,0,1); w[:int(.33*H)]=0
    w=cv2.GaussianBlur(w,(0,0),1.2)[...,None]; g=np.float32([157,172,197])/np.float32(tile); return np.clip(f*(1+(g-1)*w),0,255).astype(np.uint8)
a=grade(rd('floor-2'),(166,177,199)); b=grade(rd('feet-2'),(170.5,180,204))
cv2.imwrite(O+'S6-5-01.png',a); cv2.imwrite(O+'S6-5-02.png',b)
f=b.astype(int); mn,mx=f.min(2),f.max(2); blu=f[...,0]-f[...,2]        # pyjama: pale, not warm
m=((mn>150)&(mx-mn<38)&(blu>-14)).astype(np.uint8); m[int(.47*H):]=0; m[:,int(.31*W):]=0; m[:,:int(.045*W)]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); keep=np.zeros_like(m)
for i in range(1,n):
    if st[i,4]>4000: keep[l==i]=1
m=cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8)); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0); cv2.imwrite(O+'pyj.png',np.dstack([b,(al*255).astype(np.uint8)]))
y0=int(.26*H); hole=cv2.dilate(m,np.ones((7,7),np.uint8)); hole[:y0]=0; u=b.copy(); x1=int(.36*W); y1=int(.49*H)
core=cv2.erode(hole,np.ones((41,41),np.uint8)); u[y0:y1,:x1]=cv2.inpaint(b[y0:y1,:x1],hole[y0:y1,:x1],5,cv2.INPAINT_TELEA); cv2.imwrite(O+'under.png',u)
c=lambda im:cv2.resize(im[1250:1650,60:700],None,fx=1.2,fy=1.2); mm=np.dstack([m*255]*3)
cv2.imwrite(O+'v.png',np.vstack([np.hstack([c(b),c(mm)]),np.hstack([c(u),c(cv2.addWeighted(b,.6,mm,.4,0))])]))
