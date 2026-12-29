"""Per phrase: length, loudness, pitch median/p90, effort (1-4 kHz minus 100-1000 Hz), stress p95-p30. Phrases = take@a-b,c-d,e-f"""
import sys,numpy as np
from hear import load
for a in sys.argv[1:]:
    f,r=a.split("@");x=load(f);print(f.split("/")[-1])
    for n,p in zip(("Mummy","Yeh kya","Is umar","Sharam"),r.split(",")):
        s,e=map(float,p.split("-"));y=x[int(s*16000):int(e*16000)];S=abs(np.fft.rfft(y))**2;q=np.fft.rfftfreq(len(y),1/16000);o=[]
        for i in range(0,len(y)-640,160):
            w=y[i:i+640]
            if np.sqrt((w**2).mean())<.015:continue
            w=(w-w.mean())*np.hanning(640);c=np.fft.irfft(abs(np.fft.rfft(w,2048))**2);c=c/c[0];k=np.argmax(c[32:200])+32
            if c[k]>.4:o.append(16000/k)
        d=[20*np.log10(np.sqrt((y[i:i+480]**2).mean())+1e-9) for i in range(0,len(y)-480,160)]
        b=lambda l,h:10*np.log10(S[(q>l)&(q<h)].sum());P=np.percentile
        print(f"  {n:8s} {e-s:.2f}s rms {10*np.log10((y**2).mean()):.1f} p95 {P(d,95):.1f} f0 {P(o,50):.0f} p90 {P(o,90):.0f} effort {b(1000,4000)-b(100,1000):.1f} stress {P(d,95)-P(d,30):.1f}")
