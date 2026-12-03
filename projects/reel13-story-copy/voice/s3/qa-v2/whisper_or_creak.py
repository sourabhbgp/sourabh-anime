"""Is an unvoiced vowel stretch whisper or creak? Whisper has almost no energy under 400 Hz (no glottal pulses) and a
flat spectrum; creaky voice keeps low-frequency pulse energy. Prints, per region, the share of energy under 400 Hz
and spectral flatness (0-4 kHz). Usage: whisper_or_creak.py file start end [start end ...] (label regions in order)."""
import sys, numpy as np, librosa
p = sys.argv[1]; y, sr = librosa.load(p, sr=16000)
S = np.abs(librosa.stft(y, n_fft=1024, hop_length=160)) ** 2; fr = librosa.fft_frequencies(sr=sr, n_fft=1024)
lo, band = fr < 400, fr < 4000
r = sys.argv[2:]
for a, b in zip(r[0::2], r[1::2]):
    i, j = int(float(a) * 100), int(float(b) * 100); X = S[:, i:j]
    low = X[lo].sum() / X[band].sum()
    flat = np.exp(np.mean(np.log(X[band] + 1e-12), axis=0)) / (np.mean(X[band], axis=0) + 1e-12)
    print(f"{p.split('/')[-1][:-4]} {a}-{b}s low<400Hz {low*100:4.1f}%  flatness {np.median(flat):.3f}")
