import cv2, numpy as np
P=cv2.imread('h3a-f2.png')
def marks(img,tag):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY); bg=cv2.medianBlur(g,21)
    dark=((bg.astype(int)-g.astype(int))>20).astype(np.uint8)*255
    full=np.zeros(img.shape[:2],np.uint8)
    for x0,y0,x1,y1 in [(786,1020,814,1066),(808,1088,838,1120)]:
        full[y0:y1,x0:x1]=dark[y0:y1,x0:x1]
    full=cv2.dilate(full,np.ones((5,5),np.uint8)); print(tag,'inpaint px',int((full>0).sum()))
    return cv2.inpaint(img,full,6,cv2.INPAINT_TELEA), full
# H3c: rebuild alpha with the flap taken fully
ed=cv2.imread('h3c-d.png'); H,W=P.shape[:2]
ed=cv2.copyMakeBorder(ed,0,H-ed.shape[0],0,0,cv2.BORDER_REPLICATE)
g1=cv2.cvtColor(ed,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g2=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
m=np.zeros((H,W),np.uint8); m[0:1000,0:200]=255; m[0:1000,870:]=255; m[1450:,:]=255
A=np.eye(2,3,dtype=np.float32)
_,A=cv2.findTransformECC(g2,g1,A,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,400,1e-6),m,5)
w=cv2.warpAffine(ed,A,(W,H),flags=cv2.INTER_LANCZOS4+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
old=cv2.imread('h3c-final.png')
oa=np.abs(old.astype(int)-P.astype(int)).max(axis=2)>0
d=cv2.GaussianBlur(np.abs(w.astype(np.int16)-P.astype(np.int16)).max(axis=2).astype(np.uint8),(0,0),2)
z=np.zeros((H,W),np.uint8); z[600:900,40:360]=255
f=((d>12)&(z>0)).astype(np.uint8)*255
f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
cnts,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
f=np.zeros_like(f); cv2.drawContours(f,[c for c in cnts if cv2.contourArea(c)>300],-1,255,-1)
# previous alpha recovered from the composite is not stored; rebuild: alpha = old where old differs from P
prevM=(oa).astype(np.uint8)*255
M=cv2.bitwise_or(prevM,cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))))
M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
core=cv2.erode(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
alpha=cv2.GaussianBlur(core.astype(np.float32)/255,(0,0),2.5); alpha=np.maximum(alpha,(f>0).astype(np.float32))
alpha[M==0]=0
c=(w*alpha[...,None]+P*(1-alpha[...,None])).round().astype(np.uint8)
c,_=marks(c,'H3c')
b=cv2.imread('h3b-final.png'); b,_=marks(b,'H3b')
for n,img in [('h3b-final2.png',b),('h3c-final2.png',c)]:
    cv2.imwrite(n,img); dd=np.abs(img.astype(int)-P.astype(int)).max(axis=2)
    print(n,'changed %',round(100*(dd>0).mean(),1))
