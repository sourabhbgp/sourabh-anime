import sys, subprocess, numpy as np
SR=48000
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
p=sys.argv[1]; x=load(p)
for t in [float(a) for a in sys.argv[2:]]:
    seg=x[int(t*SR):int((t+1.5)*SR)]
    env=np.abs(seg); env=np.convolve(env,np.ones(144)/144,'same')[::48]; env-=env.mean()
    es=np.abs(np.fft.rfft(env*np.hanning(len(env)))); ef=np.fft.rfftfreq(len(env),48/SR); m=(ef>5)&(ef<120)
    o=np.argsort(es[m])[::-1][:3]
    sp=np.abs(np.fft.rfft(seg*np.hanning(len(seg)))); f=np.fft.rfftfreq(len(seg),1/SR)
    band=lambda a,b: 10*np.log10(np.sum(sp[(f>=a)&(f<b)]**2)+1e-9)
    print(f"{t:5.1f}s AM {[round(float(v),1) for v in ef[m][o]]}  bands <500 {band(0,500):.0f} 500-2k {band(500,2000):.0f} 2-5k {band(2000,5000):.0f} >5k {band(5000,20000):.0f}")
