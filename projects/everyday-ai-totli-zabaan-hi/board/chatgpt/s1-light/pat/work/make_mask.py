# One fixed feathered mask for all drawings: hand + forearm to mid-forearm + its shadow + blanket around/above it.
import numpy as np
from PIL import Image
from scipy import ndimage
pl=np.asarray(Image.open('../S-G1.png').convert('RGB')).astype(np.float32)
H,W=pl.shape[:2]
A={i:np.asarray(Image.open(f'work/aligned/A-{i:02d}.png').convert('RGB')).astype(np.float32) for i in range(7,17)}
WR=np.array([640.,1205.]); TIP=np.array([465.,1448.]); Lh=np.linalg.norm(TIP-WR); u=(TIP-WR)/Lh
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); s=((xx-WR[0])*u[0]+(yy-WR[1])*u[1])/Lh
def skin(a):
    m=(a[...,1]-a[...,2]>25)&(a[...,0]>150); m[:950]=False; m[:,:380]=False; m[:,880:]=False
    m=ndimage.binary_opening(m,iterations=2); lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); return lab==1+np.argmax(sz)
lum=lambda a:a.mean(2)
jeans=(pl[...,2]>pl[...,0]-10)&(xx>780); jeans=ndimage.binary_dilation(ndimage.binary_opening(jeans,iterations=3),iterations=10)
sk=skin(pl)
for a in A.values(): sk|=skin(a)
sk=ndimage.binary_dilation(sk,iterations=8)&(s>-0.42)
near=ndimage.binary_dilation(sk,iterations=60)
sh=np.zeros_like(sk); ch=np.zeros_like(sk)
for a in A.values():
    sh|=(lum(a)<lum(pl)-10)&near
    ch|=(np.abs(a-pl).max(2)>28)&near
sh=ndimage.binary_opening(sh,iterations=3); ch=ndimage.binary_opening(ch,iterations=3)
u_=(sk|sh|ch)&(s>-0.42)
u_=ndimage.binary_dilation(u_,iterations=14)
u_=ndimage.binary_closing(u_,iterations=25)
lab,n=ndimage.label(u_); sz=ndimage.sum(u_,lab,range(1,n+1)); u_=lab==1+np.argmax(sz)
u_=ndimage.binary_fill_holes(u_)&~jeans&(s>-0.42)
M=ndimage.gaussian_filter(u_.astype(np.float32),7)
M[jeans]=0; M[M<1/255]=0
Image.fromarray(np.round(M*255).astype(np.uint8)).save('mask.png')
ys,xs=np.nonzero(M>0); print('mask bbox',xs.min(),ys.min(),xs.max(),ys.max(),'area px',int((M>0).sum()), 'touches jeans', bool((M>0)[jeans].any()))
o=pl.copy(); o[...,1]=o[...,1]*(1-0.6*M); o[...,2]=o[...,2]*(1-0.6*M)
Image.fromarray(o.astype(np.uint8)).crop((300,900,941,1600)).save('work/mask-ov.png')
