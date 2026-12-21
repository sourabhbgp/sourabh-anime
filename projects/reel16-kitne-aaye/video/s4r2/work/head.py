"""Her head turn, in-betweens: one smooth field over her whole head (fitted on lines that agree both ways), one drawing's lines only. head.py A B x0 y0 x1 y1 t.."""
import sys; sys.path.insert(0,'video/s4r2/work'); from unit import *
a,b=sys.argv[1:3]; X=[float(v)/100 for v in sys.argv[3:7]]; A,B=rd(a),rd(b); H,Wd=A.shape[:2]
z=np.zeros((H,Wd),np.uint8); cx,cy,rx,ry=(X[0]+X[2])/2*Wd,(X[1]+X[3])/2*H,(X[2]-X[0])/2*Wd,(X[3]-X[1])/2*H
cv2.ellipse(z,(int(cx),int(cy)),(int(rx),int(ry)),0,0,360,255,-1)
print(a,b); fA,fB=field(A,B,z,z,smooth=3.),field(B,A,z,z,smooth=3.)
d=(np.abs(A.astype(int)-B).max(2)>8).astype(np.uint8)&(z>0); d=cv2.morphologyEx(cv2.dilate(cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((9,9),np.uint8)),cv2.MORPH_CLOSE,np.ones((61,61),np.uint8))
M=cv2.GaussianBlur(d.astype(np.float32),(0,0),4)[...,None]; fall=cv2.GaussianBlur(cv2.erode(d,np.ones((25,25),np.uint8)).astype(np.float32),(0,0),12)[...,None]
for t in [float(v) for v in sys.argv[7:]]:
    S,f,s=(A,fA,t) if t<=.5 else (B,fB,1-t); u,v=back(f*fall,s); w=cv2.remap(S,u,v,cv2.INTER_CUBIC,borderMode=1); o=S*(1-M)+w*M
    cv2.imwrite(W+f'mid/{a}-{b}-{round(t*100):02d}.png',o.clip(0,255).round().astype(np.uint8))
