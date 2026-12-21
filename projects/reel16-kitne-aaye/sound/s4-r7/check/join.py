"""Piano over the cut into scene 5, new and present, every 0.1 s, and the spectrum step at the handover"""
import numpy as np, soundfile as sf
SR=48000; n=sf.read("stems/music-for-s5.wav")[0]; o=sf.read("../s5/stems-r3/music-with-4s-more.wav")[0]; m=sf.read("stems/music.wav")[0]
d=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); L=lambda x,a,b:" ".join("%.1f:%.0f"%(t,d(x[int(t*SR):int((t+.1)*SR)])) for t in np.arange(a,b,.1))
print("end of scene 4", L(m,20.9,21.45)); print("new ", L(n,0,3)); print("old ", L(o,0,3)); print("step at the cut: end %.4f, start %.4f"%(m[-1].mean(), n[0].mean()), "| biggest sample step 1.3 to 2.2: new %.4f old %.4f"%(abs(np.diff(n[int(1.3*SR):int(2.2*SR)],axis=0)).max(), abs(np.diff(o[int(1.3*SR):int(2.2*SR)],axis=0)).max()))
print("from 1.75 on, new minus old: %.1f dB (old %.1f)"%(d(n[int(1.75*SR):int(16*SR)]-o[int(1.75*SR):int(16*SR)]), d(o[int(1.75*SR):int(16*SR)])))
