"""hall-t3 + S7-photo pasted (frame, garland, its soft shadow), not redrawn -> S8-hall-day."""
import numpy as np
from PIL import Image
from scipy.ndimage import binary_fill_holes, binary_opening, gaussian_filter, label
h=np.asarray(Image.open('hall-t3.png').convert('RGB').resize((941,1672),3)).astype(float)
h[600:632,38:49]=h[570:602,38:49]                       # small mark on the door frame
p=np.asarray(Image.open('../../frames/S7-photo.png').convert('RGB')).astype(float)
x0,y0,x1,y1=80,200,860,1230; c=p[y0:y1,x0:x1]
wall=np.median(p[1250:1500].reshape(-1,3),0)
d=np.abs(c-wall).max(-1); sat=c.max(-1)-c.min(-1)
m=(d>70)|(sat>95); m=binary_opening(binary_fill_holes(m),iterations=2); l,n=label(m); m=l==np.argmax(np.bincount(l.ravel())[1:])+1
al=gaussian_filter(m.astype(float),.7)
sh=np.clip((c/wall).mean(-1),.6,1); sh=np.where(m,1,sh)
k=.16*941/ (np.ptp(np.where(m.any(0))[0])+1)
W,H=round((x1-x0)*k),round((y1-y0)*k)
rz=lambda a:np.asarray(Image.fromarray(a.astype('float32')).resize((W,H),Image.BOX if 0 else Image.LANCZOS))
al2=np.clip(rz(al),0,1)[...,None]; sh2=np.clip(rz(sh),0,1)[...,None]; pm=np.stack([rz(c[...,i]*al) for i in range(3)],-1)
ys,xs=np.where(m); cx,cy=(xs.min()+xs.max())/2*k,(ys.min()+ys.max())/2*k
X,Y=round(.34*941-cx),round(.195*1672-cy)
r=h[Y:Y+H,X:X+W]; TONE=.93                                # same flat light as the room
h[Y:Y+H,X:X+W]=r*sh2*(1-al2)+np.clip(pm,0,255)*TONE
Image.fromarray(h.round().clip(0,255).astype('uint8')).save('S8-hall-day.png')
print('photo box %',X/9.41+xs.min()*k/9.41,X/9.41+xs.max()*k/9.41,(Y+ys.min()*k)/16.72,(Y+ys.max()*k)/16.72)
