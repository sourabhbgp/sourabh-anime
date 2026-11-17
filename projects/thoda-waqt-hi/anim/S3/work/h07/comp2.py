import cv2, numpy as np, glob, os
from scipy import ndimage as ndi
K=cv2.imread('key-crop.png').astype(np.float32); H,Wd=K.shape[:2]
yy,xx=np.mgrid[0:H,0:Wd]
allow=np.zeros((H,Wd),np.float32); allow[372:,0:700]=1
allow[(xx>440)&(yy>=330)&(yy<372)&(xx<640)]=1
stat=np.zeros((H,Wd),bool); stat[:330]=True
def tone(R):
    out=R.copy()
    for c in range(3):
        a=R[...,c][stat]; b=K[...,c][stat]
        out[...,c]=(R[...,c]-a.mean())/max(a.std(),1)*b.std()+b.mean()
    return np.clip(out,0,255)
def matte(A,B,TH=30,minsz=2500,dil=5):
    d=cv2.GaussianBlur(np.abs(A-B).max(axis=2),(0,0),2.5)
    m=(d>TH)&(allow>0)
    lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1))
    k=np.isin(lab,1+np.where(s>minsz)[0])
    k=ndi.binary_closing(k,iterations=6); k=ndi.binary_fill_holes(k); k=ndi.binary_dilation(k,iterations=dil)
    return k
ids=['h%02d'%i for i in range(2,13)]+['end']
F={i:tone(cv2.imread(f'reg/{i}.png').astype(np.float32)) for i in ids}
# fixed region M = union of every frame's matte vs 07b
M=np.zeros((H,Wd),bool)
for i in ids: M|=matte(F[i],K)
M=ndi.binary_closing(M,iterations=10); M=ndi.binary_fill_holes(M)
Ma=cv2.GaussianBlur(M.astype(np.float32),(0,0),3.0)*allow
np.save('M.npy',Ma); cv2.imwrite('comp2-M.png',(Ma*255).astype(np.uint8))
E_=F['end']
U=K*(1-Ma[...,None])+E_*Ma[...,None]
os.makedirs('comp2',exist_ok=True)
cv2.imwrite('comp2/end.png',np.clip(U,0,255).astype(np.uint8))
for i in ids[:-1]:
    p=matte(F[i],E_,TH=30,minsz=2500,dil=6)
    pa=cv2.GaussianBlur(p.astype(np.float32),(0,0),3.0)*Ma
    O=U*(1-pa[...,None])+F[i]*pa[...,None]
    cv2.imwrite(f'comp2/{i}.png',np.clip(O,0,255).astype(np.uint8)); cv2.imwrite(f'comp2/{i}-a.png',(pa*255).astype(np.uint8))
    print(i,round(float((pa>.5).mean()),3))
print('M frac',round(float((Ma>.5).mean()),3))
