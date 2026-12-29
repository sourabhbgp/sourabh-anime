import sys,numpy as np
from hear import load
for a in sys.argv[1:]:
    f,r=a.split("@");s,e=map(float,r.split("-"));x=load(f)[int(s*16000):int(e*16000)];h=[];o=[]
    for i in range(0,len(x)-640,160):
        w=x[i:i+640]
        if np.sqrt((w**2).mean())<.012: continue
        w=(w-w.mean())*np.hanning(640);q=np.fft.irfft(abs(np.fft.rfft(w,2048))**2);n=np.fft.irfft(abs(np.fft.rfft(np.hanning(640),2048))**2);q=q/q[0]/(n/n[0]+1e-3)
        k=np.argmax(q[32:200])+32;h.append(q[k]);o+=[16000/k] if q[k]>.6 else []
    print(a,"voiced share",round(np.mean(np.array(h)>.6),2),"f0 10/50/90",np.percentile(o,[10,50,90]).round())
