"""Note onsets in a music file with the strongest pitch after each (spectral flux): python notes.py file start dur"""
import sys, subprocess, numpy as np
SR = 22050
p, a, d = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
n, h = 2048, 256
w = np.hanning(n); F = np.array([np.abs(np.fft.rfft(x[i:i + n] * w)) for i in range(0, len(x) - n, h)])
fq = np.fft.rfftfreq(n, 1 / SR)
L = np.log1p(F * 100); flux = np.maximum(0, np.diff(L, axis=0)).sum(1)
flux = np.r_[0, flux]; th = np.convolve(flux, np.ones(40) / 40, "same") * 1.5 + 2
names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
on, last = [], -1
for i in range(1, len(flux) - 1):
    if flux[i] > th[i] and flux[i] >= flux[i - 1] and flux[i] >= flux[i + 1] and i - last > 8:
        on.append(i); last = i
lv = 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
for i in on:
    sp = F[i + 2:i + 10].mean(0); sel = (fq > 100) & (fq < 2500)
    k = np.argmax(sp * sel); f = fq[k]; m = int(round(12 * np.log2(f / 261.63))) + 60
    e = 20 * np.log10(np.sqrt(np.mean(x[i * h:i * h + 4000] ** 2)) + 1e-9)
    print(f"{a + i * h / SR:7.2f}  {names[m % 12]}{m // 12 - 1:<2} {f:6.0f} Hz  flux {flux[i]:5.0f}  lvl {e:5.1f}")
print("overall", round(lv, 1))
