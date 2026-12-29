"""Find 2.6 s stretches with a steady dance step in a ghungroo recording."""
import sys,numpy as np
from hear import load
for f in sys.argv[1:]:
    x=load(f);h=320;x=np.diff(x,prepend=0);e=np.sqrt(np.add.reduceat(x**2,np.arange(0,len(x)-h,h)));d=np.maximum(np.diff(e,prepend=e[0]),0);res=[]
    for s in range(0,len(e)-130,15):
        w=d[s:s+130];w=w-w.mean()
        if e[s:s+130].max()<.02: continue
        a=np.correlate(w,w,"full")[129:];a=a/(a[0]+1e-12);k=np.argmax(a[17:33])+17;res.append((a[k],s*.02,k*.02))
    res.sort(reverse=True);print(f.split("/")[-1],len(x)/16000)
    seen=[]
    for v,s,p in res:
        if all(abs(s-q)>3 for q in seen):
            seen.append(s);i=int(s/.02);w=e[i:i+130];w=20*np.log10(w/w.max()+1e-4);print(f"{v:.2f} at {s:.1f} step {p:.2f} |"+"".join(" .:-=+*#%@"[int(np.clip((z+35)/4,0,9))] for z in w[::2])+"|")
        if len(seen)>7: break
