import cv2, numpy as np, os, json
from scipy import ndimage as ndi
BD='../../../../board/frames/'
A=cv2.imread(BD+'S3-07a.png').astype(np.float32); B=cv2.imread(BD+'S3-07b.png').astype(np.float32)
H,W=B.shape[:2]
# eye mask: where 07a differs from 07b inside his face box, filled + feathered
d=cv2.GaussianBlur(np.abs(A-B).max(axis=2),(0,0),1.5)
e=np.zeros((H,W),bool); e[740:850,190:370]=d[740:850,190:370]>20
e=ndi.binary_closing(ndi.binary_dilation(e,iterations=5),iterations=6); e=ndi.binary_fill_holes(e)
ea=cv2.GaussianBlur(e.astype(np.float32),(0,0),2.5); ea[:735]=0; ea[855:]=0; ea[:,:185]=0; ea[:,375:]=0; ea[ea<0.002]=0
cv2.imwrite('eye-mask.png',(ea*255).astype(np.uint8))
order=['h01']+['h%02d'%i for i in range(2,9)]+['h10','h11','h12']
os.makedirs('final',exist_ok=True); rep={}
for i,fid in enumerate(order):
    F=B.copy()
    if fid!='h01':
        C=cv2.imread(f'comp3/{fid}.png').astype(np.float32)
        F[560:1500,0:940]=C
    F=F*(1-ea[...,None])+A*ea[...,None]
    F=np.clip(np.round(F),0,255).astype(np.uint8)
    name='S3-07c' if fid=='h12' else f'S3-07h{i+1:02d}'
    cv2.imwrite(f'final/{name}.png',F)
    # check: outside (crop region mask) and eye mask, pixels == 07b
    changed=np.abs(F.astype(int)-B.astype(int)).max(axis=2)>0
    allowed=np.zeros((H,W),bool); allowed[560:1500,0:940]=(np.load('comp3/M.npy')>0) if fid!='h01' else False
    allowed|=ea>0
    bad=int((changed&~allowed).sum())
    rep[name]=dict(src=fid,changed_px=int(changed.sum()),outside_masks=bad)
    print(name,rep[name])
json.dump(rep,open('final/check.json','w'),indent=1)
