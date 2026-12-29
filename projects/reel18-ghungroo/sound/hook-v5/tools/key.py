"""Key estimate (Krumhansl) and tuning. key.py wav[@start+dur]..."""
import sys,numpy as np
from hear import load
N="C C# D Eb E F F# G Ab A Bb B".split();MA=[6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88];MI=[6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17]
for a in sys.argv[1:]:
    f,_,r=a.partition("@");x=load(f)
    if r:s,d=map(float,r.split("+"));x=x[int(s*16000):int((s+d)*16000)]
    c=np.zeros(12);dev=[]
    for i in range(0,len(x)-8192,4096):
        S=abs(np.fft.rfft(x[i:i+8192]*np.hanning(8192),32768));f_=np.fft.rfftfreq(32768,1/16000)
        for k in range(200,3300):
            if S[k]>S[k-1] and S[k]>S[k+1] and S[k]>.05*S.max():
                m=69+12*np.log2(f_[k]/440);c[round(m)%12]+=S[k];dev.append((m-round(m),S[k]))
    q=sorted([(np.corrcoef(np.roll(MA,k),c)[0,1],N[k]+" major") for k in range(12)]+[(np.corrcoef(np.roll(MI,k),c)[0,1],N[k]+" minor") for k in range(12)],reverse=True)[:3]
    d=np.array(dev);print(a.split("/")[-1],[(n,round(v,2)) for v,n in q],"cents",round(100*np.average(d[:,0],weights=d[:,1])))
