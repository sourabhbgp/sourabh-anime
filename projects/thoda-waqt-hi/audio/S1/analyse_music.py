"""Music take shape: loudness per 2 s, percussive share (median-filter HPSS), onset density. analyse.py file..."""
import sys, subprocess, numpy as np
from scipy import signal, ndimage
SR = 22050
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
    f, t, Z = signal.stft(x, SR, nperseg=2048, noverlap=1536); S = np.abs(Z)
    H = ndimage.median_filter(S, size=(1, 17)); P = ndimage.median_filter(S, size=(17, 1))
    perc = np.sum((P > H) * S**2) / np.sum(S**2)
    hop = 512 / SR; per2 = int(2 / hop)
    e = 10*np.log10(np.convolve(x**2, np.ones(SR*2)/(SR*2), 'same')[::SR*2] + 1e-10)
    flux = np.maximum(0, np.diff(S, axis=1)).sum(0); thr = np.median(flux) * 3
    ons = np.flatnonzero((flux[1:-1] > thr) & (flux[1:-1] > flux[:-2]) & (flux[1:-1] >= flux[2:])) * hop
    print(f"{p}: {len(x)/SR:.1f}s  percussive share {perc:.1%}  onsets/min {len(ons)/(len(x)/SR)*60:.0f}")
    print("  dB per 2s:", " ".join(f"{v:.0f}" for v in e))
