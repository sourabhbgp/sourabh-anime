"""In-betweens of two registered premultiplied RGBA drawings by bidirectional dense flow."""
import cv2, numpy as np; cv2.setNumThreads(0)
def _g(p):
    a=np.clip(p[...,:3]+np.array([150,190,150],np.float32)*(1-p[...,3:]/255),0,255).astype(np.uint8); return cv2.cvtColor(a,cv2.COLOR_RGB2GRAY)
def flows(a,b,scale=.5,smooth=6):
    h,w=a.shape[:2]; s=(int(w*scale),int(h*scale)); ga,gb=[cv2.resize(_g(x),s,interpolation=cv2.INTER_AREA) for x in (a,b)]
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setPatchSize(12); d.setPatchStride(4); d.setVariationalRefinementIterations(8)
    def f(x,y):
        v=d.calc(x,y,None); v=cv2.GaussianBlur(v,(0,0),smooth*scale); return cv2.resize(v,(w,h))/scale
    return f(ga,gb),f(gb,ga)
def mid(a,b,F,t):
    """t 0..1 from a to b"""
    if t<=0: return a
    if t>=1: return b
    t=float(t)
    h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); fa,fb=F
    wa=cv2.remap(a,X-t*fa[...,0],Y-t*fa[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); wb=cv2.remap(b,X-(1-t)*fb[...,0],Y-(1-t)*fb[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    u=min(max((t-.25)/.5,0),1); u=u*u*(3-2*u); return wa*(1-u)+wb*u
