"""crops.py OUT cellw cols x0 y0 x1 y1 still still ... : the same crop (percent) of several stills or in-betweens (2x), named"""
import sys,cv2,numpy as np,os
o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); X=[float(v)/100 for v in sys.argv[4:8]]; T=[]
for n in sys.argv[8:]:
    p=next(q for q in (f'video/s5r2/work/mid/{n}.png',f'video/s5r1/work/mid/{n}.png',f'board/frames/S5-{n}.png') if os.path.exists(q)); im=cv2.imread(p); h,W=im.shape[:2]
    im=im[int(X[1]*h):int(X[3]*h),int(X[0]*W):int(X[2]*W)]; im=cv2.resize(im,(w,round(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA if im.shape[1]>w else cv2.INTER_CUBIC)
    for q,t in (((0,0,0),3),((255,255,255),1)): cv2.putText(im,n,(4,16),0,.5,q,t)
    T.append(im)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,90])
