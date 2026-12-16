# mouth / eye drawings -> registered, skin-matched, feathered patches on the locked heads (method of video/hook/work/layers.py)
import cv2,numpy as np,os
from mkjobs1 import B
W='video/s1/workB/'; rd=lambda p:cv2.imread(p).astype(np.float32)
def patch(name,key,shapes,feather=1.2,src=None):
    f,(x,y,X,Y)=B[key]; base=rd(f); bs=base[y:Y,x:X]; st=cv2.resize(rd(src or W+f'out/{name}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA)
    yy,xx=np.mgrid[y:Y,x:X].astype(np.float32); core=np.zeros(bs.shape[:2],np.float32)
    for cx,cy,rx,ry,ang in shapes:
        t=np.deg2rad(ang); u=(xx-cx)*np.cos(t)+(yy-cy)*np.sin(t); v=-(xx-cx)*np.sin(t)+(yy-cy)*np.cos(t); core=np.maximum(core,((np.abs(u/rx)**2.6+np.abs(v/ry)**2.6)<1).astype(np.float32))
    g=lambda a:cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY); still=(cv2.dilate(core,np.ones((9,9)))==0).astype(np.uint8)
    cc,M=cv2.findTransformECC(g(bs),g(st),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-6),still,5)
    st=cv2.warpAffine(st,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    ring=(cv2.dilate(core,np.ones((9,9)))>0)&(core==0); lum=bs.mean(2); ring&=lum>np.median(lum[ring])-25; off=np.median(bs[ring],0)/np.median(st[ring],0)
    sk=np.clip(((st[...,2]-st[...,0])/np.maximum(st[...,2],1)-.2)/.2,0,1)*(st[...,2]>150); sk=cv2.GaussianBlur(sk.astype(np.float32),(0,0),.8)[:,:,None]; st=st*(1+(off-1)*sk)
    r=np.abs(st-bs).max(2)[ring]; print(f'{name} ecc {cc:.4f} shift {M[:,2].round(1)} skin {off.round(3)} ring p90 {np.percentile(r,90):.0f} max {r.max():.0f}')
    m=cv2.GaussianBlur(cv2.erode(core,np.ones((2,2))),(0,0),feather)*(cv2.dilate(core,np.ones((5,5)))>0)
    return dict(box=np.array((x,y,X,Y)),img=st,m=m)
def put(im,d,k=1.):
    x,y,X,Y=d['box']; m=d['m'][:,:,None]*k; im[y:Y,x:X]=im[y:Y,x:X]*(1-m)+d['img']*m; return im
