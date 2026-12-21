"""slide-mid = the contact + the cleaned halfway drawing (P-mid3-b), registered on the rough and tint-matched, inside one mask."""
import sys; sys.path.insert(0,'..')
from lib import *
A=load('out/P-contact.png');H,W=A.shape[:2]; Rg=load('P-mid-rough.png'); bx=[.05,.28,.56,.80]
X=align(Rg,cv2.resize(load('P-mid3-b.png'),(W,H),interpolation=cv2.INTER_LANCZOS4),[bx])[0]
fz=np.load('masks/P-zone.npy'); m=(fz>.02).astype(np.uint8); m=cv2.dilate(m,np.ones((9,9),np.uint8)); m[:int(.285*H)]=0; m[int(.80*H):]=0; m[:,int(.545*W):]=0
ok=((np.abs(Rg-X).max(2)<40)).astype(np.float32); g=lambda i:cv2.GaussianBlur(i,(0,0),30); X=X+g((Rg-X)*ok[...,None])/(g(ok)[...,None]+1e-3)
f=feather(m,6); R=paste(A,X,f); save(R,'out/P-slide-mid.png'); np.save('masks/P-mid.npy',f); print('outside',outside_diff(R,A,f))
