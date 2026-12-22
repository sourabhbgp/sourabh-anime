"""Measures s5-r4 from its stems -> cues-s5-r4.json. bash ../s6/run.sh check_s5_r4.py"""
import json, glob, os, numpy as np, soundfile as sf, pyloudnorm as pl, subprocess, re
from scipy.signal import butter, sosfiltfilt
SR = 48000; rd = lambda f: sf.read(f, always_2d=True)[0]; d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); mt = pl.Meter(SR, block_size=.2); ph = butter(4, [350, 6000], "band", fs=SR, output="sos")
C = {"_": "Scene 5 with the push, MEASURED from stems/. SCENE seconds, 0.00 = the cut in, frame = round(s * 30): [start, end, loudest], start and end 28 dB under its loudest.", "length_s": 20.4, "frames": 612, "pictures": [0, 2.30, 3.40, 4.50, 7.70, 10.20, 13.10], "words": {}, "sounds": {}}
S = {os.path.basename(f)[:-4]: rd(f) for f in glob.glob("stems/*.wav")}; tot = S["voice"] + S["effects"] + S["room"] + S["music"]
def spans(x, gap):
    e = np.array([d(x[i:i + 480]) for i in range(0, len(x) - 480, 240)]); on = np.flatnonzero(e > e.max() - 28); o = []
    for q in np.split(on, np.flatnonzero(np.diff(on) > gap) + 1):
        if len(q) > 1: o.append([round(float(v), 2) for v in (q[0] / 200, q[-1] / 200 + .01, (q[0] + e[q[0]:q[-1] + 1].argmax()) / 200)])
    return o
for k in sorted(S):
    if k[:5] not in ("line-",) and k[:3] != "fx-": continue
    sp = spans(S[k], 40 if k.startswith("fx") else 30); a, b = sp[0][0], sp[-1][1]; i, j = round(a * SR), round(b * SR); rest = tot - S[k]; m = max(range(0, len(tot) - 1440, 240), key=lambda q: d(S[k][q:q + 1440])); f = lambda x: d(sosfiltfilt(ph, x.mean(1))[m:m + 1440])
    print(f"{k:18} LUFS {mt.integrated_loudness(S[k]):6.1f}  30 ms max {d(S[k][m:m+1440]):6.1f}  over the rest there: full {d(S[k][m:m+1440]) - d(rest[m:m+1440]):5.1f}, phone {f(S[k]) - f(rest):5.1f}", sp); C["words" if k[:5] == "line-" else "sounds"][k.split("-", 1)[1]] = sp
C["music"] = {"file": "../s4-r8/stems/music-for-s5.wav, 0.00 to 20.40, untouched", "lowest": "1.30 to 3.30", "full low level from": 6.10}
json.dump(C, open("cues-s5-r4.json", "w"), indent=1); y = rd("s5-r4.wav")
print("0.1 s levels:", " ".join("%.1f:%.0f" % (t, d(y[int(t * SR):int((t + .1) * SR)])) for t in np.arange(0, 20.35, .1)))
r = rd("../s5/s5-r3.wav"); n = lambda f: rd("../s5/stems-r3/" + f + ".wav"); a, b, m = round(9.6 * SR), round(16.88 * SR), 168000
print("from 13.10 against r3, 3.50 s later: voice and effects differ %.0f dB" % d((S["voice"] + S["effects"])[a + m:b + m] - (n("voice") + n("effects"))[a:b]))
print("piano and room, 0.5 s:", " ".join("%.1f:%.0f/%.0f" % (t, d(S["music"][int(t * SR):int((t + .5) * SR)]), d(S["room"][int(t * SR):int((t + .5) * SR)])) for t in np.arange(0, 20.3, .5)))
print("cuts, 0.5 s before and after:", [(c, round(d(y[int((c - .5) * SR):int(c * SR)])), round(d(y[int(c * SR):int((c + .5) * SR)])), "step %.4f" % abs(np.diff(y[int(c * SR) - 48:int(c * SR) + 48], axis=0)).max()) for c in C["pictures"][1:]])
for f in ("s5-r4.wav", "s4end-s5-s6.wav", "../s4-r8/s4-r8.wav", "../s6-r7/s6-r7.wav"):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; print(f, "I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1], "%.3f s" % (len(rd(f)) / SR))
