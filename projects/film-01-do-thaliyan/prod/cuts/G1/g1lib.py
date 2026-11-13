"""G1 asset tools (after prod/pilots/s1-06/work/frames.py + assets.py): register a drawing to its master, match its tone,
cut the changed region by difference from a reference state, composite on the fixed plate, upscale 2x, save RGBA crops.
Run with: uv run -q --with numpy --with pillow --with scipy python <script> (cwd = projects/film-01-do-thaliyan)."""
import numpy as np, os, subprocess, json
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
BIN=os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD=os.path.expanduser('~/tools/realesrgan/models')
W,H=1672,941; K=2
def load(p):
    # outputs come back 1669 to 1672 px wide: never resize (that scales the plate), pad with the edge and let register() find the shift
    a=np.asarray(Image.open(p).convert('RGB'),np.float32); h,w=a.shape[:2]
    if (w,h)!=(W,H): a=np.pad(a[:H,:W],((0,max(0,H-h)),(0,max(0,W-w)),(0,0)),mode='edge')
    return a
def save(a,p): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p)
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
def blur(a,s): return ndi.gaussian_filter(a,(s,s,0) if a.ndim==3 else s)
def move(a,dx,dy): return np.stack([ndi.shift(a[...,c],(dy,dx),order=3,mode='nearest') for c in range(3)],-1)
def pshift(a,b):
    A=np.fft.fft2(a-a.mean()); B=np.fft.fft2(b-b.mean()); R=A*np.conj(B); R/=np.abs(R)+1e-6; r=np.fft.ifft2(R).real
    y,x=np.unravel_index(r.argmax(),r.shape)
    def sub(v,i,n):
        l,c,rr=v[(i-1)%n],v[i],v[(i+1)%n]; return (l-rr)/(2*(l-2*c+rr)+1e-9)
    dy=y+sub(r[:,x],y,r.shape[0]); dx=x+sub(r[y,:],x,r.shape[1])
    if dy>r.shape[0]/2: dy-=r.shape[0]
    if dx>r.shape[1]/2: dx-=r.shape[1]
    return float(dx),float(dy),float(r.max())
def register(N,a,boxes,name=''):
    r=[pshift(lum(N)[y0:y1,x0:x1],lum(a)[y0:y1,x0:x1]) for x0,y0,x1,y1 in boxes]
    dx,dy=float(np.median([v[0] for v in r])),float(np.median([v[1] for v in r]))
    print('  reg',name,'shift',round(dx,2),round(dy,2),'per box',[(round(v[0],1),round(v[1],1)) for v in r])
    return move(a,dx,dy) if abs(dx)+abs(dy)>0.05 else a
