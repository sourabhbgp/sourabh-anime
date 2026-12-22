"""3q-dry (3q without the water: two frames on the way up); her 'aa' and flat 'e' from 6d, scaled only in a disc round the mouth."""
import cv2,numpy as np

A=cv2.imread('board/frames/S4-6d.png'); c=np.float32([1092,1720]); th=np.radians(-9); R=np.float32([[np.cos(th),np.sin(th)],[-np.sin(th),np.cos(th)]])
x0,y0,x1,y1=880,1520,1310,1930; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.stack([xx-c[0],yy-c[1]],-1); r=np.hypot(d[...,0],d[...,1]*1.7); k=np.clip((128-r)/36,0,1); k=(k*k*(3-2*k))[...,None]
for n,sx,sy in (('aa',.92,1.35),('flat',.95,.68)):
    q=(d@R.T)/np.float32([sx,sy])@R; s=d*(1-k)+q*k; o=A.copy(); o[y0:y1,x0:x1]=cv2.remap(A,s[...,0]+c[0],s[...,1]+c[1],cv2.INTER_CUBIC); cv2.imwrite(f'video/s4r5/work/mid/6d-{n}.png',o)
