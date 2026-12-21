"""Measure s6-r3-subah.wav against s6-r1.wav and write cues-s6-r3-subah.json. bash run.sh check_s6_r3_subah.py [folder]"""
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
O = sys.argv[1] if len(sys.argv) > 1 else "."; SR = 48000; B, C = 9.2, 14.4; R = lambda p: sf.read(p, always_2d=True)[0]; d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); w = lambda a, b: slice(round((B + a) * SR), round((B + b) * SR))
i1, i2 = (sf.read(p, dtype="int32")[0] for p in ("s6-r1.wav", f"{O}/s6-r3-subah.wav")); k = np.flatnonzero((i1 != i2).any(1)); print("length", len(i2) / SR, "same shape", i1.shape == i2.shape, "| changed samples only from %.4f to %.4f s; outside S6-2: %d" % (k[0] / SR, k[-1] / SR, ((k < round(B * SR)) | (k >= round(C * SR))).sum()))
big = np.flatnonzero((abs(i1.astype(float) - i2) > 2 ** 31 * 1e-4).any(1)); print("differences over -80 dB: S6-2 %.2f to %.2f" % (big[0] / SR - B, big[-1] / SR - B))
a, b = R("s6-r1.wav"), R(f"{O}/s6-r3-subah.wav"); S = f"{O}/stems-r3-subah/"; line, turn, air = (R(S + n + ".wav") for n in ("line-subah-night", "fx-turns-over", "fx-his-breath")); old = R("stems-r1/line-sogaya.wav"); o_air = R("stems-r1/fx-his-breath.wav"); bed = R("stems-r1/room.wav") + R("stems-r1/music.wav")
def spans(x, rel, gap=4):
    m = x.mean(1); e = np.array([d(m[i:i + 240]) for i in range(0, len(m) - 240, 240)]); on = np.flatnonzero(e > e.max() - rel); g = np.split(on, np.flatnonzero(np.diff(on) > gap) + 1); return [(round(q[0] / 200, 2), round((q[-1] + 1) / 200, 2)) for q in g if len(q) > 3]
print("subah", spans(line, 28, 8), "| new minus old word: %.1f dB under it" % (d(line[w(4.07, 4.54)]) - d((line - old)[w(4.07, 4.54)])), "| turn", spans(turn, 26, 16))
bp = butter(4, [300, 3800], "band", fs=SR, output="sos"); ph = lambda x: sosfiltfilt(bp, x.mean(1))
e = np.array([d(air.mean(1)[w(t, t + .04)]) for t in np.arange(.9, 4.1, .08)]); print("breath 80 ms steps from 0.90:", " ".join("%.0f" % v for v in e))
bs = spans(air, 12, 4); print("breaths", bs)
for n, q, t in (("old", o_air, [(.85, 1.35), (1.4, 1.9)]), ("new", air, [(1.05, 1.55), (3.05, 3.55)])): print(n, [("full %.0f over %.0f" % (d(q[w(*x)]), d(bed[w(*x)])), "phone %.0f over %.0f" % (d(ph(q)[w(*x)]), d(ph(bed)[w(*x)]))) for x in t])
print("whole mix, 0.2 s, S6-2 1.8 to 4.2 (no hole):", " ".join("%.0f" % d(b[w(t, t + .2)]) for t in np.arange(1.8, 4.2, .2)), "| bed alone:", " ".join("%.0f" % d(bed[w(t, t + .2)]) for t in np.arange(1.8, 4.2, .2)))
hp = butter(4, 6000, "high", fs=SR, output="sos"); c = lambda x: abs(sosfiltfilt(hp, x.mean(1))); ca, cb = c(a), c(b); q = [(t, 20 * np.log10(cb[w(t, t + .05)].max() / np.median(cb[w(0, 5.2)]))) for t in np.arange(0, 5.2, .05)]; print("sharpest moments above 6 kHz (click hunt):", [(round(t, 2), round(v)) for t, v in sorted(q, key=lambda x: -x[1])[:6]], "| at the two seams, step new/old", [("%.6f/%.6f" % (abs(b[i] - b[i - 1]).max(), abs(a[i] - a[i - 1]).max())) for i in (round(B * SR), round(C * SR))])
J = f"{O}/cues-s6-r3-subah.json"
if not os.path.exists(J):
    q = json.load(open("cues-s6.json")); q["_"] = q["_"].replace("s6-r1.wav", "s6-r3-subah.wav (= s6-r1.wav outside S6-2)"); W = {}
    for n, v in q["word_groups"].items():
        if n == "PAPA So gaya.": continue
        W[n] = v
    s0 = spans(line, 28, 8); W["PAPA Subah."] = [s0[0][0], s0[-1][1]]; q["word_groups"] = W
    pk = lambda x, u: round(u[0] + np.convolve(x[round(u[0] * SR):round(u[1] * SR)].mean(1) ** 2, np.ones(240) / 240, "same").argmax() / SR, 2).item()
    ev = lambda x, U: [{"start": u[0], "end": u[1], "loudest": pk(x, u)} for u in U]; t = spans(turn, 26, 16); q["sounds"]["turns-over"] = ev(turn, [(t[0][0], t[-1][1])]); q["sounds"]["his-breath"] = ev(air, bs); json.dump(q, open(J, "w"), indent=1, ensure_ascii=False)
