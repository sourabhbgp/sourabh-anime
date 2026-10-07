# Clang hit check (draft9): 10 ms RMS around the three drawn hits of clang-through-door.wav (make_clang.py: strike 0.000,
# second hit 0.115, bounce 0.205), for the source file and for the final mix (left channel) with the clang at CRASH.
# rise = peak in [hit, hit + 30 ms] minus the dip in [hit - 30 ms, hit]: each hit must rise >= 2 dB to stay distinct.
#   .venv-voice/bin/python hits_check.py mix.wav G_dB
import sys, json, subprocess, numpy as np
SR = 48000; T = json.load(open("times.json")); C = T["CRASH"]
mixf, G = sys.argv[1], float(sys.argv[2])
def dec(p, mono_left=True):
    af = ["-af", "pan=mono|c0=c0"] if mono_left else []
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p] + af + ["-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float64)
src = dec("../../media/sfx/clang/clang-through-door.wav"); mix = dec(mixf)[int(C * SR):int(C * SR) + len(src)]
fol = dec("foley.wav")[int(C * SR):int(C * SR) + len(src)] * 10 ** ((G - 3.01) / 20)
def env(x): h = 480; k = len(x) // h; return 20 * np.log10(np.sqrt((x[:k * h].reshape(k, h) ** 2).mean(1)) + 1e-9)
HITS = [("strike", 0.000), ("second hit", 0.115), ("bounce", 0.205)]
for name, x in (("source", src), ("foley x G (no limiter)", fol), ("final mix", mix)):
    e = env(x); out = []
    for hn, t in HITS:
        i = int(round(t * 100)); pk = e[i:i + 3].max(); dip = e[max(0, i - 3):i].min() if i else -120
        out.append(f"{hn} {pk:.1f} (rise {pk - dip:+.1f})")
    print(f"{name:24s} " + " | ".join(out) + f" | peak 0-0.35 s {20 * np.log10(np.abs(x[:int(0.35 * SR)]).max()):.1f} dBFS")
print("gain reduction at the strike peak: %.1f dB" % (20 * np.log10(np.abs(fol[:int(0.35 * SR)]).max()) - 20 * np.log10(np.abs(mix[:int(0.35 * SR)]).max())))