def calibrate(N,a,boxes):
    lpN,lpa=blur(N,4),blur(a,4); o=a.copy()
    for c in range(3):
        x=np.concatenate([lpa[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in boxes]); y=np.concatenate([lpN[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in boxes])
        p=np.polyfit(x,y,1); o[...,c]=np.clip(a[...,c]*p[0]+p[1],0,255)
    return o
def prep(N,path,static,name='',cal=None):
    # register on `static` (boxes near the subject), match tone on `cal` (big untouched areas; defaults to static)
    a=register(N,load(path),static,name); return calibrate(N,a,cal or static)
def dm(a,b,s=2.5): return np.abs(blur(a,s)-blur(b,s)).max(2)
def shape(kind,pts,f=0):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    if kind=='e': d.ellipse(pts,fill=255)
    elif kind=='r': d.rectangle(pts,fill=255)
    else: d.polygon([tuple(p) for p in pts],fill=255)
    m=np.asarray(m,np.float32)/255
    return np.clip(ndi.gaussian_filter(m,f),0,1) if f else m
def diffmask(X,R,thr=22,sharp=34,lowf=5.0,inbox=None,minsize=500,grow=3,feather=2.0,close=10,fill=True,near=0):
    """character / moved-thing matte: where the drawing X differs from the reference state R"""
    lo=dm(X,R,lowf)
    c=(lo>thr)|((dm(X,R,1.0)>sharp)&(lo>thr*0.5))      # low-frequency difference: a redrawn weave or plaster grain is not character
    if inbox is not None: c&=inbox>0.5
    c=ndi.binary_closing(c,iterations=2); lab,k=ndi.label(c); sz=ndi.sum(c,lab,range(1,k+1)); c=np.isin(lab,1+np.where(sz>minsize)[0])
    c=ndi.binary_closing(np.pad(c,30),iterations=close)[30:-30,30:-30]
    if fill: c=ndi.binary_fill_holes(c)
    if near:      # keep the biggest piece and pieces within `near` px of it: a stray redrawn patch far from the figure is dropped
        lab,k=ndi.label(c); sz=ndi.sum(c,lab,range(1,k+1)); big=lab==1+int(np.argmax(sz)); zone=ndi.binary_dilation(big,iterations=near)
        c=np.isin(lab,[i for i in range(1,k+1) if (zone&(lab==i)).any()])
    c=ndi.binary_opening(c,iterations=2); c=ndi.binary_dilation(c,iterations=grow)
    return np.clip(ndi.gaussian_filter(c.astype(np.float32),feather),0,1)
def mix(a,b,m): return a*(1-m[...,None])+b*m[...,None]
def up2(src,dst):
    subprocess.run([BIN,'-i',src,'-o',dst,'-m',MOD,'-n','realesr-animevideov3','-s','2'],check=True,capture_output=True)
def upmask(m): return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).resize((W*K,H*K),Image.BICUBIC))
def rgba(src2x,mask1x,box,dst):
    """box in 1x px; writes the 2x RGBA crop"""
    x0,y0,x1,y1=[v*K for v in box]; im=np.asarray(Image.open(src2x).convert('RGB')); m=upmask(mask1x)
    Image.fromarray(np.dstack([im[y0:y1,x0:x1],m[y0:y1,x0:x1]]),'RGBA').save(dst)
def bbox(m,pad=12):
    ys,xs=np.where(m>0.01); return [max(0,int(xs.min())-pad),max(0,int(ys.min())-pad),min(W,int(xs.max())+pad),min(H,int(ys.max())+pad)]
def jpg(src,dst,q=95): Image.open(src).convert('RGB').save(dst,quality=q)

# ---- fix round 1: the matte is the FIGURE OUTLINE only; shadows are separate multiply layers over the master ----
def _ratio(X,R,s=3.0): return (blur(X,s)+2)/(blur(R,s)+2)
def figmask(X,R,inbox=None,thr=24,minsize=600,near=0,feather=0.8,grow=0,spread=0.14):
    """cel figure (and anything opaque that is new) vs the reference state R. A shadow keeps the hue of what it falls on
    (all three channel ratios nearly equal and below 1): that is NOT figure. A redrawn weave is not low-frequency: not figure."""
    # texture energy: the painted mat has a weave, cel skin and cloth are flat. A shadow keeps the weave; skin over the mat loses it
    # (skin and the lit mat are nearly the same colour, so colour alone misses the arm and takes deep shadow for figure).
    def tex(a): l=lum(a); return np.sqrt(ndi.gaussian_filter((l-ndi.gaussian_filter(l,1.5))**2,3.0))
    tX,tR=tex(X),tex(R); r=_ratio(X,R)
    keeps=tX>0.55*tR                                              # the reference's texture is still there
    shadow=((r.max(2)-r.min(2))<spread)&(r.mean(2)<0.98)&(r.mean(2)>0.04)&(keeps|(tR<3.0))
    flat=(tR>5.0)&(tX<0.45*tR)                                    # textured ground gone flat: something opaque and cel lies on it
    c=((dm(X,R,3.0)>thr)&~shadow)|flat
    if inbox is not None: c&=inbox>0.5
    c=ndi.binary_closing(c,iterations=3); c=ndi.binary_fill_holes(c); c=ndi.binary_opening(c,iterations=2)
    lab,k=ndi.label(c)
    if k==0: return np.zeros(c.shape,np.float32)
    sz=ndi.sum(c,lab,range(1,k+1)); c=np.isin(lab,1+np.where(sz>minsize)[0])
    if near and c.any():
        lab,k=ndi.label(c); sz=ndi.sum(c,lab,range(1,k+1)); big=lab==1+int(np.argmax(sz)); zone=ndi.binary_dilation(big,iterations=near)
        c=np.isin(lab,[i for i in range(1,k+1) if (zone&(lab==i)).any()])
    if grow: c=ndi.binary_dilation(c,iterations=grow)
    return np.clip(ndi.gaussian_filter(c.astype(np.float32),feather),0,1)
