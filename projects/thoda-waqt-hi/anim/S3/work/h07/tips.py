import cv2, numpy as np, glob
from scipy import ndimage as ndi
for f in sorted(glob.glob('final/S3-07h*.png'))+['final/S3-07c.png']:
    if f.endswith('h01.png'): continue
    I=cv2.imread(f)
    hsv=cv2.cvtColor(I,cv2.COLOR_BGR2HSV).astype(int)
    h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    m=np.zeros(I.shape[:2],bool)
    reg=(slice(1474,1515),slice(185,310))
    sk=(h>=5)&(h<=22)&(s>=70)&(v>=110)
    m[reg]=sk[reg]
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,1+np.where(sz>15)[0])
    m=ndi.binary_dilation(m,iterations=4)
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5); a[a<0.004]=0
    src=np.roll(I,-40,axis=0).astype(np.float32)   # pixels 40 px lower
    O=I*(1-a[...,None])+src*a[...,None]
    cv2.imwrite(f,np.clip(np.round(O),0,255).astype(np.uint8))
    print(f,int(m.sum()))
