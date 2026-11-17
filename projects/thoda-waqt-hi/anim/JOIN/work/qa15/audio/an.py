import numpy as np, soundfile as sf, json, sys
from scipy import signal
a,sr=sf.read('work/qa15/audio/a24.wav'); b,_=sf.read('work/qa15/audio/a30.wav')
print('len24',len(a)/sr,'len30',len(b)/sr)
n=min(len(a),len(b)); 
# 30 vs 24 audio: xcorr lag on envelope
def env(x): 
    m=np.abs(x.mean(1)); k=int(sr*0.01); return m[:len(m)//k*k].reshape(-1,k).mean(1)
ea,eb=env(a[:n]),env(b[:n])
c=signal.correlate(eb-eb.mean(),ea-ea.mean(),'full'); lag=(c.argmax()-(len(ea)-1))*10
print('30 vs 24 envelope lag ms',lag)
d=a[:n]-b[:n]; print('diff rms dB',20*np.log10(np.sqrt((d**2).mean())+1e-12), 'max',np.abs(d).max())
# per-second diff
seg=[(i, 20*np.log10(np.sqrt((d[i*sr:(i+1)*sr]**2).mean())+1e-12)) for i in range(n//sr)]
bad=[s for s in seg if s[1]>-60]; print('seconds with 30/24 diff > -60 dB:',bad[:30])
# clipping & peaks
print('sample peak dBFS',20*np.log10(np.abs(a).max()), 'samples >=0.99:',int((np.abs(a)>=0.99).sum()))
# clicks: 2nd-derivative outliers
m=a.mean(1); dd=np.abs(np.diff(m,2)); thr=np.percentile(dd,99.99)
loc=np.where(dd>max(thr*3,0.05))[0]
groups=[]; 
for i in loc:
    if not groups or i-groups[-1][-1]>sr*0.05: groups.append([i])
    else: groups[-1].append(i)
print('click candidates (t, max d2, local p99.9 within 1s):')
for g in groups[:40]:
    i=g[0]; w=dd[max(0,i-sr//2):i+sr//2]; print(round(i/sr,3), round(dd[g].max(),4), round(np.percentile(w,99.9),4))
# dropouts: 10 ms windows below -70 dBFS while 0.5 s around is > -40
k=int(sr*0.01); r=np.sqrt((m[:len(m)//k*k].reshape(-1,k)**2).mean(1)); rd=20*np.log10(r+1e-12)
drops=[]
for i in range(25,len(rd)-25):
    if rd[i]<-70 and np.median(rd[i-25:i+25])>-45: drops.append(round(i*0.01,2))
print('dropouts',drops[:30])
# quietest 1 s windows (designed silence check)
s1=[(round(i*0.5,1), round(20*np.log10(np.sqrt((m[int(i*0.5*sr):int((i*0.5+1)*sr)]**2).mean())+1e-12),1)) for i in range(int(len(m)/sr*2)-2)]
print('quietest 1s windows',sorted(s1,key=lambda x:x[1])[:12])
# mono / phase
L,R=a[:,0],a[:,1]; corr=np.corrcoef(L,R)[0,1]
st=10*np.log10(((L**2+R**2)/2).mean()); mo=10*np.log10((((L+R)/2)**2).mean())
print('LR corr',round(corr,3),'stereo power dB',round(st,2),'mono power dB',round(mo,2),'mono loss',round(st-mo,2))
# per-scene mono loss
for nm,t0,t1 in [('S1',0,36.46),('S2',36.46,64.42),('S3',64.42,110.0),('S4',110.0,117.27),('S5',117.27,129.58)]:
    l=L[int(t0*sr):int(t1*sr)]; rr=R[int(t0*sr):int(t1*sr)]
    st=10*np.log10(((l**2+rr**2)/2).mean()); mo=10*np.log10((((l+rr)/2)**2).mean())
    # high band share > 6k
    f,p=signal.welch(m[int(t0*sr):int(t1*sr)],sr,nperseg=4096)
    hi=10*np.log10(p[f>6000].sum()/p.sum()); vh=10*np.log10(p[f>10000].sum()/p.sum()); lo=10*np.log10(p[f<150].sum()/p.sum())
    print(nm,'mono loss',round(st-mo,2),'corr',round(np.corrcoef(l,rr)[0,1],3),'energy >6k',round(hi,1),'dB  >10k',round(vh,1),' <150Hz',round(lo,1))
