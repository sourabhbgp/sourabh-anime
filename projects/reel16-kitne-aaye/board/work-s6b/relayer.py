"""relayer.py: do the layers rebuild the stills? under * shadow, then the arm over it."""
from PIL import Image, ImageEnhance
import numpy as np
S='/private/tmp/claude-501/s/702078665007/scratchpad/'
L=lambda p,m='RGB':np.asarray(Image.open(p).convert(m)).astype(float)
def stack(u,arm):
    r=L(f'layers/{u}.png')*L(f'layers/{arm}-shadow.png')/255; a=L(f'layers/{arm}.png','RGBA'); return r*(1-a[...,3:]/255)+a[...,:3]*a[...,3:]/255
for u,arm,st in [('S62-under','S62-arm-up','S6-2-03'),('S62-under','S62-arm-third','S6-2-04'),('S62-under','S62-arm-twothird','S6-2-05'),('S62-under','S62-arm-low','S6-2-06'),('S63-under','S63-left-wait','S6-3-02'),('S63-under','S63-left-half','S6-3-04'),('S63-under','S63-left-near','S6-3-05'),('S63-under','S63-left-palm','S6-3-06')]:
    d=np.abs(stack(u,arm)-L(f'film/{st}.png')).max(2); ys,xs=np.nonzero(d>8); print(st,'max %.0f, over 8: %d'%(d.max(),len(xs)),(xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else '')
o=Image.new('RGB',(2500,900),'white')
for i,n in enumerate(['film/S6-2-01','film/S6-3-01','film/S6-2-02','layers/S62-under','layers/S63-under']): o.paste(ImageEnhance.Brightness(Image.open(n+'.png').crop((0,150,480,1000))).enhance(1.6 if '2' in n.split('/')[1][:4] else 1).resize((495,877)),(i*500,0))
o.save(S+'e.png')
