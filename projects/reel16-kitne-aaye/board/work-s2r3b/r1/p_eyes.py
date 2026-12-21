"""slide-end = the no-eyes composite + ONLY the two eyes (tight mask, inside two eye boxes). Then breath from it."""
import sys; sys.path.insert(0,'..')
from lib import *
A=load('P-end-noeyes.png');H,W=A.shape[:2]; Yr=cv2.resize(load('P-eyes-b.png'),(W,H),interpolation=cv2.INTER_LANCZOS4)
Y=align(A,Yr,[[.60,.24,.82,.268]])[0]; print('skin/hair around the eyes, median diff',np.median(np.abs(Y-A).max(2)[int(.2*H):int(.3*H),int(.58*W):int(.85*W)]))
m=np.zeros((H,W),np.uint8)
for b in [(.603,.2385,.689,.2650),(.715,.2385,.800,.2675)]: m|=diffmask(A,Y,b,thr=20)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.dilate(m,np.ones((3,3),np.uint8)); f=feather(m,1)
ys,xs=np.nonzero(m); print('eye mask box',xs.min(),ys.min(),xs.max(),ys.max(),'px',int(m.sum()))
R=paste(A,Y,f); print('outside',outside_diff(R,A,f)); save(R,'out/P-slide-end.png'); np.save('masks/P-eyes.npy',f)
