import cv2, numpy as np, os, json
os.makedirs('comp3',exist_ok=True)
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
def parts(I):
    hsv=cv2.cvtColor(np.clip(I,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(int)
    h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    skin=(h>=5)&(h<=22)&(s>=70)&(v>=110)          # skin + tea
    cuff=(h>=18)&(h<=32)&(s>=120)&(v>=150)        # mustard cuffs
    m=(skin|cuff)
    m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,1+np.where(sz>400)[0])
    return m
ids=['h%02d'%i for i in range(2,13)]
F={i:tone(cv2.imread(f'reg/{i}.png').astype(np.float32)) for i in ids}
# fixed region M: where any frame differs from 07b (arms paths), closed and filled
M=np.zeros((H,Wd),bool)
for i in ids:
    d=cv2.GaussianBlur(np.abs(F[i]-K).max(axis=2),(0,0),2.5)
    m=(d>30)&(allow>0); lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); M|=np.isin(lab,1+np.where(s>2500)[0])
M=ndi.binary_closing(M,iterations=12); M=ndi.binary_fill_holes(M); M=ndi.binary_dilation(M,iterations=4)
Ma=cv2.GaussianBlur(M.astype(np.float32),(0,0),3.0)*allow; Ma[Ma<0.004]=0; np.save('comp3/M.npy',Ma)
END='h12'
U=K*(1-Ma[...,None])+F[END]*Ma[...,None]
PU=parts(U)
# A's right upper arm/sleeve box (moves with the arm)
abox=np.zeros((H,Wd),bool); abox[330:560,440:640]=True; abox[385:605,175:475]=True
cv2.imwrite('comp3/U.png',np.clip(U,0,255).astype(np.uint8)); cv2.imwrite('comp3/M.png',(Ma*255).astype(np.uint8))
for i in ids[:-1]:
    if i in ('h10','h11'):   # settle frames: only HIS hands/cuffs/glass from the drawing; A's arm and the gap = the end drawing
        q=parts(F[i])|PU; lab,n=ndi.label(q); cx=ndi.mean(xx,lab,range(1,n+1))
        p=np.isin(lab,1+np.where(np.array(cx)<430)[0]); p[385:605,175:430]=True
    else:
        p=parts(F[i])|PU|abox
    p=ndi.binary_dilation(p,iterations=12); p=ndi.binary_closing(p,iterations=6); p=ndi.binary_fill_holes(p)
    pa=cv2.GaussianBlur(p.astype(np.float32),(0,0),3.5)*Ma
    O=U*(1-pa[...,None])+F[i]*pa[...,None]
    cv2.imwrite(f'comp3/{i}.png',np.clip(O,0,255).astype(np.uint8)); cv2.imwrite(f'comp3/{i}-a.png',(pa*255).astype(np.uint8))
    print(i,round(float((pa>.5).mean()),3))
cv2.imwrite(f'comp3/{END}.png',np.clip(U,0,255).astype(np.uint8))
