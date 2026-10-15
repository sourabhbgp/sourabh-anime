# Clang shape check (draft8; per channel): 50 ms RMS envelope of the clang in foley.wav (scaled by the mix gain G) vs the final mix.wav,
# 5.20 to 7.00. Prints both envelopes and the difference (= gain reduction by the limiter + what the other stems add).
#   .venv-voice/bin/python env_check.py foley.wav mix.wav G_dB
import sys, subprocess, numpy as np
f, m, G = sys.argv[1], sys.argv[2], float(sys.argv[3]); SR = 48000
def dec(p):   # LEFT channel only (a -ac 1 downmix adds +3 dB to the identical stereo channels)
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float64)
# mix.sh upmixes the mono foley to stereo with aformat, which applies -3.01 dB per channel: foley * G * 0.707 = what reaches each channel
a, b = dec(f) * 10 ** ((G - 3.01) / 20), dec(m)
def env(x): s = x[int(5.2 * SR):int(7.0 * SR)]; h = int(0.05 * SR); k = len(s) // h; return 20 * np.log10(np.sqrt((s[:k * h].reshape(k, h) ** 2).mean(1)) + 1e-9)
ea, eb = env(a), env(b)
print("t     foley*G   mix    diff")
for i, (x, y) in enumerate(zip(ea, eb)): print(f"{5.2 + i * 0.05:.2f} {x:7.1f} {y:7.1f} {y - x:+5.1f}")
pk = lambda x: 20 * np.log10(np.abs(x[int(5.2 * SR):int(5.6 * SR)]).max())
print(f"peak 5.20-5.60: foley*G {pk(a):.1f} dBFS, mix {pk(b):.1f} dBFS; strike window (5.20-5.45) max diff {min(eb[:5] - ea[:5]):+.1f} dB")
