"""His quiet mouths on the locked head of S4-3a, in code: the small open mouth of 3c made taller (aa) or wider and flatter (e). Writes work/mid/3c-aa.png, 3c-e.png; nothing outside a small disc round the mouth changes."""
import cv2, numpy as np
A=cv2.imread('board/frames/S4-3c.png'); H,W=A.shape[:2]; c=np.float32([811,1257]); th=np.radians(14); R=np.float32([[np.cos(th),np.sin(th)],[-np.sin(th),np.cos(th)]])
x0,y0,x1,y1=600,1050,1020,1470; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.stack([xx-c[0],yy-c[1]],-1); r=np.hypot(d[...,0],d[...,1]); k=np.clip((104-r)/36,0,1); k=(k*k*(3-2*k))[...,None]
for n,sx,sy in (('aa',1.04,1.65),('e',1.22,.80)):
    q=(d@R.T)/np.float32([sx,sy])@R; s=d*(1-k)+q*k; o=A.copy(); o[y0:y1,x0:x1]=cv2.remap(A,s[...,0]+c[0],s[...,1]+c[1],cv2.INTER_CUBIC); cv2.imwrite(f'video/s4r5/work/mid/3c-{n}.png',o)
