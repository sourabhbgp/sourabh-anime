import os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
P='/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/'
ns='S1-00w S1-01 S1-02a S1-03c S1-03ha S1-04sa S1-05ta S1-05ja S1-05pb S1-06a S1-07a S1-07c S1-07t S1-08b S1-08c'.split()
sh=Image.new('RGB',(8*240,2*440),'black'); d=ImageDraw.Draw(sh)
for i,n in enumerate(ns):
    p=P+f'board/frames/{n}.png'
    if not os.path.exists(p): p=P+f's1-recut/frames/{n}.png'
    a=np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2]
    mx=a.max(-1); mn=a.min(-1); sat=(mx-mn)/np.maximum(mx,1)
    seg=np.asarray(Image.open(f'work/seg/{n}.png'))/255.
    green=(g>r*0.92)&(g>b*1.0)&(sat>0.12)&(mx>18)
    flower=(r>g*1.12)&(b>g*1.0)&(sat>0.12)&(mx>40)
    m=(green|flower)&(seg<0.3)
    m=nd.binary_opening(m,iterations=1)
    im=Image.fromarray(a.astype(np.uint8))
    c=np.asarray(im).astype(np.float32)*0.5
    c[m]=c[m]*0.3+np.array([0,255,0])*0.7
    sh.paste(Image.fromarray(c.astype(np.uint8)).resize((240,427)),((i%8)*240,(i//8)*440)); d.text(((i%8)*240+4,(i//8)*440+428),n,fill='yellow')
sh.save('work/v1/foliage-probe.png')
