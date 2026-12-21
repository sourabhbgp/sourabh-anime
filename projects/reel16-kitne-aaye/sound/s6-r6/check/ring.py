"""The last note: level every 0.1 s as it is, with r5's fade divided out, and how fast real notes of this playing die"""
import numpy as np, soundfile as sf
SR=48000; m=sf.read("../s6/stems-r5/music-theme.wav",always_2d=True)[0]; t=np.arange(len(m))/SR; f=np.interp(t,[0,33.5,33.99,99],[1,1,0,0])**1.5; raw=m/np.maximum(f,1e-3)[:,None]
d=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); L=lambda x,a,b:" ".join("%.1f:%.0f"%(q,d(x[int(q*SR):int((q+.1)*SR)])) for q in np.arange(a,b,.1))
print("theme  ",L(m,29.0,34)); print("no fade",L(raw,32.2,33.95))
