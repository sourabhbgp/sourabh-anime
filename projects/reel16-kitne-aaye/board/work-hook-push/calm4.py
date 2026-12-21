# picture 4 calmer: far rice grains and dal drops off the tiles; nothing else touched
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
a=np.asarray(Image.open('h4-a.png').convert('RGB')).astype(np.float32)
fg=(a[...,0]>78)|(a[...,1]>70); fg[:1398]=False; foot=np.zeros(fg.shape,bool); foot[:1410,:235]=True
lab,n=nd.label(fg,np.ones((3,3))); kill=np.zeros(fg.shape,bool); k=0
for s,sl in enumerate(nd.find_objects(lab),1):
    c=lab[sl]==s; area=c.sum(); y=(sl[0].start+sl[0].stop)/2; x=(sl[1].start+sl[1].stop)/2
    near=((x-440)/125)**2+((y-1465)/62)**2<1 or ((x-300)/95)**2+((y-1480)/60)**2<1
    if area<1500 and not near and not (foot[sl]&c).any(): kill[sl]|=c; k+=1
m=nd.binary_dilation(kill,iterations=6); m[:1392]=False; m&=~foot
big=fg&~kill; m&=~nd.binary_dilation(big,iterations=5)
# fill: smooth floor colour from unmasked floor around
ok=~m&~nd.binary_dilation(big,iterations=7); w=nd.gaussian_filter(ok.astype(np.float32),9)+1e-6
fill=np.stack([nd.gaussian_filter(a[...,c]*ok,9)/w for c in range(3)],-1)
al=nd.gaussian_filter(m.astype(np.float32),1.2)[...,None]; al=np.where(m[...,None],np.maximum(al,.9),al*0)
out=a*(1-al)+fill*al
# tile lines carried on through the filled places (fitted on the old picture, drawn only there)
H,W=m.shape; yy,xx=np.mgrid[0:H,0:W]; clear=~nd.binary_dilation(kill,iterations=7)&~nd.binary_dilation(big,iterations=9); L=a.sum(-1)
loc=nd.gaussian_filter(L*clear,8)/(nd.gaussian_filter(clear.astype(np.float32),8)+1e-6); dark=clear&(L<loc-28)
for x0,y0,x1,y1 in [(0,1439,941,1438),(0,1631,941,1627),(163,1409,0,1667),(398,1536,385,1672),(480,1524,496,1672),(708,1552,774,1672),(797,1389,941,1546)]:
    hor=abs(x1-x0)>abs(y1-y0) and abs(y1-y0)<40; u,v=(xx,yy) if hor else (yy,xx); p0,q0,p1,q1=(x0,y0,x1,y1) if hor else (y0,x0,y1,x1)
    g=q0+(u-p0)*(q1-q0)/(p1-p0); rng=(u>=min(p0,p1))&(u<=max(p0,p1)); on=dark&rng&(abs(v-g)<9)
    if on.sum()<40: print('weak',x0,y0,on.sum()); continue
    f=np.polyfit(u[on],v[on],1)
    for _ in range(3): on&=abs(v-np.polyval(f,u))<2.5; f=np.polyfit(u[on],v[on],1)
    d=abs(v-np.polyval(f,u)); col=np.median(a[on],0); q=np.clip(1.5-d,0,1)*rng*m*.85
    out=out*(1-q[...,None])+col*q[...,None]; print((x0,y0),'fit',np.round(f,3),on.sum())
Image.fromarray(out.clip(0,255).astype(np.uint8)).save('f4-r4.png'); print(k,'pieces off; changed above y 1392:',int((np.abs(out-a)[:1392]>0).sum()))
