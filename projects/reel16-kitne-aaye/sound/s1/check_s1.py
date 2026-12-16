"""s1-r1.wav checks: real line times, per-line loudness, foley against speech (full and phone band), join after the hook. Run from sound/s1."""
import subprocess, re, numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfilt
x, sr = sf.read("s1-r1.wav"); S = {n: sf.read(f"stems/{n}.wav")[0] for n in "voice laugh laugh-boy behind room paper spoon ball cup batoff slide pats".split()}
ph = lambda y: sosfilt(butter(2, [500, 8000], "band", fs=sr, output="sos"), y, axis=0)
d = lambda y: round(20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9), 1); c = lambda a, b: slice(int(a * sr), int(b * sr)); L = lambda y: round(pl.Meter(sr, block_size=.2).integrated_loudness(y), 1)
t = subprocess.run(["ffmpeg", "-hide_banner", "-i", "s1-r1.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
print("len", len(x) / sr, "I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1], "clipped", int((np.abs(x) > .999).sum()), "mono loss", round(L(x) - L(x.mean(1)), 1))
v = S["voice"].mean(1); h = 480; e = np.array([d(v[i:i + h]) for i in range(0, len(v) - h, h)]); on = e > -42; i = 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j:j + 14].any(): j += 1
        if j - i > 8: print(f"  speech {i/100:.2f} to {j/100:.2f}  {L(S['voice'][c(i/100, max(j/100, i/100+.25))])} LUFS")
        i = j
    i += 1
for n, a, b in (("paper", 0, .1), ("spoon", 2.7, 2.82), ("laugh", 4.85, 5.1), ("laugh", 5.4, 6.3), ("laugh-boy", 6.0, 6.3), ("laugh", 6.45, 6.9), ("ball", 6.97, 7.07), ("cup", 7.98, 8.1), ("batoff", 8.5, 8.85), ("slide", 10.55, 10.95), ("behind", 13.0, 13.6), ("pats", 15.5, 15.6), ("pats", 15.75, 15.85), ("behind", 15.3, 15.95), ("room", 12.4, 12.9)):
    o = sum(S[m] for m in S if m != n); print(f"  {n:9s} {a:5.2f}-{b:5.2f} {d(S[n][c(a,b)])} dB, phone {d(ph(S[n])[c(a,b)])}; everything else there {d(o[c(a,b)])}, phone {d(ph(o)[c(a,b)])}")
k = sf.read("../hook/hook-C.wav")[0]; print("join: hook speech", L(k[c(.2, 2.8)]), "S1 first line", L(x[c(.05, 1.6)]), "S1 speech all", L(S["voice"][:16 * sr]), "| hook tail max", np.abs(k[c(4.01, 5)]).max(), "| S1 first 5 ms peak", round(float(np.abs(x[:240]).max()), 3), "first sample", np.abs(x[0]).max(), "| last 5 ms", d(x[-240:]))
