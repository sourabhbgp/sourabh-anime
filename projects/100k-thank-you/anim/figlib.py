"""v2 kit for A4/A5/A8/A9: locked-head face patches with flow morphs, pose in-betweens, figure over plate, linear push.
Canvas = 1188x2111 (KW,KH). Run from projects/100k-thank-you."""
import sys; sys.path.insert(0,'anim')
from fxb import *
from flow2 import flows, mid
from reg import register
import cv2; cv2.setNumThreads(0)
def bgr(p): return cv2.imread(p)
def rgbf(a): return a[...,::-1].astype(np.float32)
def emask(size,blobs,feather):
    m=np.zeros((size,size),np.uint8)
    for b in blobs: cv2.ellipse(m,(b[0],b[1]),(b[2],b[3]),b[4] if len(b)>4 else 0,0,360,255,-1)
    return cv2.GaussianBlur(m,(0,0),feather).astype(np.float32)/255
class Face:
    """patches cut from 1:1 codex crops. crop box in 941 px; masks in 1254 crop px. Patch = full-crop rgb + mask; states are blended or flow-morphed inside the mask."""
    def __init__(s,crop,box941,src=941):
        k=KW/src; s.b=[round(v*k) for v in box941]; s.crop=bgr(crop); s.n=s.crop.shape[0]; s.p={}; s.sz=(s.b[2]-s.b[0],s.b[3]-s.b[1]); s.base=rgbf(cv2.resize(s.crop,s.sz,interpolation=cv2.INTER_AREA)); s.cache={}
    def add(s,name,path,boxes,blobs,feather=10,fix=None,tone=True):
        raw=bgr(path); r,cc,w=register(raw,s.crop,boxes)
        if fix: cx,cy,sx,sy,dy=fix; r=cv2.warpAffine(r,np.float32([[sx,0,cx-sx*cx],[0,sy,cy-sy*cy+dy]]),(s.n,s.n),flags=cv2.INTER_CUBIC)
        m=emask(s.n,blobs,feather); ring=(m>.02)&(m<.35); d=np.median(s.crop[ring].astype(float)-r[ring],axis=0) if tone else 0; r=np.clip(r+d,0,255)
        print(name,f'cc {cc:.4f} shift {w[0,2]:.1f},{w[1,2]:.1f} colour {np.round(d,1)} ring {np.abs(s.crop[ring]-r[ring]).mean():.1f}')
        rr=rgbf(cv2.resize(r.astype(np.float32),s.sz,interpolation=cv2.INTER_AREA)); mm=cv2.resize(m,s.sz)[...,None]; s.p[name]=(rr,mm,blobs); return s
    def img(s,name):
        """name None = base crop; returns crop rgb with that patch composited on the approved base"""
        if name is None: return s.base
        r,m,_=s.p[name]; return s.base*(1-m)+r*m
    def morph(s,a,b,t):
        """crop image between two states of the SAME feature"""
        if t<=0 or a==b: return s.img(a)
        if t>=1: return s.img(b)
        return s.img(a)*(1-t)+s.img(b)*t
    def delta(s,im):
        """difference to base: lets several features stack"""
        return im-s.base
    def apply(s,canvas,ims):
        """absolute paste inside one fixed union of every patch mask: no double-resample edges, no flicker"""
        if not hasattr(s,'U'):
            m=np.max([p[1][...,0] for p in s.p.values()],0); s.U=np.clip(cv2.GaussianBlur(cv2.dilate((m>.01).astype(np.float32),np.ones((9,9))),(0,0),3),0,1)[...,None]
        x0,y0,x1,y1=s.b; tot=np.clip(s.base+sum((s.delta(i) for i in ims),np.zeros_like(s.base)),0,255); z=canvas[y0:y1,x0:x1]
        if canvas.shape[2]==4: tot=tot*z[...,3:]/255
        z[...,:3]=z[...,:3]*(1-s.U)+tot*s.U; return canvas
def track(seg,f):
    """seg=[(frame,state)]; returns (prev,state,t): every change takes 2 frames (half way on the first)"""
    cur=seg[0][1]; prev=cur; st=-99
    for a,v in seg:
        if f>=a:
            if v!=cur: prev=cur; st=a
            cur=v
    t=min(1,(f-st+1)/2.0) if st>=0 else 1
    return prev,cur,t
def matte2(a):
    """matte for a figure that wears green cloth: only the pure screen green goes"""
    r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); al=1-np.clip((g-m-70)/110,0,1); al=nd.gaussian_filter(nd.minimum_filter(al,3),.8); out=a.copy(); out[...,1]=np.where((al<.97)&(g-m>45),np.minimum(g,m),g)
    lab,n=nd.label(al>.5); sz=nd.sum(al>.5,lab,range(1,n+1)); keep=nd.maximum_filter(np.isin(lab,[i+1 for i,z in enumerate(sz) if z>400]),7); return np.dstack([out,al*keep*255])
class Pose:
    """two-way in-between of two RGBA premultiplied layers; keep = mask (1 = always from A, e.g. the talking face)"""
    def __init__(s,A,B,keep=None,smooth=8): s.F=flows(A,B,scale=.5,smooth=smooth); s.B=B; s.keep=keep
    def at(s,A,t):
        if t<=0: return A
        t=float(t)
        h,w=A.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); fa,fb=s.F
        # warp A forward: approximate inverse of a smooth field by sampling the flow at the warped place
        gx,gy=X-t*fa[...,0],Y-t*fa[...,1]
        for _ in range(3):
            fx=cv2.remap(fa,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); gx,gy=X-t*fx[...,0],Y-t*fx[...,1]
        wa=cv2.remap(A,gx,gy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        hx,hy=X-(1-t)*fb[...,0],Y-(1-t)*fb[...,1]
        for _ in range(3):
            fx=cv2.remap(fb,hx,hy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); hx,hy=X-(1-t)*fx[...,0],Y-(1-t)*fx[...,1]
        wb=cv2.remap(s.B,hx,hy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) if t<1 else s.B
        u=t*t*(3-2*t)
        if s.keep is not None: u=u*(1-cv2.remap(s.keep,gx,gy,cv2.INTER_LINEAR))[...,None]
        return np.clip(wa*(1-u)+wb*u,0,255)
def affine_to(ref,a,box=None,scale=.5):
    """register drawing a (RGB float) to ref with an affine ECC on box"""
    g=lambda i: cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY),(0,0),2)
    A,B=g(ref),g(a); h,w=A.shape; m=np.zeros((h,w),np.uint8)
    if isinstance(box,np.ndarray): m=(box>.5).astype(np.uint8)*255
    elif box: m[box[1]:box[3],box[0]:box[2]]=255
    else: m[:]=255
    s=lambda i: cv2.resize(i,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA); M=np.eye(2,3,dtype=np.float32)
    try: cc,M=cv2.findTransformECC(s(A).astype(np.float32),s(B).astype(np.float32),M,cv2.MOTION_AFFINE,(3,150,1e-6),s(m),5)
    except cv2.error as e: cc=-1; print('ECC fail')
    M=M.copy(); M[:,2]/=scale; print('reg cc %.4f'%cc,M.round(3).tolist())
    return cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def encode(n,fn,out,procs=4):
    import multiprocessing as mp, fxb
    fxb._FN=fn
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-an','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',out],stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(procs) as pool:
        for x in pool.imap(fxb._run,range(n),chunksize=2): p.stdin.write(x.tobytes())
    p.stdin.close(); p.wait(); print(out,n)
