"""checks.py CACHE : with the push taken out, the share of pixels (%) that change from frame to frame, per part of the picture. Run from the reel folder"""
import sys,cv2,numpy as np; sys.path.insert(0,'video/s6face/work'); import build as B
from concurrent.futures import ThreadPoolExecutor
C=sys.argv[1]
def rd(f): s=B.push(f); i=cv2.warpAffine(cv2.imread(f'{C}/{f:04d}.png').astype(np.float32),np.float32([[1/s,0,B.CX*1080*(1-1/s)],[0,1/s,B.CY*1920*(1-1/s)]]),(1080,1920),flags=cv2.INTER_CUBIC); return cv2.GaussianBlur(i,(0,0),1.5)
PARTS={'eyes':(440,620,330,610),'mouth':(620,840,280,600),'hair':(280,440,140,600),'glasses':(480,520,610,650),'body':(860,1800,60,560),'cuff+arm':(980,1250,640,960)}
def one(f): d=np.abs(rd(f)-rd(f-1)).max(2); return f,{k:round(float((d[a:b,c:e]>14).mean()*100),1) for k,(a,b,c,e) in PARTS.items()}
with ThreadPoolExecutor(4) as p: R=dict(p.map(one,range(8,120)))
for k in PARTS: print(k,'changes on',[(f,r[k]) for f,r in R.items() if r[k]>0])
m=[cv2.imread(f'{C}/{f:04d}.png').astype(np.float32)[640:700,390:430].mean((0,1))[::-1].round().astype(int).tolist() for f in (28,60,70,80,90,100,110,119)]; print('cheek RGB at 28 60 70 80 90 100 110 119',m)
