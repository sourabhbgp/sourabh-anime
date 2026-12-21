"""Papa's head in E3: in-between drawings neutral > chin and chin > smile by optical flow (each drawing warped part way, then
mixed), only inside his head box; the rest is the still's own pixels."""
import cv2,numpy as np
F='board/frames/S2-E3b-'; W='video/s2r3b/work/'
def mk(a,b,ts,name):
    A=cv2.imread(F+a+'-r1.png');B=cv2.imread(F+b+'-r1.png');x0,y0,x1,y1=230,250,620,680
    a_,b_=A[y0:y1,x0:x1],B[y0:y1,x0:x1];g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,6),(0,0),1.5)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(0);d.setPatchSize(16);d.setVariationalRefinementAlpha(40.)
    f=d.calc(g(a_),g(b_),None);r=d.calc(g(b_),g(a_),None);f=cv2.GaussianBlur(f,(0,0),4);r=cv2.GaussianBlur(r,(0,0),4)
    yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32);print(name,'max flow',np.abs(f).max())
    m=(np.abs(a_.astype(int)-b_).max(2)>8).astype(np.uint8);m=cv2.dilate(m,np.ones((9,9),np.uint8));m=cv2.GaussianBlur(m.astype(np.float32),(7,7),1.5)[...,None]
    for t in ts:
        wa=cv2.remap(a_,xx-t*f[...,0],yy-t*f[...,1],cv2.INTER_CUBIC,borderMode=1).astype(float);wb=cv2.remap(b_,xx-(1-t)*r[...,0],yy-(1-t)*r[...,1],cv2.INTER_CUBIC,borderMode=1).astype(float)
        k=np.clip((t-.5)*3+.5,0,1);o=A.copy().astype(float);o[y0:y1,x0:x1]=a_*(1-m)+(wa*(1-k)+wb*k)*m
        cv2.imwrite(f'{W}src2x/{name}-{int(t*100)}.png',o.clip(0,255).round().astype(np.uint8))
mk('base','papa-chin',[.33,.67],'papa-nc');mk('papa-chin','papa-smile',[.5],'papa-cs')
