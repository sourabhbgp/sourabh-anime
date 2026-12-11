"""rough wind guides for A2 (hair, collar) and A3 (jacket edge): travelling wave warps of the green cutout. Only guides, never shown."""
import cv2, numpy as np
def warp(im,dx,dy):
    h,w=im.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(im,(X-dx).astype(np.float32),(Y-dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def load(p): return cv2.resize(cv2.imread(p),(941,1672),interpolation=cv2.INTER_AREA)
X,Y=np.meshgrid(np.arange(941,dtype=np.float32),np.arange(1672,dtype=np.float32)); n=5
a=load('A2/raw/green.png')
r=np.hypot((X-490)/1.0,(Y-700)/1.05); left=np.clip((560-X)/330,0.25,1); tip=np.clip((r-190)/170,0,1)**1.2*left*np.clip((1010-Y)/120,0,1)
col=np.clip((330-X)/190,0,1)*np.clip(1-np.abs(Y-1095)/75,0,1)
th=np.arctan2(Y-700,490-X)                              # 0 = straight to picture left, + = down
b=load('A3/raw/green.png') if __import__('os').path.exists('A3/raw/green.png') else load('../board/frames/A3.png')
E=np.array([(300,330),(285,420),(135,500),(130,580),(185,690),(245,780),(330,880),(430,970),(480,1050),(495,1120),(475,1210),(410,1300),(290,1380),(150,1450),(0,1535)],np.int32)
lm=np.full(b.shape[:2],255,np.uint8); cv2.polylines(lm,[E],False,0,1); dist=cv2.distanceTransform(lm,cv2.DIST_L2,5); m3=np.exp(-(dist/170)**2)*np.clip((Y-430)/200,0,1)
lm=np.full(b.shape[:2],255,np.uint8); cv2.polylines(lm,[np.array([(770,560),(880,690),(840,820),(870,1000),(905,1300),(930,1672)],np.int32)],False,0,1); m3r=np.exp(-(cv2.distanceTransform(lm,cv2.DIST_L2,5)/90)**2)
m3c=np.clip((250-X)/200,0,1)*np.clip(1-np.abs(Y-200)/170,0,1)
for i in range(1,n):
    p=i/n*2*np.pi; W=lambda q:np.sin(q-p)-np.sin(q)
    s=W(th*2.2+r/150); g=warp(a,tip*24*W(r/150+.8)*.5-col*8*W(1.),tip*33*s+col*24*W(X/70)); cv2.imwrite(f'A2/g{i}.png',g)
    q=Y/620*2*np.pi; g=warp(b,m3*46*W(q)+m3r*12*W(Y/500*2*np.pi+1),m3*20*W(q+1.2)+m3c*20*W(X/60)); cv2.imwrite(f'A3/g{i}.png',g)
s=np.vstack([np.hstack([a]+[cv2.imread(f'A2/g{i}.png') for i in range(1,n)]),np.hstack([b]+[cv2.imread(f'A3/g{i}.png') for i in range(1,n)])]); cv2.imwrite('/private/tmp/claude-501/s/559162860901/scratchpad/g.png',cv2.resize(s,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
