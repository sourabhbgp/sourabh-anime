# view 1: the almirah's yellow corner plates out, the approved chips of S1-passage-evening in (copied by alpha, dusk colour)
import os,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
v=cv2.imread('refs/s4/v1-t1b.png').astype(np.float32); p=cv2.imread('frames/S1-passage-evening.png').astype(np.float32); o=v.copy()
for x0,y0,x1,y1,sy in ((50,583,78,612,626),(305,583,335,612,626),(50,1294,80,1325,1280),(305,1294,335,1325,1280)):
    r=v[y0:y1,x0:x1]; m=((r[...,2]-r[...,0]>62)&(r[...,2]>125)).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5),np.uint8)); m[r.max(2)<72]=0
    g=np.median(v[sy-6:sy+6,x0+6:x1-6].reshape(-1,3),0); o[y0:y1,x0:x1]=np.where(m[...,None]>0,g,r)
C=np.array([146,182,206],np.float32)
for (x0,y0,x1,y1),(dx,dy) in (((110,425,128,452),(53,587)),((110,1026,162,1050),(54.5,1298)),((430,1030,449,1050),(312,1301)),((441,654,450,692),(322.5,860)),((350,824,404,884),(247,1062))):
    a=p[y0:y1,x0:x1]; al=np.clip((a[...,2]-138)/60,0,1)
    if x1-x0==54: al=np.clip((a[...,2]-132)/45,0,1)*.8
    x,y=round(dx),round(dy); t=o[y:y+y1-y0,x:x+x1-x0]; al=al*(t.max(2)>72); o[y:y+y1-y0,x:x+x1-x0]=t*(1-al[...,None])+C*al[...,None]
cv2.imwrite('refs/s4/v1-t1c.png',np.clip(o,0,255).astype(np.uint8))
q=np.clip(o,0,255).astype(np.uint8)[540:1390,20:400]; d=np.abs(o-v).max(2)>4; ys,xs=np.where(d); print('changed box',xs.min(),ys.min(),xs.max(),ys.max(),d.sum())
cv2.imwrite('/private/tmp/claude-501/s/297108560245/scratchpad/alm2.png',cv2.resize(q,None,fx=1.6,fy=1.6))
