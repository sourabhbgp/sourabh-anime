import cv2, numpy as np, glob, os, sys
from scipy import ndimage as ndi
K=cv2.imread('key-crop.png').astype(np.float32)
H,Wd=K.shape[:2]
allow=np.zeros((H,Wd),np.float32)
allow[372:,0:700]=1          # below both chins, left of A's bracelet hand
allow[372:,700:]=0
yy,xx=np.mgrid[0:H,0:Wd]
allow[(xx>440)&(yy>=330)&(yy<372)&(xx<640)]=1   # A's right shoulder/upper arm top
TH=float(sys.argv[1]) if len(sys.argv)>1 else 30
os.makedirs('comp',exist_ok=True)
def tone(R,K,region):
    out=R.copy()
    for c in range(3):
        a=R[...,c][region]; b=K[...,c][region]
        out[...,c]=(R[...,c]-a.mean())/max(a.std(),1)*b.std()+b.mean()
    return np.clip(out,0,255)
for f in sorted(glob.glob('reg/*.png')):
    fid=os.path.basename(f)[:-4]
    R=cv2.imread(f).astype(np.float32)
    stat=np.zeros((H,Wd),bool); stat[:330]=True
    R=tone(R,K,stat)
    d=cv2.GaussianBlur(np.abs(R-K).max(axis=2),(0,0),2.5)
    m=(d>TH)&(allow>0)
    lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1))
    keep=np.isin(lab,1+np.where(sizes>2500)[0])
    keep=ndi.binary_closing(keep,iterations=6); keep=ndi.binary_fill_holes(keep)
    keep=ndi.binary_dilation(keep,iterations=5)
    a=cv2.GaussianBlur(keep.astype(np.float32),(0,0),3.0)*allow
    a=cv2.GaussianBlur(a,(0,0),1.0)
    C=K*(1-a[...,None])+R*a[...,None]
    cv2.imwrite(f'comp/{fid}.png',np.clip(C,0,255).astype(np.uint8))
    cv2.imwrite(f'comp/{fid}-a.png',(a*255).astype(np.uint8))
    print(fid,'mask frac',round(float((a>0.5).mean()),3))
