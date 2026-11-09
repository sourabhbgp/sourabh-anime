import json, numpy as np
from PIL import Image
R=json.load(open('work/register.json'))
pl=np.asarray(Image.open('../S-G1.png').convert('RGB'))
H,W=pl.shape[:2]
for k,v in R.items():
    im=Image.open(f'codex/C-{int(k):02d}.png').convert('RGB'); w,h=im.size
    a=np.asarray(im.resize((round(w*v['scale']),round(h*v['scale'])),Image.LANCZOS))
    out=pl.copy()  # border fallback = plate (only matters outside the mask)
    dx,dy=v['dx'],v['dy']
    ys0,xs0=max(0,dy),max(0,dx); ye=min(H,a.shape[0]+dy); xe=min(W,a.shape[1]+dx)
    out[ys0:ye,xs0:xe]=a[ys0-dy:ye-dy,xs0-dx:xe-dx]
    Image.fromarray(out).save(f'work/aligned/A-{int(k):02d}.png')
