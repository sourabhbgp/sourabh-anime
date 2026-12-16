"""Per-frame level (dB) and spectral centroid of the voice and laugh stems, scene 1 f0-198."""
import numpy as np, soundfile as sf
def m(p): x,sr=sf.read(p); return (x.mean(1) if x.ndim>1 else x),sr
S='sound/s1/stems/'
d={n:m(S+n+'.wav') for n in('voice','laugh','laugh-boy')}
sr=d['voice'][1]; h=sr//30
def info(x,i):
    s=x[i*h:(i+1)*h]; r=20*np.log10(np.sqrt((s**2).mean())+1e-9); F=np.abs(np.fft.rfft(s*np.hanning(len(s)),4096)); f=np.fft.rfftfreq(4096,1/sr)
    lo=F[(f>200)&(f<1000)].sum();mid=F[(f>1000)&(f<3000)].sum();hi=F[f>4000].sum(); k=(f>250)&(f<1100); return r,f[k][F[k].argmax()],mid/lo,hi/lo
for i in range(204):
    a=info(d['voice'][0],i); b=info(d['laugh'][0],i)[0]; c=info(d['laugh-boy'][0],i)[0]
    print(f"{i:3d} {i/30:5.2f} v{a[0]:6.1f} f1~{a[1]:5.0f} mid{a[2]:5.2f} hi{a[3]:5.2f} {'#'*max(0,int((a[0]+55)/1.5)):28s} L{b:6.1f} B{c:6.1f}")
