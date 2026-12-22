"""checks.py CACHE : per frame motion, brightness steps, hidden still runs, room lock. Reads the rendered frames."""
import sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
C=sys.argv[1]; CUT=[0,127,195,434,476,516,625,696]; rd=lambda f:cv2.imread(f'{C}/{f:04d}.png')
def one(f):
    a,b=rd(f-1),rd(f); d=np.abs(a.astype(np.int16)-b).max(2); g=lambda i:float(i.mean()); return f,float((d>4).mean()*100),float((d>40).mean()*100),g(b)-g(a)
cv2.setNumThreads(1)
with ThreadPoolExecutor(4) as p: R=list(p.map(one,range(1,696)))
still=[r[0] for r in R if r[1]<.02]; run=best=0; last=-9
for f in still: run=run+1 if f==last+1 else 1; last=f; best=max(best,run)
print('frames with no change from the one before:',len(still),'| longest run',best)
print('least moving frames (share of pixels changed %):',[(r[0],round(r[1],2)) for r in sorted(R,key=lambda r:r[1])[:6]])
print('biggest brightness steps inside shots:',[(r[0],round(r[3],2)) for r in sorted((r for r in R if r[0] not in CUT),key=lambda r:-abs(r[3]))[:8]])
print('biggest picture changes inside shots (% of pixels > 40):',[(r[0],round(r[2],1)) for r in sorted((r for r in R if r[0] not in CUT),key=lambda r:-r[2])[:14]])
