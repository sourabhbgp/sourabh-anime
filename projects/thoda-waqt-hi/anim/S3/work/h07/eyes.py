import cv2, numpy as np
from scipy import ndimage as ndi
K=cv2.imread('key-crop.png').astype(np.float32)
E=cv2.imread('reg/end.png').astype(np.float32)
d=cv2.GaussianBlur(np.abs(E-K).max(axis=2),(0,0),2)
sub=d[150:300,120:380]
ys,xs=np.where(sub>40); print('eye diff box', xs.min()+120,xs.max()+120,ys.min()+150,ys.max()+150)
