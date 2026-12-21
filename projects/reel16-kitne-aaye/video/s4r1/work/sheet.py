"""sheet.py OUT cellwidth cols x0 y0 x1 y1 (percent) names... : crops of stills side by side"""
import cv2,sys,numpy as np
o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); X=[float(v)/100 for v in sys.argv[4:8]]; T=[]
for n in sys.argv[8:]:
    im=cv2.imread(n if '/' in n else f'board/frames/S4-{n}.png'); h,W=im.shape[:2]
    im=im[int(X[1]*h):int(X[3]*h),int(X[0]*W):int(X[2]*W)]; im=cv2.resize(im,(w,round(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.putText(im,n.split('/')[-1],(5,22),0,.7,(0,0,255),2); T.append(im)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,90])
