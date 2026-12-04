"""Envelope map: 0.25 s RMS dBFS per file, plus dominant freq and amplitude-modulation (trill) rate of loud part."""
import sys, subprocess, numpy as np
SR=48000
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
for p in sys.argv[1:]:
    x=load(p); H=SR//4
    e=[20*np.log10(np.sqrt(np.mean(x[i:i+H]**2))+1e-9) for i in range(0,len(x)-H,H)]
    print(f"== {p.split('/')[-1]} {len(x)/SR:.1f}s floor {np.percentile(e,10):.0f}")
    print("  ", " ".join(f"{v:.0f}" for v in e))
    loud=x[np.argmax(e)*H: np.argmax(e)*H+SR]
    sp=np.abs(np.fft.rfft(loud*np.hanning(len(loud)))); f=np.fft.rfftfreq(len(loud),1/SR)
    pk=np.argsort(sp)[::-1]; fs=[]
    for i in pk:
        if all(abs(f[i]-g)>60 for g in fs): fs.append(f[i])
        if len(fs)==5: break
    env=np.abs(loud); env=np.convolve(env,np.ones(96)/96,'same')[::48]; env-=env.mean()
    es=np.abs(np.fft.rfft(env)); ef=np.fft.rfftfreq(len(env),48/SR); m=(ef>8)&(ef<80)
    print(f"   peaks Hz {[int(v) for v in fs]}  AM rate {ef[m][np.argmax(es[m])]:.1f} Hz")
