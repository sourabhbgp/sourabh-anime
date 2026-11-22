"""Hook audio gates: loudness, true peak, clicks, edges, dropouts (outside the designed muffle), digital silence,
mono fold-down, phone-band voice margin over everything else, and an AAC round trip. Run after mix_h.py."""
import json, re, subprocess, numpy as np
SR = 48000
T = json.load(open("timing.json"))
def load(p, ch=2, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", p] + (["-af", af] if af else []) + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32)
    return x.reshape(-1, ch) if ch > 1 else x
def lufs(p, af=""):
    e = subprocess.run(["ffmpeg", "-i", p, "-af", (af + "," if af else "") + "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = e[e.rfind("Summary"):]
    I = float(re.search(r"I:\s+(-?[\d.]+)", s)[1]); tp = float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])
    M = max(float(v) for v in re.findall(r"S:\s*(-?[\d.]+)", e) if float(v) > -120)
    return I, tp, M
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)

I, tp, smax = lufs("H-mix.wav")
print(f"H-mix.wav  integrated {I:.1f} LUFS  true peak {tp:.1f} dBTP  max short-term {smax:.1f} LUFS")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "H-mix.wav", "-c:a", "aac", "-b:a", "192k", "/tmp/_h_aac.m4a"])
I2, tp2, _ = lufs("/tmp/_h_aac.m4a")
print(f"after AAC  integrated {I2:.1f} LUFS  true peak {tp2:.1f} dBTP")
Iv, _, _ = lufs("stems/voice.wav"); print(f"voice stem integrated {Iv:.1f} LUFS")

mix = load("H-mix.wav"); m = mix.mean(1)
d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
clk = np.flatnonzero(d2 > 40 * loc)
print("clicks:", len(clk), np.unique(np.round(clk / SR, 2))[:10])
print("edge rms dB  start %.1f  end %.1f" % (rms(m[:480]), rms(m[-480:])))
f = 480; e = 20 * np.log10(np.sqrt(np.mean(m[: len(m) // f * f].reshape(-1, f) ** 2, 1)) + 1e-12)
mu = T["beats"]["cut_h04_muffle"]
drop = [i * f / SR for i in range(5, len(e) - 5) if e[i] < e[i - 5] - 18 and e[i] < e[i + 5] - 18 and not (mu - 0.1 < i * f / SR < mu + 0.1)]
# a dip that is already in the voice take (a stop between words) is the performance, not a dropout
vv = load("stems/voice.wav", 1); ve = 20 * np.log10(np.sqrt(np.mean(vv[: len(vv) // f * f].reshape(-1, f) ** 2, 1)) + 1e-12)
inv = [t for t in drop if ve[int(t * SR / f)] < max(ve[int(t * SR / f) - 5], ve[int(t * SR / f) + 5]) - 18]
print("dropouts:", len(drop), [round(x, 2) for x in drop[:10]], "| of these inside the voice take itself:", len(inv))
print("digital silence frames (< -90 dB):", int(np.sum(e < -90)))
for a, b in [(0, 3.0), (3.0, 4.28), (4.28, T["total"])]:
    s = mix[int(a * SR):int(b * SR)]; st = 10 * np.log10(np.mean(s ** 2)); mo = 10 * np.log10(np.mean(s.mean(1) ** 2))
    print(f"mono {a:4}-{b:4}s  stereo {st:6.1f}  mono {mo:6.1f}  loss {st - mo:4.1f} dB")
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2"
v = load("stems/voice.wav", 1, PH)
rest = sum(load(f"stems/{n}.wav", 1, PH) for n in ("beds", "fx", "subjective"))
for w in T["lines"][0]["words"]:
    a, b = int(w["s"] * SR), int(w["e"] * SR)
    print(f'phone {w["w"]:16} voice over everything else {rms(v[a:b]) - rms(rest[a:b]):5.1f} dB')
# level of each layer against speech, full band
vs = load("stems/voice.wav", 1); L0 = T["lines"][0]
sp = rms(vs[int(L0["start"] * SR):int(L0["end"] * SR)])
beds = load("stems/beds.wav", 1); fx = load("stems/fx.wav", 1); sj = load("stems/subjective.wav", 1)
print(f"speech rms {sp:.1f} dBFS; beds (0-4.28 s) {rms(beds[:int(4.28 * SR)]) - sp:.1f} dB under")
for k in ["bell1", "step1", "slip", "glasses_hit", "impact_thud", "bell2"]:
    t = T["beats"][k]; src = sj if k == "bell2" else fx
    seg = src[int(t * SR):int((t + 0.1) * SR)]
    print(f"  {k:12} peak {20 * np.log10(np.abs(seg).max() + 1e-9) - 20 * np.log10(np.abs(vs).max()):5.1f} dB vs voice peak")
