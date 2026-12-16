"""S1-05h v2 still: try 4 + a trace of smile + wall brought to the wall of S1-05b / S1-06."""
import cv2,numpy as np
W='video/s1r2/workB/'; i=cv2.imread(W+'out/5hv2-4.png'); h,w=i.shape[:2]
# mouth: take the level line out, draw the same line with both ends a trace up
m=np.zeros((h,w),np.uint8); cv2.rectangle(m,(402,658),(451,668),255,-1); i=cv2.inpaint(i,m,5,cv2.INPAINT_TELEA)
K=8; n=np.zeros((h*K//8,w*K//8),np.uint8); x=np.linspace(-1,1,60); X=427+20.5*x; Y=664.2-2.7*np.abs(x)**2.2-.5*x
big=np.zeros((40*K,80*K),np.uint8); pts=np.stack([(X-387)*K,(Y-645)*K],1)
for (a,b),t in zip(zip(pts[:-1],pts[1:]),np.abs(x)): cv2.line(big,tuple(int(v) for v in a),tuple(int(v) for v in b),255,int(K*(1.9-.9*t)),cv2.LINE_AA)
k=cv2.resize(big,(80,40),interpolation=cv2.INTER_AREA).astype(np.float32)[:,:,None]/255; r=i[645:685,387:467]; i[645:685,387:467]=(r*(1-k)+np.array([24,28,44.])*k).astype(np.uint8)
# wall only (flood from plain wall), soft edge, gain towards the wall of the neighbours
f=np.zeros((h+2,w+2),np.uint8); g=cv2.GaussianBlur(i,(0,0),1.2)
for s in ((20,60),(60,900),(680,200),(600,1000),(650,620),(690,640)):
    cv2.floodFill(g.copy(),f,s,0,(2,3,3),(2,3,3),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
f=cv2.morphologyEx(f[1:-1,1:-1],cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); f[cv2.GaussianBlur(i,(0,0),2)[:,:,1]>157]=0; cv2.imwrite(W+'out/5hv2-wallmask.png',f)
a=cv2.GaussianBlur(cv2.dilate(f,np.ones((3,3),np.uint8)).astype(np.float32)/255,(0,0),1.)[:,:,None]
wl=np.median(i[f>0],0); t=np.array([107,139,206.]); print('wall',wl,'->',t,'mask',(f>0).mean())
o=i*(1-a)+i*(t/wl)*a; cv2.imwrite(W+'out/5hv2-final.png',np.clip(o,0,255).astype(np.uint8))
