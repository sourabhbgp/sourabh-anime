"""Pitch (median, p10-p90 spread in semitones), F1-F3 (LPC on voiced frames) and Whisper text per take."""
import subprocess, sys, numpy as np
from pathlib import Path
SR = 16000
def load(p):
    raw = subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
def f0_track(x, fmin=75, fmax=500, win=0.04, hop=0.01):
    n, h = int(win*SR), int(hop*SR); out=[]
    for i in range(0, len(x)-n, h):
        f = x[i:i+n]
        if np.sqrt(np.mean(f**2)) < 0.02: continue
        f = f - f.mean()
        d = np.array([np.sum((f[:-t]-f[t:])**2) for t in range(1, int(SR/fmin))])
        cm = d*np.arange(1,len(d)+1)/np.maximum(np.cumsum(d),1e-9)
        lo = int(SR/fmax)
        t = lo + np.argmin(cm[lo:])
        if cm[t] < 0.25: out.append(SR/(t+1))
    return np.array(out)
def formants(x, order=12):
    n, h = int(0.03*SR), int(0.01*SR); F=[]
    x = np.append(x[0], x[1:]-0.63*x[:-1])
    for i in range(0, len(x)-n, h):
        f = x[i:i+n]*np.hamming(n)
        if np.sqrt(np.mean(f**2)) < 0.02: continue
        r = np.correlate(f,f,'full')[n-1:n+order]
        R = np.array([[r[abs(a-b)] for b in range(order)] for a in range(order)])
        try: a = np.linalg.solve(R, -r[1:order+1])
        except Exception: continue
        roots = [z for z in np.roots(np.r_[1,a]) if np.imag(z) > 0]
        fr = sorted(np.angle(roots)*SR/(2*np.pi)); bw = []
        fr = [f_ for f_ in fr if 200 < f_ < 4000]
        if len(fr) >= 3: F.append(fr[:3])
    return np.median(np.array(F), axis=0) if F else [0,0,0]
import mlx_whisper
for p in sys.argv[1:]:
    x = load(p); f0 = f0_track(x)
    med = np.median(f0); spread = 12*np.log2(np.percentile(f0,90)/np.percentile(f0,10))
    F = formants(x)
    txt = mlx_whisper.transcribe(str(p), language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["text"]
    print(f"{Path(p).stem:10} f0 {med:5.0f} Hz  spread {spread:4.1f} st  F1-3 {F[0]:4.0f} {F[1]:4.0f} {F[2]:4.0f}  dur {len(x)/SR:4.1f}s")
    Path(Path(p).stem + ".heard.txt").write_text(txt)
