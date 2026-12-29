"""Find isolated strikes and soft rings: onsets with quiet before, peak, decay, spectral centroid."""
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
for i in sys.argv[1:]:
    x,sr=sf.read(f"src/fs-{i}.wav"); x=x.mean(1) if x.ndim>1 else x
    n=sr//100; e=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-7)
    print("==",i,"floor",np.percentile(e,5).round(1),"median",np.median(e).round(1),"max",e.max().round(1))
    c=[]
    for k in range(40,len(e)-80):
        pre=e[k-15:k-2].max(); pk=e[k:k+4].max()
        if pk-pre>10 and e[k]-e[k-1]>5:
            s=x[k*n:(k+25)*n]; S=abs(np.fft.rfft(s*np.hanning(len(s))))**2; f=np.fft.rfftfreq(len(s),1/sr)
            c.append((k/100,pre,pk,(S*f).sum()/S.sum(),S[f<400].sum()/S.sum(),[int(e[k+j]) for j in (5,10,20,30,40,60,79)]))
    u=[]
    for r in c:
        if not u or r[0]-u[-1][0]>.15:u.append(r)
    u.sort(key=lambda r:-(r[2])) 
    for r in u[:22]: print(f"{r[0]:7.2f}s pre{r[1]:6.1f} pk{r[2]:6.1f} cent{r[3]:6.0f} low{r[4]:.2f} dec{r[5]}")
