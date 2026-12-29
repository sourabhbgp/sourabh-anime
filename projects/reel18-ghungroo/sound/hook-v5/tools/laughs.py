"""Voiced pitch track of laughs, per 0.5 s: laughs.py file..."""
import sys,numpy as np
from hear import load
for f in sys.argv[1:]:
    x=load(f);x=x/abs(x).max();all_=[];row=[]
    for s in range(0,min(len(x),16000*16),8000):
        o=[]
        for i in range(s,min(s+8000,len(x)-640),160):
            w=x[i:i+640]
            if np.sqrt((w**2).mean())<.05: continue
            w=(w-w.mean())*np.hanning(640);a=np.fft.irfft(abs(np.fft.rfft(w,2048))**2);a=a/a[0];k=np.argmax(a[26:200])+26
            if a[k]>.4:o.append(16000/k)
        all_+=o;row.append(f"{np.median(o):.0f}" if len(o)>4 else "-")
    print(f.split("/")[-1],round(len(x)/16000,1),"median",round(np.median(all_)) if all_ else None," ".join(row))
