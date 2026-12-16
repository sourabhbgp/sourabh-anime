"""Per-frame level, f1 and brightness of stems, FILM frames. levels.py from to"""
import numpy as np, soundfile as sf,sys
S='sound/s1/stems-r2/'; sr=48000; h=1600
def m(n):
    x,s=sf.read(S+n+'.wav'); assert s==sr; x=x.mean(1) if x.ndim>1 else x
    return x
D={n:m(n) for n in('voice','laugh','breath')}; off=120 if len(D['voice'])<27*sr else 0
def info(x,f):
    i=f-off; s=x[i*h:(i+1)*h]; r=20*np.log10(np.sqrt((s**2).mean())+1e-9); F=np.abs(np.fft.rfft(s*np.hanning(len(s)),4096)); q=np.fft.rfftfreq(4096,1/sr); k=(q>250)&(q<1100)
    lo=F[(q>200)&(q<1000)].sum(); return r,q[k][F[k].argmax()],F[(q>1000)&(q<3000)].sum()/lo,F[q>4000].sum()/lo
print('offset',off)
for f in range(int(sys.argv[1]),int(sys.argv[2])):
    a=info(D['voice'],f); b=info(D['laugh'],f)[0]; c=info(D['breath'],f)[0]
    print(f"{f:3d} {f/30:5.2f} v{a[0]:6.1f} f1~{a[1]:5.0f} mid{a[2]:5.2f} hi{a[3]:5.2f} {'#'*max(0,int((a[0]+55)/1.5)):28s} L{b:6.1f} B{c:6.1f}")
