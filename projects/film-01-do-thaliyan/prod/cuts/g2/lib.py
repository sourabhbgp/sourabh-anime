"""G2 shared helpers: register a Codex edit on its plate, match its colour, cut a cel matte by difference from the plate.
Copied in spirit from prod/pilots/s1-06/work (reg.py, frames.py). Nothing is warped: whole-image shift only."""
import numpy as np, os, subprocess
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
BIN=os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD=os.path.expanduser('~/tools/realesrgan/models')
def load(p,size=None):
    im=Image.open(p).convert('RGB')
    if size and im.size!=tuple(size): im=im.resize(size,Image.LANCZOS)
    return np.asarray(im,np.float32)
def save(a,p,q=None):
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    im.save(p,quality=q) if q else im.save(p)
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
def blur(a,s): return ndi.gaussian_filter(a,(s,s,0) if a.ndim==3 else s)
def pshift(a,b):
    A=np.fft.fft2(a-a.mean()); B=np.fft.fft2(b-b.mean()); R=A*np.conj(B); R/=np.abs(R)+1e-6; r=np.fft.ifft2(R).real
    y,x=np.unravel_index(r.argmax(),r.shape)
    def sub(v,i,n):
        l,c,rr=v[(i-1)%n],v[i],v[(i+1)%n]; return (l-rr)/(2*(l-2*c+rr)+1e-9)
    dy=y+sub(r[:,x],y,r.shape[0]); dx=x+sub(r[y,:],x,r.shape[1])
    if dy>r.shape[0]/2: dy-=r.shape[0]
    if dx>r.shape[1]/2: dx-=r.shape[1]
    return float(dx),float(dy),float(r.max())
def move(a,dx,dy): return np.stack([ndi.shift(a[...,c],(dy,dx),order=3,mode='nearest') for c in range(3)],-1)
def register(X,N,blocks,verbose=''):
    """shift X so its static blocks sit on N. Returns shifted X and the per-block shifts."""
    r=[pshift(lum(N)[y0:y1,x0:x1],lum(X)[y0:y1,x0:x1]) for x0,y0,x1,y1 in blocks]
    good=[v for v in r if abs(v[0])<12 and abs(v[1])<12] or r
    dx,dy=float(np.median([v[0] for v in good])),float(np.median([v[1] for v in good]))
    if verbose: print(verbose,'shift %.2f %.2f'%(dx,dy),' '.join('(%.1f %.1f)'%(v[0],v[1]) for v in r))
    return move(X,dx,dy),(dx,dy)
def calib(X,N,blocks):
    """per-channel linear colour match of X to N, fitted on low-pass static blocks."""
    lpN,lpX=blur(N,4),blur(X,4); o=X.copy()
    for c in range(3):
        x=np.concatenate([lpX[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in blocks]); y=np.concatenate([lpN[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in blocks])
        p=np.polyfit(x,y,1); o[...,c]=np.clip(X[...,c]*p[0]+p[1],0,255)
    return o
def dm(a,b,s=2.5): return np.abs(blur(a,s)-blur(b,s)).max(2)
def poly(pts,shape,f=0):
    m=Image.new('L',(shape[1],shape[0]),0); ImageDraw.Draw(m).polygon([tuple(p) for p in pts],fill=255)
    m=np.asarray(m,np.float32)/255
    return np.clip(ndi.gaussian_filter(m,f),0,1) if f else m
def box(b,shape,f=0):
    x0,y0,x1,y1=b; return poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],shape,f)
def celmatte(X,N,region,t_soft=14,t_sharp=30,minsize=500,close=14,grow=2,feather=1.6,largest=False):
    """character matte = where the edit differs from the plate, inside region (bool or 0..1 array)."""
    c=((dm(X,N)>t_soft)|(dm(X,N,1.0)>t_sharp))&(region>0.5)
    c=ndi.binary_closing(c,iterations=2); lab,k=ndi.label(c)
    if k:
        sz=ndi.sum(c,lab,range(1,k+1)); c=np.isin(lab,1+np.where(sz>minsize)[0])
    p=close+4
    c=ndi.binary_fill_holes(ndi.binary_closing(np.pad(c,p),iterations=close)[p:-p,p:-p]); c=ndi.binary_opening(c,iterations=2)
    if largest:
        lab,k=ndi.label(c); c=lab==1+int(np.argmax(ndi.sum(c,lab,range(1,k+1))))
    c=ndi.binary_dilation(c,iterations=grow)&(region>0.5) if grow else c
    return np.clip(ndi.gaussian_filter(c.astype(np.float32),feather),0,1)
def mix(a,b,m): return a*(1-m[...,None])+b*m[...,None]
def bbox(m,pad=8,mult=4):
    ys,xs=np.where(m>0.004); x0,y0,x1,y1=xs.min()-pad,ys.min()-pad,xs.max()+pad,ys.max()+pad
    H,W=m.shape; x0=max(0,x0//mult*mult); y0=max(0,y0//mult*mult); x1=min(W,-(-x1//mult)*mult); y1=min(H,-(-y1//mult)*mult)
    return [int(x0),int(y0),int(x1),int(y1)]
def rgba(X,m,b,p):
    x0,y0,x1,y1=b
    Image.fromarray(np.dstack([np.clip(X[y0:y1,x0:x1],0,255).astype(np.uint8),(np.clip(m[y0:y1,x0:x1],0,1)*255).astype(np.uint8)]),'RGBA').save(p)
def esrgan(src,dst):
    subprocess.run([BIN,'-i',src,'-o',dst,'-m',MOD,'-n','realesr-animevideov3','-s','2'],check=True,capture_output=True)
def sheet(items,boxc,scale,cols,p,label=True):
    """contact strip of crops (for full-size self-checks)."""
    x0,y0,x1,y1=boxc; w,h=int((x1-x0)*scale),int((y1-y0)*scale); rows=(len(items)+cols-1)//cols
    s=Image.new('RGB',(cols*w,rows*h),(255,0,255)); d=ImageDraw.Draw(s)
    for i,(name,a) in enumerate(items):
        im=a if isinstance(a,Image.Image) else Image.fromarray(np.clip(a,0,255).astype(np.uint8))
        s.paste(im.crop(boxc).resize((w,h),Image.LANCZOS),((i%cols)*w,(i//cols)*h))
        if label: d.text(((i%cols)*w+6,(i//cols)*h+4),str(name),fill=(255,255,0))
    s.save(p,quality=90)
