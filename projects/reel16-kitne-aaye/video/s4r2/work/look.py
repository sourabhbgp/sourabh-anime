"""look.py OUT cellw cols x0 y0 x1 y1 frames(a-b/step or list, commas) [cache]: numbered crops of rendered frames (from CACHE, else composed now)"""
import sys,cv2,numpy as np,os
sys.path.insert(0,'video/s4r2/work'); import build
o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); X=[float(v)/100 for v in sys.argv[4:8]]; fs=[]
for p in sys.argv[8].split(','):
    if '-' in p: r,_,s=p.partition('/'); a,b=map(int,r.split('-')); fs+=range(a,b+1,int(s or 1))
    else: fs.append(int(p))
C=sys.argv[9] if len(sys.argv)>9 else None; T=[]
for f in fs:
    im=cv2.imread(f'{C}/{f:04d}.png') if C else build.frame(f,(540,960)); h,W=im.shape[:2]; im=im[int(X[1]*h):int(X[3]*h),int(X[0]*W):int(X[2]*W)]; im=cv2.resize(im,(w,round(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.putText(im,f'{f} {f/30:.2f}',(4,16),0,.5,(0,0,0),3); cv2.putText(im,f'{f} {f/30:.2f}',(4,16),0,.5,(255,255,255),1); T.append(im)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,88])
