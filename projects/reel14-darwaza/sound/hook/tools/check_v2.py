"""Checks for hook v2: loudness, timing (ding on frame 0, stop dead, hard cut into silence), phone band, mono."""
import subprocess, json, re, numpy as np
SR = 48000
def load(p, af=None, ch=1):
    cmd = ["ffmpeg", "-v", "error", "-i", p] + (["-af", af] if af else []) + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(float)
    return x.reshape(-1, ch).T if ch > 1 else x
d = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
M = json.load(open("hook-v2.json")); T = M["sounds"]
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", "hook-v2.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
s = o[o.rfind("Summary"):]
print("LOUDNESS", " ".join(re.findall(r"(I:\s+[-\d.]+ LUFS|LRA:\s+[-\d.]+ LU|Peak:\s+[-\d.]+ dBFS)", s)))
st = [float(v) for v in re.findall(r"S:\s*([-\d.]+)", o)]
print("max short-term (3 s) LUFS: %.1f" % max(st))
x = load("hook-v2.wav"); L, R = load("hook-v2.wav", ch=2)
print("len %.3f s; mono fold-down vs stereo: %.2f dB; L/R corr %.2f" % (len(x) / SR, d((L + R) / 2) - d(np.concatenate([L, R])), np.corrcoef(L, R)[0, 1]))
bell = load("stems/v2/bell.wav")
w = int(0.005 * SR)
print("bell first 60 ms (5 ms RMS dB):", " ".join(f"{d(bell[i:i+w]):.0f}" for i in range(0, int(0.06 * SR), w)))
st_ = M["bell"]["stop"]
print("bell around the stop %.2f (10 ms):" % st_, " ".join(f"{t:.2f}:{d(bell[int(t*SR):int(t*SR)+480]):.0f}" for t in np.arange(st_ - 0.08, st_ + 0.12, 0.01)))
c = T["cut_in"]
for name in ("beds", "fx", "bell", "voice"):
    y = load(f"stems/v2/{name}.wav")
    print(f"{name:6s} 9.10-9.19 {d(y[int(9.10*SR):int(9.19*SR)]):6.1f}   9.22-9.60 {d(y[int(9.22*SR):int(9.60*SR)]):6.1f}   H9 9.3-11.2 {d(y[int(9.3*SR):int(11.2*SR)]):6.1f}")
print("mix 9.10-9.19 %.1f dB, 9.25-11.2 %.1f dB (H9 'silence')" % (d(x[int(9.10*SR):int(9.19*SR)]), d(x[int(9.25*SR):int(11.2*SR)])))
fxs = load("stems/v2/fx.wav"); i0 = int(3.98 * SR); seg = np.abs(fxs[i0:i0 + int(0.06 * SR)])
print("thud 50%% point at %.4f s" % (3.98 + np.argmax(seg > 0.5 * seg.max()) / SR))
# phone band: each event's loudest 10 ms vs the median of the 300 ms before
ph = load("hook-v2.wav", "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300:p=2,lowpass=f=3400:p=2")
ev = {k: T[k] for k in ("creak", "phone", "slap", "catch", "knee", "gasp", "thud", "breath", "giggle_muff", "snap", "stop", "run", "hand", "crow", "young_bell")}
ev.update({"ding0": 0.0})
for k, t in sorted(ev.items(), key=lambda a: a[1]):
    i = int(t * SR); w = int(0.01 * SR)
    e_ = [d(ph[j:j + w]) for j in range(i, i + int(0.25 * SR), w)]
    bf = [d(ph[j:j + w]) for j in range(max(0, i - int(0.35 * SR)), max(w, i - 2 * w), w)] or [-120]
    print(f"  {k:12s} {t:5.2f}  phone band: loudest 10 ms {max(e_):6.1f} dBFS, {max(e_) - np.median(bf):+5.1f} dB over the 300 ms before")
# voice vs bell on the phone band during words
vo = load("stems/v2/voice.wav", "highpass=f=300:p=2,lowpass=f=3400:p=2"); be = load("stems/v2/bell.wav", "highpass=f=300:p=2,lowpass=f=3400:p=2")
for a, b in ((1.14, 1.88), (2.84, 3.66), (5.27, 7.41)):
    sl = slice(int(a * SR), int(b * SR)); print(f"words {a}-{b}: voice {d(vo[sl]):.1f}, bell {d(be[sl]):.1f} (phone band) -> voice over bell {d(vo[sl]) - d(be[sl]):+.1f} dB")
# 0.5 s windows: bell vs everything else, phone band, H1 to H7
rest = ph - be
print("bell vs rest, phone band, 0.5 s windows:", " ".join(f"{t:.1f}:{d(be[int(t*SR):int((t+.5)*SR)]) - d(rest[int(t*SR):int((t+.5)*SR)]):+.0f}" for t in np.arange(0, 7.5, 0.5)))
