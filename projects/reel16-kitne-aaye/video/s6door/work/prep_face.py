"""In-betweens of the listening face -> smile (2-02 to 2-03, flow, only the differing face region) and the half blink (2-06 to 2-08). work/mid/."""
import cv2, numpy as np
F='board/frames/S6-'; O='video/s6door/work/mid/'; rd=lambda n:cv2.imread(F+n+'.png')
def flow(a,b,sm):
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,6),(0,0),2.5); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setPatchSize(16); d.setPatchStride(4); d.setVariationalRefinementAlpha(40.); d.setVariationalRefinementIterations(10)
    return cv2.GaussianBlur(d.calc(g(a),g(b),None),(0,0),sm)
def pair(a,b,ts,box,names,sm=4):
    A,B=rd(a),rd(b); x0,y0,x1,y1=box; p,q=A[y0:y1,x0:x1],B[y0:y1,x0:x1]; f,r=flow(p,q,sm),flow(q,p,sm); yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32)
    m=(np.abs(p.astype(int)-q).max(2)>6).astype(np.uint8); m=cv2.morphologyEx(cv2.dilate(m,np.ones((9,9),np.uint8)),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]
    for t,n in zip(ts,names):
        w,base=(cv2.remap(p,xx-t*f[...,0],yy-t*f[...,1],cv2.INTER_CUBIC,borderMode=1),p) if t<=.5 else (cv2.remap(q,xx-(1-t)*r[...,0],yy-(1-t)*r[...,1],cv2.INTER_CUBIC,borderMode=1),q)
        o=A.copy(); o[y0:y1,x0:x1]=(base*(1-m)+w*m).round().clip(0,255).astype(np.uint8); cv2.imwrite(O+n+'.png',o,[1,1])
pair('2-02','2-03',[.3,.7],(460,540,800,1010),['sm35','sm65']); pair('2-06','2-08',[.4],(560,640,740,800),['2-08h'],3)
