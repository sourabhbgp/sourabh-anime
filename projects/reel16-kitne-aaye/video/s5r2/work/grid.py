"""grid.py OUT x0 y0 x1 y1 step cellw name... : crops with a coordinate grid in 2x still pixels"""
import sys,cv2,numpy as np,os
o=sys.argv[1]; x0,y0,x1,y1,st,w=map(int,sys.argv[2:8]); T=[]
for n in sys.argv[8:]:
    p=next(q for q in (f'video/s5r2/work/mid/{n}.png',f'video/s5r1/work/mid/{n}.png',f'board/frames/S5-{n}.png') if os.path.exists(q)); im=cv2.imread(p)[y0:y1,x0:x1]; k=w/(x1-x0); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    for x in range((x0+st-1)//st*st,x1,st): X=int((x-x0)*k); cv2.line(im,(X,0),(X,im.shape[0]),(255,255,0),1); cv2.putText(im,str(x),(X+2,28),0,.42,(0,0,255),1,cv2.LINE_AA)
    for y in range((y0+st-1)//st*st,y1,st): Y=int((y-y0)*k); cv2.line(im,(0,Y),(im.shape[1],Y),(255,255,0),1); cv2.putText(im,str(y),(2,Y-3),0,.42,(0,0,255),1,cv2.LINE_AA)
    cv2.putText(im,n,(4,14),0,.5,(255,255,255),2); T.append(im)
cv2.imwrite(o,np.hstack(T),[1,90])
