import sys; sys.path.insert(0,'video/r13/art/work')
import numpy as np, cv2, scipy.ndimage as nd
from reg import ecc, warp
from comp_s5 import L, feather, comp, save, W
base=L(W+'S9-01s-base.png')
def reg(n):
    x=L(W+f'S9-01s-{n}.png'); w,_=ecc(x,base,(0,800,941,1672)); return warp(x,w,base.shape)
def cm(x,ref,box,thr=22):
    d=np.abs(x.astype(int)-ref.astype(int)).max(2)>thr
    m=np.zeros_like(d); x0,y0,x1,y1=box; m[y0:y1,x0:x1]=d[y0:y1,x0:x1]
    m=nd.binary_opening(m,iterations=1); m=nd.binary_closing(m,iterations=8); m=nd.binary_fill_holes(m)
    lab,n=nd.label(m)
    if n: 
        sz=nd.sum(m,lab,range(1,n+1)); m=np.isin(lab,1+np.where(sz>150)[0])
    return nd.binary_dilation(m,iterations=6)
MOUTH=(450,540,620,650); FEAT=(430,400,720,650)
outs={'S9-01s':base}
for n in ['m1','m2']:
    x=reg(n); m=cm(x,base,MOUTH); outs['S9-01s-'+n]=comp(base,x,feather(m,2.5)); print(n,int(m.sum()))
for n in ['f','b']:
    x=reg(n); m=cm(x,base,FEAT); outs['S9-01s-'+n]=comp(base,x,feather(m,2.5)); print(n,int(m.sum()))
x=reg('bm'); b=outs['S9-01s-b']; m=cm(x,b,MOUTH); outs['S9-01s-bm']=comp(b,x,feather(m,2.5)); print('bm',int(m.sum()))
for k,v in outs.items(): save(v,k)
from PIL import Image
s=Image.new('RGB',(6*400,400))
for i,k in enumerate(outs): s.paste(Image.fromarray(outs[k]).crop((380,330,780,730)),(i*400,0))
s.save('/private/tmp/claude-501/s/684229743123/scratchpad/s9out.png')
