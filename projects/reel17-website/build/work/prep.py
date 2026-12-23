"""Register S1-01 onto the plate so the change between them cannot be seen; write big textures."""
import cv2,numpy as np,os
W='build/work/'
p=cv2.imread('board/work/plate-room.png'); m=cv2.imread('board/frames/S1-01.png')
M=np.float32([[2.16,0,0],[0,2.16,-334*2.16]])
q=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
g=lambda a:cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY))
d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setVariationalRefinementAlpha(40)
f=d.calc(g(q),g(m),None)
mag=np.hypot(f[...,0],f[...,1]); f[mag>30]=0
f=np.dstack([cv2.medianBlur(np.clip(f[...,k]*4+128,0,255).astype(np.uint8),41).astype(np.float32)/4-32 for k in (0,1)])
# straight things stay straight: keyboard and desk edge get one value per row
def rows(y0,y1,x0,x1):
    r=np.median(f[y0:y1,x0:x1],axis=1); ys=np.arange(y0,y1)
    return np.stack([np.polyval(np.polyfit(ys,r[:,k],1),ys) for k in (0,1)],1)[:,None]
kb=rows(1550,1690,400,1060); f[1535:1690,365:]=np.concatenate([kb[:1].repeat(15,0),kb])
de=np.median(f[1800:1830,50:],axis=(0,1)); f[1690:]=[0,de[1]]
f=cv2.GaussianBlur(f,(0,0),16)
# glass and bezel already line up: no warp there
hold=np.zeros((1920,1080),np.float32); hold[655:1290,30:]=1; hold=cv2.GaussianBlur(hold,(0,0),8)[...,None]
f*=(1-hold)
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
r=cv2.remap(m,xx+f[...,0],yy+f[...,1],cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
low=lambda a:cv2.GaussianBlur(a.astype(np.float32),(0,0),45)
c=np.clip(r+(low(q)-low(r))*.8,0,255).astype(np.uint8)
print('flow max',np.abs(f).max(),'mean diff before',np.abs(q.astype(int)-m).mean(),'after',np.abs(q.astype(int)-c).mean())
# 2x with firm lines, for the closest frames
b=cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
b=cv2.bilateralFilter(b,7,18,3); s=cv2.GaussianBlur(b,(0,0),1.6); b=cv2.addWeighted(b,1.9,s,-.9,0)
cv2.imwrite(W+'mon2x.png',b)
import sys
cv2.imwrite(sys.argv[1]+'/reg.jpg',np.hstack([c,cv2.addWeighted(q,.5,c,.5,0)])[::1,::1][:, :])
