# Per-phrase leveller for a voice take (2026-10-07, full review v3 #9): splits the take at pauses (>= GAP s under -45 dBFS
# RMS, 10 ms frames), measures each phrase's loudness (ebur128 integrated on the phrase), and applies ONE static gain per
# phrase so every phrase lands within TOL LU of the line's median (only the part beyond TOL is corrected; cuts up to MAXG,
# lifts up to MAXUP dB; phrases shorter than MINLEN, breaths and fragments, are left alone), with 40 ms gain ramps placed in the pauses. Inside a phrase nothing changes: the emotion and the dynamics of each
# word stay. Prints before / after per phrase.
#   .venv-voice/bin/python video-p2/phrase_level.py in.wav out.wav [--tol 1.5] [--gap 0.15] [--max 8]
import sys, subprocess, numpy as np, wave
args = sys.argv[1:]; src, dst = args[0], args[1]
opt = lambda k, d: float(args[args.index(k) + 1]) if k in args else d
TOL, GAP, MAXG, MAXUP, MINLEN = opt("--tol", 0.75), opt("--gap", 0.15), opt("--max", 8.0), opt("--maxup", 3.0), opt("--minlen", 0.30)
SR = 48000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float64)
h = SR // 100; k = len(x) // h
db = 20 * np.log10(np.sqrt((x[:k * h].reshape(k, h) ** 2).mean(1)) + 1e-9)
on = db > -45
segs, i = [], 0
while i < k:
    if on[i]:
        j = i
        while j < k and (on[j] or (j + int(GAP * 100) < k and on[j:j + int(GAP * 100)].any())): j += 1
        segs.append((i, j)); i = j
    else: i += 1
segs = [(a, b) for a, b in segs if b - a >= 8]          # phrases of at least 80 ms
def lufs(y):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=y.astype("<f4").tobytes(), capture_output=True)
    v = [l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1]
    return float(v)
pad = lambda y: np.concatenate([y, np.zeros(int(0.4 * SR))])   # ebur128 needs 400 ms blocks
L = [lufs(pad(x[a * h:b * h])) for a, b in segs]
long_ = [(b - a) / 100 >= MINLEN for a, b in segs]          # breaths and tiny fragments (< MINLEN s) are left alone
med = float(np.median([l for l, ok in zip(L, long_) if ok]))
gains = []
for l, ok in zip(L, long_):
    d = med - l; g = np.sign(d) * max(0.0, abs(d) - TOL) if ok else 0.0; gains.append(float(np.clip(g, -MAXG, MAXUP)))
env = np.zeros(len(x)); r = int(0.04 * SR)
# gain curve: each phrase's gain from its start to the next phrase's start, ramped over 40 ms inside the pause before it
pts = []
for (a, b), g in zip(segs, gains): pts.append((a * h, g))
gcurve = np.zeros(len(x)); cur = pts[0][1]; gcurve[:] = pts[0][1]
for n, (s0, g) in enumerate(pts):
    s1 = pts[n + 1][0] if n + 1 < len(pts) else len(x)
    gcurve[s0:s1] = g
    if n > 0:
        a0 = max(0, s0 - r); prev = pts[n - 1][1]; gcurve[a0:s0] = np.linspace(prev, g, s0 - a0)
y = x * 10 ** (gcurve / 20)
with wave.open(dst, "wb") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
L2 = [lufs(pad(y[a * h:b * h])) for a, b in segs]
LL = [l for l, ok in zip(L, long_) if ok]; LL2 = [l for l, ok in zip(L2, long_) if ok]
print(f"{src}: {len(segs)} phrases, median (phrases >= {MINLEN} s) {med:.1f} LUFS; spread before {max(LL) - min(LL):.1f} LU, after {max(LL2) - min(LL2):.1f} LU")
for (a, b), l, g, l2 in zip(segs, L, gains, L2): print(f"  {a / 100:6.2f}-{b / 100:6.2f}  {l:6.1f} -> {l2:6.1f}  ({g:+.1f} dB)")
