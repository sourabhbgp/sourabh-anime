"""The bed: every rendered frame of round 3 against round 2's, pixel for pixel; then the two mp4s"""
import cv2,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as E
S='/private/tmp/claude-501/s/215470627975/scratchpad/cache/'
def d(f):
    a,b=(cv2.imread(f'{S}{k}/{f:04d}.png') for k in ('s6old','s6')); q=np.abs(a.astype(np.int16)-b).max(2)>0
    if not q.any(): return f,0,None
    y,x=np.nonzero(q); return f,int(q.sum()),(int(x.min()),int(y.min()),int(x.max()),int(y.max()))
with E(4) as e: r=[t for t in e.map(d,range(300)) if t[1]]
print('frames with ANY different pixel:',r)
def rd(p):
    c=cv2.VideoCapture(p); o=[]
    while True:
        k,i=c.read()
        if not k: return o
        o.append(cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA).astype(np.int16))
a,b=rd('video/s6bed-r2/S6-1-r2.mp4'),rd('video/s6bed-r3/S6-1-r3.mp4'); ch={t[0] for t in r}; v=[float(np.abs(x-y).mean()) for x,y in zip(a,b)]
print('mp4 frames',len(a),len(b),'worst mean diff outside changed frames %.3f'%max(v[f] for f in range(300) if f not in ch))
