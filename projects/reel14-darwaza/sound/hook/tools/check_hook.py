"""Checks for the hook bed: envelope per 50 ms of each stem, stop and thud timing, band levels per shot."""
import subprocess, numpy as np, sys
SR=48000
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
def d(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
b=load(sys.argv[1] if len(sys.argv)>1 else "hook-bed.wav")
print("len %.3f s"%(len(b)/SR))
for k in ["bell","beds","fx"]:
    x=load(f"stems/{k}.wav"); H=SR//20
    print(f"{k:5s}", " ".join(f"{d(x[i:i+H]):.0f}" for i in range(0,len(x)-H,H)))
bell=load("stems/bell.wav")
for t0 in [6.30,6.35,6.38,6.39,6.40,6.41,6.42,6.45,6.50,6.55]:
    i=int(t0*SR); print(f"bell {t0:.2f}-{t0+0.01:.2f}: {d(bell[i:i+480]):.0f} dB")
fx=load("stems/fx.wav"); i0=int(3.98*SR); seg=np.abs(fx[i0:i0+int(0.06*SR)])
pk=np.argmax(seg>0.5*seg.max()); print("thud transient at %.4f s"%(3.98+pk/SR))
def band(x,a,b_):
    sp=np.abs(np.fft.rfft(x*np.hanning(len(x)))); f=np.fft.rfftfreq(len(x),1/SR); return 10*np.log10(np.sum(sp[(f>=a)&(f<b_)]**2)+1e-9)
for name,t0,t1 in [("H1 inside",0.2,1.1),("H5 muffled",4.2,4.85),("H6 door",4.95,5.2)]:
    s=bell[int(t0*SR):int(t1*SR)]; print(f"bell {name}: total {d(s):.1f} dB, <500 {band(s,0,500):.0f}, 500-2k {band(s,500,2000):.0f}, 2-5k {band(s,2000,5000):.0f}, >5k {band(s,5000,24000):.0f}")
