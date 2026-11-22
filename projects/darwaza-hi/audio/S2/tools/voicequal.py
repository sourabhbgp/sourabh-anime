"""Per line: spectral centroid of voiced frames (brightness), harmonicity (autocorr peak, lower = breathier),
pitch of first vs last third, internal pauses over 0.25 s, peak level. Usage: python voicequal.py a b c"""
import sys, json, subprocess, numpy as np
SR = 16000
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
def frames(x, fr=640, hop=320): return [x[i:i + fr] for i in range(0, len(x) - fr, hop)]
for t in sys.argv[1:]:
    x = load(f"takes/take-{t}.mp3"); C = json.load(open(f"takes/cuts-{t}.json"))
    print("take", t)
    for k in range(6):
        a, b = C["first_word"][k], C["last_word"][k]
        seg = x[int(a * SR):int(b * SR)]
        cen, har, f0s = [], [], []
        for f in frames(seg):
            r = np.sqrt(np.mean(f ** 2))
            if r < 0.02: continue
            sp = np.abs(np.fft.rfft(f * np.hanning(len(f)))); fq = np.fft.rfftfreq(len(f), 1 / SR)
            cen.append(np.sum(sp * fq) / np.sum(sp))
            ac = np.correlate(f, f, "full")[len(f) - 1:]; ac /= ac[0]
            lag = np.argmax(ac[SR // 500:SR // 70]) + SR // 500
            har.append(ac[lag]); f0s.append(SR / lag)
        e = 20 * np.log10(np.array([np.sqrt(np.mean(f ** 2)) for f in frames(seg, 800, 800)]) + 1e-9)
        pauses = np.sum(np.diff(np.r_[0, (e < e.max() - 35).astype(int), 0]) == 1)
        n3 = max(1, len(f0s) // 3)
        print(f"  l{k + 1} centroid {np.median(cen):5.0f} Hz  harmonic {np.median(har):4.2f}  f0 first {np.median(f0s[:n3]):4.0f} last {np.median(f0s[-n3:]):4.0f}  dips {pauses}  peak {20 * np.log10(np.abs(seg).max()):5.1f}")
