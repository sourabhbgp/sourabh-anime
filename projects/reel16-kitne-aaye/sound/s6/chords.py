"""Last 45 s of the Andantino: onsets, level, lowest strong pitch. bash run.sh chords.py from to"""
import sys, subprocess, numpy as np
a, b = map(float, sys.argv[1:3]); SR = 24000
x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i","../music/src/schubert-d959-andantino-pitman.flac","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
h=480; n=len(x)//h-4; W=np.hanning(2048); S=np.array([np.abs(np.fft.rfft(x[i*h:i*h+2048]*W)) for i in range(n)]); L=np.log1p(50*S); f=np.r_[0,np.maximum(0,np.diff(L,axis=0)).sum(1)]
th=np.median(f)+2.5*np.std(f); last=-99
for i in range(1,n-1):
    if f[i]>th and f[i]==f[max(0,i-6):i+7].max() and i-last>6:
        last=i; s=x[i*h+1200:i*h+1200+12000]; F=np.abs(np.fft.rfft(s*np.hanning(len(s)),65536)); q=np.fft.rfftfreq(65536,1/SR); k=[j for j in range(120,int(1200*65536/SR)) if F[j]==F[j-12:j+13].max() and F[j]>.12*F.max()]
        print("%.2f  rms %.0f  "%(a+i*h/SR,20*np.log10(np.sqrt((s**2).mean())+1e-9))+" ".join("%d"%q[j] for j in k[:9]))
