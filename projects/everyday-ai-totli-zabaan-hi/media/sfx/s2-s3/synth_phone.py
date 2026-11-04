"""Our own phone sounds (no brand tone): the low-battery chirp (two soft descending blips) and the charging chirp (one short
rising pair). Sine plus a little 2nd harmonic, raised-cosine envelopes, through a small-speaker band (700 Hz to 5 kHz)."""
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000
def blip(f0, f1, dur, amp=0.5):
    t = np.arange(int(dur * SR)) / SR; f = np.linspace(f0, f1, len(t)); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.18 * np.sin(2 * ph); e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return amp * x * e
def speaker(x):
    sos = signal.butter(2, [700, 5000], "band", fs=SR, output="sos"); y = signal.sosfilt(sos, np.pad(x, (0, SR // 20)))
    return np.tanh(2.0 * y) / 2.0
gap = lambda s: np.zeros(int(s * SR))
low = np.concatenate([blip(1250, 1230, 0.07), gap(0.05), blip(940, 925, 0.09)])
chg = np.concatenate([blip(880, 890, 0.05), gap(0.03), blip(1175, 1190, 0.07)])
sf.write("fx3-lowbatt-chirp.wav", speaker(low), SR, subtype="PCM_24"); sf.write("fx3-charging-chirp.wav", speaker(chg), SR, subtype="PCM_24")
print("ok")
