"""Melody of a solo instrument: note names over time. notes.py file[@start+dur]"""
import sys,numpy as np
from hear import load
N="C C# D Eb E F F# G Ab A Bb B".split()
for a in sys.argv[1:]:
    f,_,r=a.partition("@");x=load(f)
    if r:s,d=map(float,r.split("+"));x=x[int(s*16000):int((s+d)*16000)]
    x=x/abs(x).max();o=[]
    for i in range(0,len(x)-1600,800):
        w=x[i:i+1600]
        if np.sqrt((w**2).mean())<.02:o.append(None);continue
        w=(w-w.mean())*np.hanning(1600);c=np.fft.irfft(abs(np.fft.rfft(w,4096))**2);n=np.fft.irfft(abs(np.fft.rfft(np.hanning(1600),4096))**2);c=c/c[0]/(n/n[0]+.02);k=np.argmax(c[20:220]>.9*c[20:220].max())+20
        while k<219 and c[k+1]>c[k]:k+=1
        o.append(round(12*np.log2(16000/k/440)+69) if c[k]>.5 else None)
    out=[];p=0
    for v in o+[-1]:
        if v!=p:
            if p!=0:out.append((p,cnt))
            p=v;cnt=0
        cnt+=1
    print(a,round(len(x)/16000,1));print("  "," ".join((f"{N[v%12]}{v//12-1}" if v else "-")+f":{c*.05:.1f}" for v,c in out if c>=3))
    h=np.zeros(12)
    for v in o:
        if v:h[v%12]+=.05
    print("   time per note:",{N[i]:round(h[i],1) for i in np.argsort(-h) if h[i]>.3})
