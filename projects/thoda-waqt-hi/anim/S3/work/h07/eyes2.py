import cv2, numpy as np
from scipy import ndimage as ndi
A=cv2.imread('../../../../board/frames/S3-07a.png').astype(np.float32)
B=cv2.imread('../../../../board/frames/S3-07b.png').astype(np.float32)
print(A.shape,B.shape)
d=cv2.GaussianBlur(np.abs(A-B).max(axis=2),(0,0),1.5)
face=d[680:880,180:380]
print('face mean diff',face.mean())
ys,xs=np.where(face>35); print('box',xs.min()+180,xs.max()+180,ys.min()+680,ys.max()+680)
m=np.zeros(d.shape,bool); m[680:880,180:380]=face>35
lab,n=ndi.label(ndi.binary_dilation(m,iterations=3)); print('blobs',n,ndi.sum(m,lab,range(1,n+1)))
cv2.imwrite('eyes-diff.png',np.clip(d[650:900,150:400]*4,0,255).astype(np.uint8))
