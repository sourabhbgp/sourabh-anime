"""Notes and level of the Andantino near the new stop. run.sh fine_music.py from to out.png"""
import sys, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
a, b = map(float, sys.argv[1:3]); SR = 24000
x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a-.1),"-t",str(b-a+.4),"-i","../music/src/schubert-d959-andantino-pitman.flac","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
h = 240; W = np.hanning(1024); S = np.array([np.abs(np.fft.rfft(x[i:i+1024]*W, 8192)) for i in range(0, len(x)-1024, h)]); t = a - .1 + (np.arange(len(S))*h+512)/SR; L = np.log1p(30*S); f = np.r_[0, np.maximum(0, np.diff(L, axis=0)).sum(1)]
k = [i for i in range(3, len(f)-3) if f[i] == f[i-3:i+4].max() and f[i] > 1.6*np.median(f)]; print("onsets", " ".join("%.2f(%.0f)" % (t[i], f[i]) for i in k))
names = "C C# D D# E F F# G G# A A# B".split(); W2 = np.hanning(2400)
for c in np.arange(a, b, .1):
    i = int((c-a+.1)*SR); F = np.abs(np.fft.rfft(x[i:i+2400]*W2, 65536)); q = np.fft.rfftfreq(65536, 1/SR); P = [j for j in range(330, 5000) if F[j] == F[j-25:j+26].max() and F[j] > .2*F[330:5000].max()]; print("%.1f" % c, "%.0f dB" % (20*np.log10(np.sqrt((x[i:i+2400]**2).mean())+1e-9)), " ".join(names[round(12*np.log2(q[j]/261.63)) % 12]+str(4+round(12*np.log2(q[j]/261.63))//12) for j in P[:7]))
fig, ax = plt.subplots(2, 1, figsize=(14, 7), sharex=True); ax[0].pcolormesh(t, np.fft.rfftfreq(8192, 1/SR)[:700], 20*np.log10(S[:, :700].T+1e-4), vmin=-50, vmax=25); ax[1].plot(t, f); ax[1].set_xticks(np.arange(a, b, .2)); ax[1].grid(); plt.tight_layout(); plt.savefig(sys.argv[3], dpi=60)
