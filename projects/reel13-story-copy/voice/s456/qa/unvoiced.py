"""Every unvoiced active stretch >= 0.12 s: start, length, its level vs the take's speech peak (dB) and its spectral
centroid. A whispered vowel is long (>= 0.15 s), fairly loud (within ~15 dB of the peak) and voice-free; a consonant is
short; a breath tail is quiet. Usage: unvoiced.py files..."""
import sys, numpy as np, librosa
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, vp = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9)
    pk = np.percentile(db[vf], 95) if vf.any() else db.max(); act = db > db.max() - 35
    cen = librosa.feature.spectral_centroid(y=y, sr=sr, n_fft=1024, hop_length=hop)[0]
    u = act & ~vf; out = []; i = 0
    while i < len(u):
        if u[i]:
            j = i
            while j < len(u) and u[j]: j += 1
            if (j - i) * .01 >= .12:
                out.append(f"{i*.01:.2f}s {(j-i)*.01:.2f}s {np.max(db[i:j])-pk:+.0f}dB c{np.median(cen[i:j]):.0f}")
            i = j
        else: i += 1
    print(p.split("/")[-1][:-4].ljust(18), " | ".join(out) or "none")
