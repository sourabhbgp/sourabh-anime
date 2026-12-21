"""In-between drawings of two approved stills by optical flow: below half way only A's own lines, warped; above half way only B's.
Never two drawings mixed (no ghost). Only inside the region where the two stills differ. in-betweens in work/mid/."""
import cv2, numpy as np, os, sys
cv2.setNumThreads(3)
F='board/frames/S4-'; O='video/s4r3/work/mid/'; os.makedirs(O,exist_ok=True)
def flow(a,b,sm):
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),6),(0,0),1.5)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setPatchSize(16); d.setPatchStride(4); d.setVariationalRefinementAlpha(40.); d.setVariationalRefinementIterations(10)
    f=cv2.GaussianBlur(d.calc(g(a),g(b),None),(0,0),sm); return cv2.resize(f,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)*2
def pair(a,b,ts,box=None,sm=5):
    A,B=cv2.imread(F+a+'.png'),cv2.imread(F+b+'.png'); H,W=A.shape[:2]
    x0,y0,x1,y1=[int(v/100*q) for v,q in zip(box or (0,0,100,100),(W,H,W,H))]; a_,b_=A[y0:y1,x0:x1],B[y0:y1,x0:x1]
    f,r=flow(a_,b_,sm),flow(b_,a_,sm); yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32)
    m=(np.abs(a_.astype(int)-b_).max(2)>8).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.morphologyEx(cv2.dilate(m,np.ones((11,11),np.uint8)),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))
    m=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[...,None]; print(a,b,'flow 99%',round(float(np.percentile(np.hypot(f[...,0],f[...,1]),99))),'px',flush=True)
    for t in ts:
        if t<=.5: w=cv2.remap(a_,xx-t*f[...,0],yy-t*f[...,1],cv2.INTER_CUBIC,borderMode=1); base=a_
        else: w=cv2.remap(b_,xx-(1-t)*r[...,0],yy-(1-t)*r[...,1],cv2.INTER_CUBIC,borderMode=1); base=b_
        o=A.copy(); o[y0:y1,x0:x1]=(base*(1-m)+w*m).round().clip(0,255).astype(np.uint8); cv2.imwrite(f'{O}{a}-{b}-{round(t*100):02d}.png',o,[1,1])
J={'2':[('2d','2e'),('2e','2f')],'3':[('3a','3c'),('3c','3d'),('3f','3g'),('3g','3h')],'4':[('4a','4b'),('4b','4e'),('4f','4g')],'5':[('5c','5e')]}
if __name__=='__main__':
    for k in sys.argv[1:]:
        for a,b in J[k]: pair(a,b,[.35,.65])
