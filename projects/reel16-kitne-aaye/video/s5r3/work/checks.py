"""checks.py CACHE MP4 : per frame motion, brightness steps, still runs; frames 306-611 against the old scene (source pictures and old mp4); encoded file against the pictures."""
import sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
C,V=sys.argv[1:3]; CUT=[0,69,102,135,231,306,393,612]; rd=lambda f:cv2.imread(f'{C}/{f:04d}.png'); cv2.setNumThreads(1)
def one(f): a,b=rd(f-1),rd(f); d=np.abs(a.astype(np.int16)-b).max(2); return f,float((d>4).mean()*100),float((d>40).mean()*100),float(b.mean()-a.mean()),float(b.mean())
with ThreadPoolExecutor(4) as p: R=list(p.map(one,range(1,612)))
still=[r[0] for r in R if r[1]<.02]; run=best=0; last=-9
for f in still: run=run+1 if f==last+1 else 1; last=f; best=max(best,run)
IN=[r for r in R if r[0] not in CUT]
print('frames without change:',len(still),still[:20],'longest run',best,'| darkest frame mean',min(r[4] for r in R))
print('least moving:',[(r[0],round(r[1],2)) for r in sorted(R,key=lambda r:r[1])[:8]])
print('biggest brightness steps inside shots:',[(r[0],round(r[3],2)) for r in sorted(IN,key=lambda r:-abs(r[3]))[:8]])
print('biggest changes inside shots:',[(r[0],round(r[2],1)) for r in sorted(IN,key=lambda r:-r[2])[:16]])
n,o=cv2.VideoCapture(V),cv2.VideoCapture('video/s5r2/S5-r2.mp4'); o.set(1,201); q=[];s=[];k=0
while 1:
    ok,a=n.read()
    if not ok: break
    if k%4==0: s.append(cv2.PSNR(a,rd(k)))
    if k>=306: ok,b=o.read(); q.append(cv2.PSNR(a,b))
    k+=1
print('mp4 frames',k,'| mp4 against pictures dB min',round(min(s),1),'| 306-611 against old mp4: n',len(q),'dB min',round(min(q),1),'mean',round(float(np.mean(q)),1))
