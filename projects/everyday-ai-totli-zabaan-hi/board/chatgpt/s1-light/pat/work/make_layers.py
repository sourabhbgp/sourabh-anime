# Colour-match each aligned redraw to the plate blanket (low-frequency only), cut with the one fixed mask -> RGBA layers.
import numpy as np
from PIL import Image
from scipy import ndimage
pl=np.asarray(Image.open('../S-G1.png').convert('RGB')).astype(np.float32)
M=np.asarray(Image.open('mask.png')).astype(np.float32)/255
skin=lambda a:(a[...,1]-a[...,2]>25)&(a[...,0]>150)
lum=lambda a:a.mean(2)
ring=ndimage.binary_dilation(M>0,iterations=20)&(M<0.95)
names={}
for k,i in enumerate(range(7,17),1):
    a=np.asarray(Image.open(f'work/aligned/A-{i:02d}.png').convert('RGB')).astype(np.float32)
    bad=ndimage.binary_dilation(skin(a)|skin(pl)|(lum(a)<lum(pl)-10)|(lum(pl)<lum(a)-25),iterations=6)
    smp=(ring&~bad).astype(np.float32)
    wgt=ndimage.gaussian_filter(smp,35)
    corr=np.stack([ndimage.gaussian_filter((pl[...,c]-a[...,c])*smp,35) for c in range(3)],-1)
    g=((pl-a)[smp>0]).mean(0)
    corr=np.where(wgt[...,None]>0.05,corr/np.maximum(wgt,1e-6)[...,None],g)
    b=np.clip(a+corr,0,255)
    rgba=np.dstack([b,M*255]).round().astype(np.uint8)
    rgba[M==0,:3]=0
    Image.fromarray(rgba,'RGBA').save(f'layers/p{k:02d}.png')
    comp=pl*(1-M[...,None])+b*M[...,None]
    band=(M>0.05)&(M<0.95)&~bad
    print(f'p{k:02d} (GIF f{i}) band blanket abs diff before {np.abs(a-pl)[band].mean():.1f} after {np.abs(comp-pl)[band].mean():.1f}')
