# H2-01 closer: crisp redraw (refs/H2-closer-b.png). Cloth and skin pulled to the H2-01 Sourabh okayed (same-position layout), wood to H1's table.
import numpy as np, cv2
b=cv2.imread('board/refs/H2-closer-b.png').astype(np.float32); g=cv2.imread('board/refs/layout-H2-closer.png').astype(np.float32); h1=cv2.imread('board/frames/H1-01.png').astype(np.float32)
E=int(np.argmin(b[850:870,40:900].mean((1,2)))+850); print('table edge row',E)
m=np.zeros_like(b); m[:E-6]=1
low=lambda x:cv2.GaussianBlur(x*m,(0,0),14)/np.maximum(cv2.GaussianBlur(m,(0,0),14),1e-3)
gain=np.clip((low(g)+8)/(low(b)+8),.80,1.15); gain[E-6:]=gain[E-7]
out=b.copy(); out[:E-2]=(b*gain)[:E-2]
w1=np.median(h1[1215:1280,480:900].reshape(-1,3),0); w2=np.median(b[1520:1660,40:900].reshape(-1,3),0)
a=cv2.imread('video/hook/work/H2-phone-a.png',0); a=cv2.GaussianBlur(cv2.dilate(a,np.ones((7,7),np.uint8)).astype(np.float32)/255,(0,0),1)[:,:,None]
wood=b*1.12+(w1-1.12*w2)
fade=np.clip((np.arange(b.shape[0])-E-1)/3.,0,1)[:,None,None]        # keep the ink line at the table's far edge
t=b*(1-fade)+wood*fade; out[E-2:]=(t*(1-a)+b*a)[E-2:]
cv2.imwrite('video/hook/work/H2-closer.png',np.clip(out,0,255).round().astype(np.uint8))
