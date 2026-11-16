"""Is his held-in cry heard on a phone? Voice-band level of the cry vs the rain and the music, per cry piece.
Run from audio/S1:  python cry_check.py STEMDIR [catch2_time]"""
import subprocess, sys, numpy as np
SR = 48000
def band(p, lo, hi):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af",
        f"pan=mono|c0=0.5*c0+0.5*c1,highpass=f={lo}:p=2,lowpass=f={hi}:p=2", "-ar", str(SR), "-f", "f32le", "-"],
        capture_output=True).stdout, np.float32)
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
D = sys.argv[1]
wins = [("catch 1", 30.52, 30.95), ("exhale", 31.40, 32.10)]
if len(sys.argv) > 2:
    c = float(sys.argv[2]); wins.append(("catch 2", c, c + 0.45))
for lo, hi in [(500, 8000), (300, 3400), (300, 2200)]:
    v, r, m = (band(f"{D}/{k}.wav", lo, hi) for k in ["voice", "rain", "music"])
    for name, a, b in wins:
        i, j = int(a * SR), int(b * SR)
        # loudest 100 ms of the piece (what the ear catches) and its mean
        f = v[i:j][: (j - i) // 4800 * 4800].reshape(-1, 4800)
        pk = max(rms(x) for x in f)
        print(f"{lo}-{hi} Hz {name:8} cry mean {rms(v[i:j]):6.1f} peak100ms {pk:6.1f} | rain {rms(r[i:j]):6.1f} "
              f"music {rms(m[i:j]):6.1f} | cry-rain {rms(v[i:j]) - rms(r[i:j]):5.1f}  cry-music {rms(v[i:j]) - rms(m[i:j]):5.1f}"
              f"  peak-(rain+music) {pk - 10*np.log10(10**(rms(r[i:j])/10)+10**(rms(m[i:j])/10)):5.1f}")
