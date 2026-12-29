"""Laugh check: AST labels that matter, finer pitch and formants. who.py file@start+dur"""
import sys,numpy as np
from hear import load
from transformers import pipeline
c=pipeline("audio-classification",model="MIT/ast-finetuned-audioset-10-10-0.4593",device="cpu")
for a in sys.argv[1:]:
    f,r=a.split("@");s,d=map(float,r.split("+"));x=load(f)[int(s*16000):int((s+d)*16000)].copy();x*=.5/abs(x).max()
    p={o["label"]:o["score"] for o in c({"raw":x,"sampling_rate":16000},top_k=527)}
    o=[]
    for i in range(0,len(x)-640,160):
        w=x[i:i+640]
        if np.sqrt((w**2).mean())<.03: continue
        w=(w-w.mean())*np.hanning(640);q=np.fft.irfft(abs(np.fft.rfft(w,2048))**2);q=q/q[0];k=np.argmax(q[26:200])+26
        if q[k]>.4:o.append(16000/k)
    e=[np.sqrt((x[i:i+800]**2).mean()) for i in range(0,len(x)-800,800)];d_=20*np.log10(np.array(e)/max(e)+1e-4)
    S=abs(np.fft.rfft(x))**2;fr=np.fft.rfftfreq(len(x),1/16000)
    print(a.split("fs-")[1],"f0 p25/50/75",np.percentile(o,[25,50,75]).round() if o else None,"centroid",round((S*fr).sum()/S.sum()),
      {k:round(p.get(k,0),2) for k in("Laughter","Giggle","Belly laugh","Chuckle, chortle","Male speech, man speaking","Female speech, woman speaking","Child speech, kid speaking","Baby laughter")},"|"+"".join(" .:-=+*#%@"[int(np.clip((v+45)/5,0,9))] for v in d_)+"|")
