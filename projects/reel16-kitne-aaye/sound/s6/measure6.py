"""Pitch, speed, level of cut lines against his approved takes. run.sh measure6.py   (cuts = CUTS below: file, from, to, syllables, who)"""
import subprocess, numpy as np, parselmouth, pyloudnorm as pl, json, sys
from cuts import NEW, OLD
def row(name, p, a, b, syl, who):
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float)[int(a*48000):int(b*48000) if b else None]
    h = 480; n = len(x)//h; e = 20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9); on = np.where(e > e.max()-30)[0]; act = (e > e.max()-30).sum()/100
    lo, hi = {"P": (75, 330), "M": (130, 420), "C": (160, 520), "B": (75, 420)}[who]
    s = parselmouth.Sound(x, 48000); pt = s.to_pitch_ac(time_step=.01, pitch_floor=lo, pitch_ceiling=hi); f = pt.selected_array["frequency"]; v = f[f > 0]; st = 12*np.log2(np.percentile(v,90)/np.percentile(v,10))
    H = s.to_harmonicity_cc(.01, lo).values; H = H[H > -100]; X = np.abs(np.fft.rfft(x))**2; q = np.fft.rfftfreq(len(x), 1/48000); tilt = 10*np.log10(X[(q>2000)&(q<8000)].sum()/X[(q>100)&(q<1000)].sum())
    z = x if len(x) > 14400 else np.pad(x, 9600); L = pl.Meter(48000, block_size=.2).integrated_loudness(z)
    fr = lambda t: np.median(f[t][f[t]>0]) if (f[t]>0).any() else 0; N = len(f); k = max(3, N//4)
    print(f"{name:20s} {on[0]/100+a:5.2f}-{on[-1]/100+a+.01:5.2f} dur {(on[-1]-on[0]+1)/100:4.2f} syl/s {syl/act:4.1f} | f0 med {np.median(v):4.0f} p10-90 {np.percentile(v,10):3.0f}-{np.percentile(v,90):3.0f} ({st:4.1f} st) quarters {' '.join('%3.0f'%fr(slice(i*N//4,(i+1)*N//4)) for i in range(4))} | voiced {len(v)/max(1,act*100):.2f} HNR {np.median(H):4.1f} hi/lo {tilt:5.1f} | LUFS {L:5.1f}")
print("-- his approved takes"); [row(*r) for r in OLD]; print("-- new"); [row(*r) for r in NEW]
