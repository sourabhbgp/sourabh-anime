import numpy as np, glob, cv2
ds=[np.load(f) for f in sorted(glob.glob('reg/h*-diff.npy'))]
u=np.max(np.stack(ds),axis=0)
K=cv2.imread('key-crop.png')
m=(u>22).astype(np.uint8)*255
ov=K.copy(); ov[m>0]=(0.5*ov[m>0]+[0,0,127]).astype(np.uint8)
cv2.imwrite('maskviz.png',ov)
print([float((d>22).mean()) for d in ds])
