import numpy as np, json
from PIL import Image
def nine16(p):
    im=Image.open(p).convert('RGB'); w,h=im.size; tw=int(h*9/16)
    if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
    else: th=int(w*16/9); im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
    return im.resize((1080,1920),Image.LANCZOS)
def bulb(im):
    a=np.asarray(im.convert('L'),dtype=np.float32)[:900,:500]
    m=a>245; ys,xs=np.nonzero(m)
    return xs.mean(),ys.mean(),m.sum()
ref=nine16('s1.png'); rx,ry,ra=bulb(ref)
res={}
for p in ['s2.png']+[f'w{i}-up.png' for i in range(1,9)]+[f'm{i}-up.png' for i in range(1,10)]:
    im=nine16(p); x,y,a=bulb(im); s=float(np.sqrt(ra/a)) if a>0 else 1.0
    res[p]=(s,rx-x*s,ry-y*s); print(p,'bulb',int(x),int(y),int(a),'scale %.3f'%s)
json.dump(res,open('align2.json','w'))
