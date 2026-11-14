"""S6 fix2: paste the open sad eyes (+brows) of the approved s6a-bed-sad onto s6a-dark (eyes closed).
Registration: phase correlation on 4 face regions -> dark = bed shifted by (dx=-1, dy=+1), no rotation/scale.
Grade: per-channel gain map from normalized convolution over the face outside the eye mask (dark / bed),
applied to the pasted eyes, then a feathered ellipse mask. Input: new/rejected/s6a-dark-eyesclosed.png."""
import numpy as np, sys
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, shift as nshift
D='new/rejected/s6a-dark-eyesclosed.png'; B='new/w/s6a-bed-sad.png'; OUT=sys.argv[1] if len(sys.argv)>1 else 'new/fix/s6eyes/out.png'
dark=np.asarray(Image.open(D).convert('RGB'),float)/255; bed=np.asarray(Image.open(B).convert('RGB'),float)/255
DX,DY=-1,1
bed=np.stack([nshift(bed[...,c],(DY,DX),order=1,mode='nearest') for c in range(3)],-1)
H,W=dark.shape[:2]
def ell(boxes,feather):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for b in boxes: d.ellipse(b,fill=255)
    m=np.asarray(m,float)/255
    return gaussian_filter(m,feather) if feather else m
# eye+brow ellipses (full-res px, measured on the bed-sad crop)
EYES=[(1122,408,1200,486),   # picture-left eye + brow
      (1176,382,1268,452)]   # picture-right eye + brow
core=ell(EYES,0)
mask=np.clip(ell(EYES,3.5)*1.0,0,1)
# gain map from face skin around the eyes (exclude a dilated eye zone)
excl=ell([(x0-10,y0-10,x1+10,y1+10) for x0,y0,x1,y1 in EYES],0)
face=ell([(1090,330,1330,560)],0)
M=face*(1-excl)
s=24
G=np.stack([gaussian_filter(dark[...,c]*M,s)/(gaussian_filter(bed[...,c]*M,s)+1e-4) for c in range(3)],-1)
Mb=gaussian_filter(M,s)[...,None]
G=np.where(Mb>0.002,G,1.0); G=np.clip(G,0.3,1.6)
patch=np.clip(bed*G,0,1)
out=dark*(1-mask[...,None])+patch*mask[...,None]
Image.fromarray((out*255+.5).astype(np.uint8)).save(OUT)
print('gain at eyes', G[460,1165].round(3), G[425,1235].round(3))