def shadowmap(X,R,fig,reach=110,s=7.0,floor=0.25):
    """multiply factor (H,W,3; 1 = no change) of the soft shadow the drawing X shows on the reference R, outside the figure.
    Low-frequency only, so the master's own texture stays under it."""
    w=(1-ndi.binary_dilation(fig>0.05,iterations=3).astype(np.float32))[...,None]
    S=(blur(X*w,s)+1e-3)/(blur(R*w,s)+1e-3); S=np.clip(S.mean(2),floor,1.0)            # grey: a shadow, not a colour cast
    S=1-np.clip((1-S-0.035)/0.965,0,1)                                                  # ignore under 3.5% (redraw noise)
    zone=ndi.gaussian_filter(ndi.binary_dilation(fig>0.3,iterations=reach//2).astype(np.float32),reach/5)   # only near the figure
    wsum=blur(np.repeat(w,3,2),s)[...,0]; S=np.where(wsum>0.05,S,1.0)
    return 1-(1-S)*np.clip(zone*1.6,0,1)
def save_rgba1x_up(rgb1x,alpha1x,box,tmp,dst):
    """upscale an RGB 1x frame 2x and save the box as RGBA with the (bicubic 2x) alpha"""
    save(rgb1x,tmp+'-1x.png'); up2(tmp+'-1x.png',tmp+'-2x.png'); rgba(tmp+'-2x.png',alpha1x,box,dst)
def save_shadow(S,box,dst):
    x0,y0,x1,y1=box; im=Image.fromarray((np.clip(S[y0:y1,x0:x1],0,1)*255).astype(np.uint8)).resize(((x1-x0)*K,(y1-y0)*K),Image.BICUBIC); im.convert('RGB').save(dst)

def chroma_mask(path,X=None,minsize=300):
    """arms-only mask from the model's cut-out pass (arms on flat magenta). Used ONLY as the alpha; colours come from the drawing X.
    Aligned to X by one whole-image shift."""
    c=load(path); mag=(c[...,0]>150)&(c[...,2]>150)&(c[...,1]<120)&(np.abs(c[...,0]-c[...,2])<70)
    m=~mag; m=ndi.binary_opening(m,iterations=1); lab,k=ndi.label(m); sz=ndi.sum(m,lab,range(1,k+1)); m=np.isin(lab,1+np.where(sz>minsize)[0])
    if X is not None and m.any():
        w=ndi.gaussian_filter(ndi.binary_dilation(m,iterations=6).astype(np.float32),2); x0,y0,x1,y1=bbox(w,8)
        dx,dy,q=pshift((lum(X)*w)[y0:y1,x0:x1],(lum(c)*w)[y0:y1,x0:x1])
        if abs(dx)<6 and abs(dy)<6 and abs(dx)+abs(dy)>0.3: m=ndi.shift(m.astype(np.float32),(dy,dx),order=1)>0.5
        print('   chroma align',path.split('/')[-1],round(dx,2),round(dy,2),'q',round(q,2))
    return np.clip(ndi.gaussian_filter(m.astype(np.float32),0.8),0,1)
