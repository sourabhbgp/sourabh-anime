# S1-00b = S1-00 + one cut-out layer (hand + sheet). Writes refs/s100-sheet.png (clear background, no 82), out/S1-00b.png, preview with the 82.
import cv2,numpy as np,sys
sys.path.insert(0,'board/preview'); import build_s1 as P; from PIL import Image,ImageChops
W='video/s1/workR2/'; S='/private/tmp/claude-501/s/891374620254/scratchpad/'; K=lambda n:cv2.getStructuringElement(2,(n,n))
src=sys.argv[1] if len(sys.argv)>1 else '00b-1'; b=cv2.imread(W+'out/00-fix.png').astype(np.float32); s=cv2.resize(cv2.imread(W+f'out/{src}.png'),(941,1672),interpolation=cv2.INTER_CUBIC)
h=cv2.cvtColor(s,cv2.COLOR_BGR2HSV).astype(int); B,G,R=[s[...,i].astype(int) for i in range(3)]
paper=((h[...,1]<70)&(h[...,2]>170)); skin=((R>195)&(R-B>60)&(G>110)&(h[...,0]<20)); m=(paper|skin).astype(np.uint8); m[:875]=0
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(3)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(13)); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8)
c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0; cv2.drawContours(m,c,-1,1,-1); m=cv2.dilate(m,K(9)); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)
lay=np.dstack([s,(a*255).round().astype(np.uint8)]); cv2.imwrite('board/refs/s100-sheet.png',lay)
sh=cv2.GaussianBlur(np.roll(np.roll(m.astype(np.float32),6,0),4,1),(0,0),6)[:,:,None]*.38; o=b*(1-sh); o=o*(1-a[:,:,None])+s*a[:,:,None]; cv2.imwrite(W+'out/S1-00b.png',o.clip(0,255))
ap=cv2.approxPolyDP(cv2.convexHull(c[0]),9,True)[:,0]; print('hull',ap.tolist())
cv2.imwrite(S+'l.png',np.hstack([s,o]).clip(0,255)[850:])
