"""the same travelling wave as guides23.py (A3), as a starting flow between two wind drawings, at KW x KH * scale"""
import cv2, numpy as np
def fields(n=5):
    X,Y=np.meshgrid(np.arange(941,dtype=np.float32),np.arange(1672,dtype=np.float32))
    E=np.array([(300,330),(285,420),(135,500),(130,580),(185,690),(245,780),(330,880),(430,970),(480,1050),(495,1120),(475,1210),(410,1300),(290,1380),(150,1450),(0,1535)],np.int32)
    lm=np.full(X.shape,255,np.uint8); cv2.polylines(lm,[E],False,0,1); dist=cv2.distanceTransform(lm,cv2.DIST_L2,5); m3=np.exp(-(dist/170)**2)*np.clip((Y-430)/200,0,1)
    m3c=np.clip((250-X)/200,0,1)*np.clip(1-np.abs(Y-200)/170,0,1); out=[]
    for i in range(n):
        p=i/n*2*np.pi; W=lambda q:np.sin(q-p)-np.sin(q); q=Y/620*2*np.pi
        out.append(np.dstack([m3*46*W(q),m3*20*W(q+1.2)+m3c*20*W(X/60)]).astype(np.float32))
    return out,X,Y
def init(da,db,X,Y,size):
    """flow p(in a) -> p'(in b)"""
    qx,qy=X-da[...,0],Y-da[...,1]; px,py=qx.copy(),qy.copy()
    for _ in range(12):
        d=cv2.remap(db,px,py,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); px,py=qx+d[...,0],qy+d[...,1]
    w,h=size; return cv2.resize(np.dstack([px-X,py-Y]),(w,h))*np.array([w/941,h/1672],np.float32)
from flow2 import _g
def flows_init(a,b,ia,ib,smooth=9,scale=.5):
    """DIS on the pair after the known wave is taken out, then the wave added back"""
    h,w=a.shape[:2]; s=(int(w*scale),int(h*scale)); cl=cv2.createCLAHE(3,(12,12)); ga,gb=[cl.apply(cv2.resize(_g(x),s,interpolation=cv2.INTER_AREA)) for x in (a,b)]
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setPatchSize(12); d.setPatchStride(4); d.setVariationalRefinementIterations(8)
    X,Y=np.meshgrid(np.arange(s[0],dtype=np.float32),np.arange(s[1],dtype=np.float32))
    def f(x,y,i):
        i=i.astype(np.float32); yw=cv2.remap(y,X+i[...,0],Y+i[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        r=d.calc(x,yw,None); m=np.hypot(r[...,0],r[...,1]); r=r*np.clip(22/np.maximum(m,1e-3),0,1)[...,None]; r=cv2.GaussianBlur(cv2.medianBlur(r.astype(np.float32),5),(0,0),smooth*scale)
        t=cv2.remap(i,X+r[...,0],Y+r[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)+r; return cv2.resize(t,(w,h))/scale
    return f(ga,gb,ia),f(gb,ga,ib)
