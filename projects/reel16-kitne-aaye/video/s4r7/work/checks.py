"""checks.py CACHE : r7 against r6. Unchanged frames equal; in the changed ones nothing moves outside the arm's box (screen px); steps frame to frame; both mp4 decoded"""
import sys,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'video/s4r7/work'); import build as N
C=sys.argv[1]; CH=set(N.CH); cv2.setNumThreads(1); rd=lambda d,f:cv2.imread(f'{C}/{d}/{f:04d}.png').astype(np.int16)
a=(N.A[...,0]>0).astype(np.uint8); a[1680:1770,1497:1590]=1
def one(f):
    x,y=rd('r6',f),rd('r7',f); d=np.abs(x-y).max(2)
    if f not in CH: return f,int(d.max()),0,None
    p,z,cx,cy=N.r5.QS[max(k for k in range(7) if N.r5.CUT[k]<=f)](f); m=N.r5.shoot(np.repeat(a[...,None]*255,3,2),z,cx,cy,(1080,1920))[...,0]; m=cv2.dilate(m,np.ones((5,5),np.uint8))>0
    return f,int(d[~m].max()),float((d>8).mean()*100),None
with ThreadPoolExecutor(5) as p: R=list(p.map(one,range(696)))
print('unchanged frames',sum(r[0] not in CH for r in R),'max difference',max(r[1] for r in R if r[0] not in CH)); print('changed frames',len(CH),'max difference outside the arm piece',max(r[1] for r in R if r[0] in CH),'| picture changed %.1f to %.1f %%'%(min(r[2] for r in R if r[0] in CH),max(r[2] for r in R if r[0] in CH)))
def step(f):
    g=lambda d:float((np.abs(rd(d,f)-rd(d,f-1)).max(2)>40).mean()*100); return f,g('r6'),g('r7')
with ThreadPoolExecutor(5) as p: T=list(p.map(step,[f for f in sorted(CH) if f-1 in CH]))
print('frame to frame change, largest rise over r6 (% of pixels):',[(f,round(u,2),round(v,2)) for f,u,v in sorted(T,key=lambda t:t[1]-t[2])[:5]])
def dec(o): return subprocess.Popen(['ffmpeg','-v','error','-threads','3','-i',o,'-vf','scale=270:480,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE).communicate()[0]
with ThreadPoolExecutor(2) as p: u,v=[np.frombuffer(q,np.uint8).reshape(-1,480,270).astype(int) for q in p.map(dec,('video/s4r6/S4-r6.mp4','video/s4r7/S4-r7.mp4'))]
k=[f for f in range(696) if f not in CH]; print('decoded frames',len(u),len(v),'| unchanged frames: mean difference',round(float(np.abs(u[k]-v[k]).mean()),3),'worst frame',round(float(np.abs(u[k]-v[k]).mean((1,2)).max()),3))
