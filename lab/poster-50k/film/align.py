import numpy as np, sys
from PIL import Image
def load(p,w=None):
    im=Image.open(p).convert('RGB'); return im
def gray(im,size): return np.asarray(im.convert('L').resize(size,Image.BILINEAR),dtype=np.float32)
ref=Image.open('s1.png').convert('RGB').resize((1080,1920),Image.LANCZOS)
R=gray(ref,(270,480))
mask=np.zeros((480,270),bool); mask[:150,:]=True; mask[:330,:40]=True; mask[:330,230:]=True
def place(src,s,dx,dy,W=1080,H=1920):
    # scale src so its width = W*s, centre, shift
    w,h=src.size; nw=int(W*s); nh=int(h*nw/w)
    im=src.resize((nw,nh),Image.BILINEAR)
    out=Image.new('RGB',(W,H)); out.paste(im,(int((W-nw)/2+dx),int((H-nh)/2+dy))); return out
def err(src,s,dx,dy):
    g=gray(place(src,s,dx,dy),(270,480)); return np.abs(g-R)[mask].mean()
def fit(p):
    src=Image.open(p).convert('RGB'); best=(1e9,)
    for s in np.arange(0.80,1.30,0.02):
        for dx in range(-160,161,16):
            for dy in range(-240,241,16):
                e=err(src,s,dx,dy)
                if e<best[0]: best=(e,s,dx,dy)
    e,s,dx,dy=best
    for s2 in np.arange(s-0.02,s+0.021,0.005):
        for dx2 in range(dx-16,dx+17,4):
            for dy2 in range(dy-16,dy+17,4):
                e2=err(src,s2,dx2,dy2)
                if e2<best[0]: best=(e2,s2,dx2,dy2)
    return best
if __name__=='__main__':
    import json; res={}
    for p in sys.argv[1:]:
        b=fit(p); res[p]=[float(x) for x in b]; print(p,['%.3f'%x for x in b],flush=True)
    json.dump(res,open('align.json','w'))
