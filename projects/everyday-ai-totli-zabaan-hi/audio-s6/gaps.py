"""Silent gaps (< -60 dB, 20 ms RMS, >= 0.08 s) in a take. Usage: gaps.py file ..."""
import sys, io, subprocess, numpy as np, soundfile as sf
for p in sys.argv[1:]:
    x, sr = sf.read(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout))
    h = 160; e = np.array([20 * np.log10(np.sqrt((x[i:i + 320] ** 2).mean()) + 1e-9) for i in range(0, len(x) - 320, h)])
    q = e < -60; out = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * 0.01 >= 0.08: out.append(f"{i*0.01:.2f}-{j*0.01:.2f}")
            i = j
        else: i += 1
    print(p, len(x) / sr, " ".join(out))
