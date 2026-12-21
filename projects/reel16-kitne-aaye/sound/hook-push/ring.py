"""level every 0.1 s and strongest partials after the strike. ring.py file:from:to ..."""
import sys, subprocess, numpy as np
for a in sys.argv[1:]:
    p, s, e = a.split(":"); s, e = float(s), float(e); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","44100","-f","f32le","-"],capture_output=True).stdout, np.float32)[int(s*44100):int(e*44100)]
    n = 4410; print(p.split("/")[-1], s, e, "dB/0.1s", " ".join("%.0f" % (20*np.log10(np.sqrt((x[i:i+n]**2).mean())+1e-9)) for i in range(0, len(x)-n, n)))
    y = x[n:n*6]; S = np.abs(np.fft.rfft(y*np.hanning(len(y)), 131072)); q = np.fft.rfftfreq(131072, 1/44100); k = [j for j in range(600, 36000) if S[j] == S[max(0,j-90):j+91].max() and S[j] > .06*S[600:36000].max()]; k.sort(key=lambda j: -S[j]); print("    partials", " ".join("%.0f" % q[j] for j in k[:12]), "| centroid %.0f" % ((S**2*q)[600:36000].sum()/(S**2)[600:36000].sum()))
