"""Checks on s1-r2.wav / hook-plus-s1-r2.wav: line times, levels, gaps, seam, clicks, piano. Run from sound/s1. All times FILM time."""
import subprocess, re, glob, numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfilt
T0 = 4.0; x, sr = sf.read("hook-plus-s1-r2.wav"); S = {p.split("/")[-1][:-4]: sf.read(p)[0] for p in sorted(glob.glob("stems-r2/*.wav"))}
d = lambda y: round(20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9), 1); L = lambda y: round(pl.Meter(sr, block_size=.2).integrated_loudness(y), 1)
c = lambda a, b: slice(int((a - T0) * sr), int((b - T0) * sr)); w = lambda a, b: slice(int(a * sr), int(b * sr))
for f in ("s1-r2.wav", "hook-plus-s1-r2.wav"):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    y = sf.read(f)[0]; print(f, "len", len(y) / sr, "I", re.search(r"I:\s+(\S+)", t)[1], "LRA", re.search(r"LRA:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1], "clipped", int((np.abs(y) > .999).sum()), "mono loss", round(L(y) - L(y.mean(1)), 1))
def ev(n, th, gap=14):
    v = S[n].mean(1); h = 480; e = np.array([d(v[i:i + h]) for i in range(0, len(v) - h, h)]); on = e > th; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + gap].any(): j += 1
            if j - i > 3: a, b = T0 + i / 100, T0 + j / 100; print(f"  {n:9s} {a:.2f} to {b:.2f}  {L(S[n][c(a, max(b, a + .25))])} LUFS")
            i = j
        i += 1
ev("voice", -40)
for n, th in (("breath", -50), ("laugh", -46), ("spoon", -52), ("paper", -40), ("ball", -50), ("batoff", -56), ("slide", -50), ("pat", -50), ("buzz-tail", -60)): ev(n, th)
hook = sf.read("../hook/hook-C.wav")[0][:4 * sr]; print("hook bit-identical:", np.array_equal(hook, x[:4 * sr]), "| hook speech in mix", L(hook[w(.2, 2.8)]), "| hook voice stem", L(sf.read("../hook/stems/C-voice.wav")[0]), "| S1 voice stem", L(S["voice"]))
print("seam, 10 ms steps 3.90 to 4.30:", [d(x[w(t, t + .01)]) for t in np.arange(3.9, 4.3, .02)])
dx = np.abs(np.diff(x.mean(1))); print("largest sample step 3.95-4.05", dx[w(3.95, 4.05)].max().round(4), "in the buzz before", dx[w(3.55, 3.9)].max().round(4))
print("holds:", {k: d(x[w(a, b)]) for k, a, b in (("4.2-4.5", 4.2, 4.5), ("5.35-5.55", 5.35, 5.55), ("13.3-14.2", 13.3, 14.2), ("17.2-17.85", 17.2, 17.85), ("21.0-21.65", 21.0, 21.65), ("24.4-24.95", 24.4, 24.95), ("29.0-29.6", 29.0, 29.6))})
m = x.mean(1); q = np.array([d(m[i:i + 960]) for i in range(0, len(m) - 960, 960)]); print("quietest 20 ms", q[200:].min(), "at", round(4 + q[200:].argmin() * .02, 2), "| exact-zero samples after 4.0:", int((np.abs(x[4 * sr:]).max(1) == 0).sum()))
pv = S["piano"]; M = [L(pv[c(t, t + .4)]) for t in (21.7, 23.35, 25.0, 26.5, 28.7)]; print("piano loudness per note", M, "under voice by", [round(L(S["voice"]) - a, 1) for a in M], "ring at 29.6:", d(pv[c(29.4, 29.6)]), "room there", d((S["hall"] + S["street"])[c(29.4, 29.6)]))
