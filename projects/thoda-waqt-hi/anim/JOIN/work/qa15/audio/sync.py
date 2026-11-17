import numpy as np, soundfile as sf
from scipy import signal
W='work/qa15/audio/'
v24=np.fromfile(W+'v24.raw',np.uint8).reshape(-1,96,54).astype(np.float32)
v30=np.fromfile(W+'v30.raw',np.uint8).reshape(-1,96,54).astype(np.float32)
print(len(v24),len(v30))
# picture offset: for sample times t, find best 30fps frame for 24fps frame and give its time offset (sub-frame by parabola)
res=[]
for f24 in range(12,len(v24)-12,24):
    t=f24/24; c=int(round(t*30)); cand=range(max(0,c-6),min(len(v30),c+7))
    e=[np.abs(v30[j]-v24[f24]).mean() for j in cand]; j=list(cand)[int(np.argmin(e))]
    res.append((round(t,2), round((j/30-t)*1000), round(min(e),2)))
for nm,a,b in [('S1',0,36.4),('S2',36.5,64),('S3',64.8,109.6),('S4',110.4,116.9),('S5',117.7,129.5)]:
    r=[x for x in res if a<=x[0]<=b and x[2]<6]
    off=[x[1] for x in r]; print(nm,'picture 30-24 offset ms median',np.median(off),'range',min(off),max(off),'n',len(r))
a,sr=sf.read(W+'a24.wav'); b,_=sf.read(W+'a30.wav')
for nm,t0,t1 in [('S1',1,35),('S2',38,63),('S3',66,108),('S4',111,116),('S5',118,129)]:
    x=a[int(t0*sr):int(t1*sr)].mean(1); best=None
    for lag in range(-int(0.08*sr),int(0.08*sr),24):
        y=b[int(t0*sr)+lag:int(t1*sr)+lag].mean(1); r=np.dot(x,y)/np.sqrt(np.dot(x,x)*np.dot(y,y))
        if best is None or r>best[0]: best=(r,lag)
    print(nm,'audio 30-24 offset ms',round(best[1]/sr*1000,1),'corr',round(best[0],4))
