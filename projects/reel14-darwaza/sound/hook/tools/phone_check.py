"""phone sim (mono, 300-3400 Hz): each event's level vs the 300 ms before; peaks per event"""
import subprocess, numpy as np, sys
SR=48000
f=sys.argv[1] if len(sys.argv)>1 else "hook-bed.wav"
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300:p=2,lowpass=f=3400:p=2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
raw=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
d=lambda a: 20*np.log10(np.sqrt(np.mean(a**2))+1e-12)
ev={"creak":1.32,"phone":1.72,"step1":2.10,"slap1":2.20,"step2":2.70,"catch":2.93,"gasp":3.24,"THUD":4.00,"snap+giggle":4.90,"stop":6.40,"run":6.52,"moth":7.45,"crow":8.20,"scooter":8.4,"young bell":9.05}
for k,t in ev.items():
    i=int(t*SR); w=int(0.01*SR)
    ev_=[d(x[j:j+w]) for j in range(i-w, i+int(0.25*SR), w)]
    bf=[d(x[j:j+w]) for j in range(max(0,i-int(0.35*SR)), i-2*w, w)]
    pk=20*np.log10(np.abs(raw[i:i+int(0.3*SR)]).max())
    print(f"{k:12s} {t:5.2f}  phone-band: loudest 10 ms {max(ev_)-np.median(bf):+5.1f} dB over the median before   full-band peak {pk:6.1f} dBFS")
