"""S5-1a: shoulders up on the snap, and drawing back: flow in-betweens of two stills (morph.py), with the door, frame and chair kept as the still's own pixels."""
import sys; sys.path.insert(0,'video/s5r1/work'); import cv2,numpy as np,morph as m
F,O=m.F,m.O; el=lambda r:cv2.getStructuringElement(2,(2*r+1,2*r+1))
def go(a,b,ts,tag,x0=925):
    A,B=cv2.imread(F+a+'.png'),cv2.imread(F+b+'.png'); m.pair(a,b,ts,(14,10,64,48),7); H,W=A.shape[:2]
    def hair(X):
        v=X.max(2); dk=((v<92)&(X[...,2].astype(int)-X[...,0]<14)).astype(np.uint8); h=cv2.morphologyEx(dk,cv2.MORPH_OPEN,el(7)); h=cv2.dilate(h,el(14))&dk; return cv2.dilate(h,el(9))
    ha,hb=hair(A),hair(B); room=np.where(ha[...,None]>0,B,A); agree=1-(ha&hb)
    for t in ts:
        w=cv2.imread(f'{O}{a}-{b}-{round(t*100):02d}.png'); v=w.max(2); dk=((v<92)&(w[...,2].astype(int)-w[...,0]<14)).astype(np.uint8); him=cv2.morphologyEx(dk,cv2.MORPH_OPEN,el(7)); him=cv2.dilate(him,el(14))&dk; him=cv2.dilate(him,el(3))
        z=np.zeros((H,W),np.uint8); z[420:960,x0:1230]=1; k=cv2.GaussianBlur((agree&z&(1-him)).astype(np.float32),(0,0),.8)[...,None]; o=w*(1-k)+room*k; cv2.imwrite(f'{O}{tag}{round(t*100):02d}.png',o.round().astype(np.uint8),[16,1])
if sys.argv[1]=='snap': go('1a-1','1a-5',[.4,.75],'v')
else: go('1a-8','1a-9',[.2,.6,.85],'w')
