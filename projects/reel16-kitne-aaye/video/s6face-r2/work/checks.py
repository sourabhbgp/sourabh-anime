"""checks.py CACHE : with the push taken out, the share of pixels (%) that change from frame to frame, per part of the picture; sizes; skin light. Run from the reel folder"""
import sys,cv2,numpy as np; sys.path.insert(0,'video/s6face-r2/work'); import build as B
from concurrent.futures import ThreadPoolExecutor
C=sys.argv[1]; z0,xa,ya=B.cam(0)
def rd(f):
    z,x,y=B.cam(f); k=z0/z; i=cv2.warpAffine(cv2.imread(f'{C}/{f:04d}.png').astype(np.float32),np.float32([[k,0,(x-xa)*z0],[0,k,(y-ya)*z0]]),(1080,1920),flags=cv2.INTER_CUBIC); return cv2.GaussianBlur(i,(0,0),1.5)
def bx(a,b,c,e): return tuple(int(v) for v in ((b-ya)*z0,(e-ya)*z0,(a-xa)*z0,(c-xa)*z0))       # source px -> frame 0 px
PARTS={'eyes+brows':bx(490,365,775,500),'mouth':bx(540,575,780,690),'hair':bx(200,40,440,420),'ear':bx(335,430,415,600),'glasses arm':bx(400,435,525,470),'chin+cheek line':bx(560,690,790,765),'cloth':bx(200,850,800,1200)}
def one(f): d=np.abs(rd(f)-rd(f-1)).max(2); return f,{k:round(float((d[a:b,c:e]>14).mean()*100),1) for k,(a,b,c,e) in PARTS.items()}
with ThreadPoolExecutor(4) as p: R=dict(p.map(one,range(1,120)))
for k in PARTS: print(k,'changes on',[(f,r[k]) for f,r in R.items() if r[k]>0.1])
for f in (0,119):
    z,x,y=B.cam(f); print(f,'face (ear front to far cheek) %.1f %% of the width, from the hairline %.1f %%, head with hair and glasses %.1f %%, eyes %.1f %% down, hair top %.1f %%, chin %.1f %%, left air %d px, right air %d px'%(360*z/10.8,338*z/10.8,633*z/10.8,(463-y)*z/19.2,(29-y)*z/19.2,(741-y)*z/19.2,(198-x)*z,1080-(831-x)*z))
a,b,c,e=bx(560,250,600,290); L=[]
for f in range(0,120): i=rd(f)[a:b,c:e]; L.append(float(np.median(i.reshape(-1,3),0)@[.114,.587,.299]))
print('forehead light',[round(v) for v in L[::10]+L[-1:]],'biggest rise frame to frame',round(max(np.diff(L)),2))
