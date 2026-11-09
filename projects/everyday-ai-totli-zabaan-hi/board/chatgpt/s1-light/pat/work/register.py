# Find per-drawing scale+shift that puts the Codex redraw back on S-G1: fit on the forearm/wrist (and, for info, on the room).
import json, numpy as np
from PIL import Image
from scipy import ndimage
def L(p): return np.asarray(Image.open(p).convert('L')).astype(np.float32)
pl=L('../S-G1.png'); H,W=pl.shape
def edges(a): return ndimage.gaussian_gradient_magnitude(a,1.5)
pe=edges(pl)
def fit(img,box,scales,rng=50):
    y0,y1,x0,x1=box; best=None
    for s in scales:
        im=Image.open(img).convert('L'); w,h=im.size
        a=np.asarray(im.resize((round(w*s),round(h*s)),Image.BICUBIC)).astype(np.float32)
        ae=edges(a)
        for dy in range(-rng,rng+1,2):
            for dx in range(-rng,rng+1,2):
                ys,xs=y0-dy,x0-dx
                if ys<0 or xs<0 or ys+(y1-y0)>a.shape[0] or xs+(x1-x0)>a.shape[1]: continue
                e=np.abs(ae[ys:ys+y1-y0,xs:xs+x1-x0]-pe[y0:y1,x0:x1]).mean()
                if best is None or e<best[0]: best=(e,s,dx,dy)
        # refine 1px
    e,s,dx,dy=best
    im=Image.open(img).convert('L'); w,h=im.size
    a=np.asarray(im.resize((round(w*s),round(h*s)),Image.BICUBIC)).astype(np.float32); ae=edges(a)
    for ddy in (-1,0,1):
        for ddx in (-1,0,1):
            ys,xs=y0-dy-ddy,x0-dx-ddx
            if ys<0 or xs<0: continue
            e2=np.abs(ae[ys:ys+y1-y0,xs:xs+x1-x0]-pe[y0:y1,x0:x1]).mean()
            if e2<best[0]: best=(e2,s,dx+ddx,dy+ddy)
    return best
out={}
arm=(980,1190,560,850)      # forearm + wrist (does not move in the pat)
room=(100,700,60,560)       # face/pillow, for info
for i in range(7,17):
    p=f'codex/C-{i:02d}.png'
    a=fit(p,arm,np.linspace(0.97,1.03,7))
    r=fit(p,room,[a[1]],rng=50)
    out[i]=dict(scale=float(a[1]),dx=int(a[2]),dy=int(a[3]),err=round(float(a[0]),2),room_dx=int(r[2]),room_dy=int(r[3]))
    print(i,out[i],flush=True)
json.dump(out,open('work/register.json','w'),indent=1)
