from PIL import Image; import numpy as np
from scipy import ndimage
a=np.asarray(Image.open('../S-G1.png').convert('RGB')).astype(int)
sk=(a[...,1]-a[...,2]>25)&(a[...,0]>150)
sk[:950]=False; sk[:,:380]=False; sk[:,880:]=False
sk=ndimage.binary_opening(sk,iterations=2)
lab,n=ndimage.label(sk); sz=ndimage.sum(sk,lab,range(1,n+1)); m=lab==1+np.argmax(sz)
m=ndimage.binary_fill_holes(ndimage.binary_closing(m,iterations=4))
np.save('work/skin.npy',m)
ys,xs=np.nonzero(m); print('bbox',xs.min(),ys.min(),xs.max(),ys.max())
# width profile per row
for y in range(1000,1470,20):
    r=np.nonzero(m[y])[0]; print(y, (r.min(),r.max(),r.max()-r.min()) if len(r) else None)
v=a.copy().astype(np.uint8); v[m]=(v[m]*0.5+np.array([0,255,0])*0.5).astype(np.uint8)
Image.fromarray(v[950:1500,350:900]).save('work/skin-ov.png')
