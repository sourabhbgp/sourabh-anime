"""Timbre distance (MFCC mean+std, z-scored) of each Friend A candidate to Chinku (BETA) on the same line,
and how close Whisper's text is to the script (character similarity, no Devanagari printed)."""
import subprocess, sys, difflib, numpy as np
from pathlib import Path
from scipy.fftpack import dct
SR = 16000
def load(p):
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
def mel_fb(n=40, nfft=512):
    m = lambda f: 2595*np.log10(1+f/700); im = lambda v: 700*(10**(v/2595)-1)
    b = np.floor((nfft+1)*im(np.linspace(m(60), m(7600), n+2))/SR).astype(int)
    fb = np.zeros((n, nfft//2+1))
    for i in range(n):
        for k in range(b[i], b[i+1]): fb[i,k] = (k-b[i])/max(1,b[i+1]-b[i])
        for k in range(b[i+1], b[i+2]): fb[i,k] = (b[i+2]-k)/max(1,b[i+2]-b[i+1])
    return fb
FB = mel_fb()
def mfcc(x):
    fr = np.lib.stride_tricks.sliding_window_view(x, 512)[::160]*np.hamming(512)
    fr = fr[np.sqrt((fr**2).mean(1)) > 0.02]
    M = np.log((np.abs(np.fft.rfft(fr, 512))**2)@FB.T + 1e-10)
    c = dct(M, norm='ortho', axis=1)[:, 1:20]
    return np.r_[c.mean(0), c.std(0)]
target = sys.argv[1]
names = sorted(p.stem for p in Path('.').glob('*.mp3'))
E = {n: mfcc(load(n+'.mp3')) for n in names}
A = np.array(list(E.values())); Z = {n: (E[n]-A.mean(0))/(A.std(0)+1e-6) for n in names}
for n in names:
    h = Path(n+'.heard.txt').read_text().strip()
    sim = difflib.SequenceMatcher(None, h.replace('।','').replace(',',''), target).ratio()
    print(f"{n:8} timbre to chinku {np.linalg.norm(Z[n]-Z['chinku']):5.2f}   whisper match {sim:.2f}")
