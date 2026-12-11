"""Octave-safe pitch: for each voiced frame, pick f in 70-320 by subharmonic summation of the log spectrum, minus energy at half-harmonics (an octave-down guess has empty odd harmonics). Prints semitone histogram + the odd-harmonic test."""
import sys; sys.path.insert(0,"voice")
from check import load
import numpy as np
from scipy.signal import medfilt
SR=16000;N=16384;W=1024;G=70*2**(np.arange(0,27*4)/48)
def track(x):
    pk=np.sqrt(np.mean(x**2));r=[];w=np.blackman(W)
    for i in range(0,len(x)-W,160):
        s=x[i:i+W]
        if np.sqrt(np.mean(s**2))<pk*.35: continue
        S=np.abs(np.fft.rfft(s*w,N)); S=np.sqrt(S[:int(2600*N/SR)]); S/=S.max()
        at=lambda f:np.interp(f*N/SR,np.arange(len(S)),S,right=0)
        best=[]
        for f in G:
            k=np.arange(1,int(2400/f)+1); best.append(np.mean(at(k*f))-np.mean(at((k-.5)*f)))
        b=np.array(best); j=b.argmax()
        if b[j]>.12: r.append(G[j])
    return medfilt(np.array(r),5)
for a in sys.argv[1:]:
    f,*ab=a.split(":"); x=load(f)
    if ab: x=x[int(float(ab[0])*SR):int(float(ab[1])*SR)]
    r=track(x); h,_=np.histogram(r,bins=[70,90,110,130,150,170,190,210,240,320])
    print(f"{a.split('/')[-1]:38s} med {np.median(r):.0f} p25-75 {np.percentile(r,25):.0f}-{np.percentile(r,75):.0f} n={len(r)} hist70/90/110/130/150/170/190/210/240 {h}")
