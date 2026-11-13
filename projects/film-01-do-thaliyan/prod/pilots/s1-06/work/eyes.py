"""v2 eye patches: single edits of a tight eye crop (150 px), registered on the features round the eye, eye region only."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
S=np.asarray(Image.open('work/f1x/s.png').convert('RGB'),np.float32); H,W=S.shape[:2]
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
CX0,CY0,CN=977,225,150                       # the crop the edits were drawn from
EYE=(1042,303,36,13)                         # eye-only ellipse (frame px): both lash lines, not the brow
Z=4; wx0,wy0,wx1,wy1=985,250,1120,360
ref=np.asarray(Image.fromarray(S[wy0:wy1,wx0:wx1].astype(np.uint8)).resize(((wx1-wx0)*Z,(wy1-wy0)*Z),Image.BICUBIC),np.float32)
def ell(cx,cy,rx,ry,size,off=(0,0),z=1,sc=1.0):
    m=Image.new('L',size,0); ImageDraw.Draw(m).ellipse(((cx-rx*sc-off[0])*z,(cy-ry*sc-off[1])*z,(cx+rx*sc-off[0])*z,(cy+ry*sc-off[1])*z),fill=255); return np.asarray(m,np.float32)/255
inner=ell(*EYE,size=ref.shape[1::-1],off=(wx0,wy0),z=Z,sc=1.15)>0.5
ring=~inner; ring[:8]=ring[-8:]=False; ring[:,:8]=ring[:,-8:]=False
A=ndi.gaussian_filter(ell(*EYE,size=(W,H)),1.6); np.save('work/EYE.npy',A)
out={}
for name in ('look','half','shut'):
    ed=Image.open('work/eye2-%s.png'%name).convert('RGB'); best=None
    for sc in np.arange(0.92,1.081,0.01):
        n=round(CN*Z*sc); el=lum(np.asarray(ed.resize((n,n),Image.LANCZOS),np.float32))
        bx,by=(CX0-wx0)*Z-(n-CN*Z)/2,(CY0-wy0)*Z-(n-CN*Z)/2
        for dx in range(-40,41,2):
            for dy in range(-40,41,2):
                ox,oy=int(round(-bx-dx)),int(round(-by-dy))
                if ox<0 or oy<0 or ox+ref.shape[1]>n or oy+ref.shape[0]>n: continue
                er=np.abs(el[oy:oy+ref.shape[0],ox:ox+ref.shape[1]][ring]-lum(ref)[ring]).mean()
                if best is None or er<best[0]: best=(er,sc,dx,dy,n,ox,oy)
    er,sc,dx,dy,n,ox,oy=best
    c=np.asarray(ed.resize((n,n),Image.LANCZOS),np.float32)[oy:oy+ref.shape[0],ox:ox+ref.shape[1]].copy()
    near=(ell(*EYE,size=ref.shape[1::-1],off=(wx0,wy0),z=Z,sc=1.9)>0.5)&ring
    for ch in range(3): c[...,ch]+=np.median(ref[...,ch][near]-c[...,ch][near])
    print(name,'scale %.2f offset %.2f,%.2f px err %.2f'%(sc,dx/Z,dy/Z,er))
    small=np.asarray(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).resize((wx1-wx0,wy1-wy0),Image.LANCZOS),np.float32)
    full=S.copy(); full[wy0:wy1,wx0:wx1]=small; o=S*(1-A[...,None])+full*A[...,None]; out[name]=o
    # the eye patch must not bring the tear-like streak back: keep the cleaned cheek of the settled drawing below the eye
    cy0=308; keep=np.zeros((H,W),np.float32); keep[cy0:332,1054:1082]=1; keep=ndi.gaussian_filter(keep,1.0)
    o=o*(1-keep[...,None])+S*keep[...,None]; out[name]=o
    Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save('work/f1x/s_%s.png'%name)
box=(985,245,1125,365); w=Image.new('RGB',(4*560,480))
for i,(k,f) in enumerate([('s',S)]+list(out.items())): w.paste(Image.fromarray(np.clip(f,0,255).astype(np.uint8)).crop(box).resize((560,480),Image.LANCZOS),(i*560,0))
w.save('work/eyes-1x-zoom.png')
