"""Measure s6-r5 and write cues-s6-r5.json (whole or not at all). bash run.sh check_s6_r5.py [write]"""
import json, glob, os, sys, numpy as np, soundfile as sf, pyloudnorm as pl
SR = 48000; S = {p.split("/")[-1][:-4]: sf.read(p, always_2d=True)[0] for p in glob.glob("stems-r5/*.wav")}; Y = sf.read("s6-r5.wav")[0]; W = json.load(open("stems-r5/words.json")); H = json.load(open("stems-r5/theme.json")); O = json.load(open("cues-s6-r4.json"))
d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); w = lambda a, b: slice(round(a * SR), round(b * SR)); I = lambda x: pl.Meter(SR, block_size=.2).integrated_loudness(x)
def spans(x, rel, gap):
    m = x.mean(1); e = np.array([d(m[i:i + 240]) for i in range(0, len(m) - 240, 240)]); on = np.flatnonzero(e > e.max() - rel); g = np.split(on, np.flatnonzero(np.diff(on) > gap) + 1); return [(q[0] / 200, (q[-1] + 1) / 200) for q in g if len(q) > 3]
def loudest(k, a, b): return round(a + np.convolve(S[k][w(a, b)].mean(1) ** 2, np.ones(240) / 240, "same").argmax() / SR, 3)
P = {"S6-1 bed": 0.0, "S6-3 door morning": 10.0, "S6-4a his face": 15.8, "S6-5 floor": 19.8, "S6-4b his face": 22.4, "S6-6 the pull back": 25.0, "end": 34.0}
C = {"_": "The ending, round 5, MEASURED from the stems of s6-r5.wav. SCENE seconds, 0.00 = the cut out of scene 5; frame = round(s * 30). S6-3 is 5.80 s. S6-6 is 9.00 s, NOT 8: the theme's last note is struck 7.39 into it and needs 1.6 s to ring out.", "length_s": round(len(Y) / SR, 2), "pictures": P, "all_sound_stops": 16.75, "word_groups": {}, "words_of_the_new_line": {}, "sounds": {}}
for k in ("kisne", "khud-diya", "khud", "exam"):
    for q in W[k]: C["word_groups"][q] = O["word_groups"][q]
sp = spans(S["line-subah"], 27, 8); print("new line, pieces:", sp)
b, a = [x for x in sp if x[0] < 13.2], [x for x in sp if x[0] >= 13.2]; C["word_groups"][W["subah"][0]] = [round(b[0][0], 2), round(b[-1][1], 2)]; C["word_groups"][W["subah"][1]] = [round(a[0][0], 2), round(a[-1][1], 2)]
C["words_of_the_new_line"] = {n: [round(x[0], 2), round(x[1], 2)] for n, x in zip(("Beta...", "subah ho gayi.", "Ek over,", "mere saath?"), [x for x in sp if x[1] - x[0] > .2])}
C["he_waits"] = [C["word_groups"][W["subah"][1]][1], 15.6]; C["palm_lands"] = 15.6
for k, mv in (("vessel", -2.88), ("tick", 2.3), ("ball", 2.3), ("roll", 2.3), ("her-breath", 0)): C["sounds"][k] = [{n: round(v + mv, 3) for n, v in x.items()} for x in O["sounds"][k]]
assert all(abs(loudest("fx-ball", x["start"] - .02, x["end"]) - x["loudest"]) < .012 for x in C["sounds"]["ball"])
kn = [x for x in spans(S["fx-knees"], 20, 30)]; C["sounds"]["knees"] = [{"start": round(kn[0][0], 2), "end": round(kn[-1][1], 2), "loudest": loudest("fx-knees", 28.0, 29.0), "note": "knees TOUCH the tile on the loudest; the cloth is heard just before"}]
C["S6-6 in its own seconds"] = {"length": 9.0, "knees touch": round(C["sounds"]["knees"][0]["loudest"] - 25, 2), "theme starts": round(H["first"] - 25, 2), "theme second note (G sharp)": round(H["first"] - 25 + 1.68, 2), "last note struck": round(H["last"] - 25, 2), "last note has rung out": 9.0}
C["music"] = {"piece": "Schubert, Andantino D959 (Pitman). Runs on from scene 5, file 93.34 at 0.00, stops dead at 16.75 (file 110.09, on the ringing C sharp chord, just before the home chord)", "theme": "back at 29.10: file 8.38 to 12.50, the notes that open scene 1; the last note rings out by itself to 34.00", "loudness of the theme": "-33 LUFS (under scenes 5 and 6 it runs at -36)"}
for k, t in {**C["word_groups"], **C["words_of_the_new_line"]}.items(): print("%-30s %5.2f %5.2f" % (k, *t))
for k, t in C["sounds"].items(): print("  ", k, [(x["start"], x["end"], x["loudest"]) for x in t])
print("sec    " + " ".join("%4d" % t for t in range(34)))
for k in ("voice", "effects", "room", "music"): print("%-7s" % k, " ".join("%4.0f" % d(S[k][w(t, t + 1)]) if d(S[k][w(t, t + 1)]) > -99 else "   ." for t in range(34)))
print("line LUFS", {k: round(I(S["line-" + k]), 1) for k in W}, "| Beta..gayi %.1f, ek over..saath %.1f" % (I(S["line-subah"][w(11, 13.2)]), I(S["line-subah"][w(13.3, 15.1)])))
o = sf.read("s6-r4.wav")[0]; print("against r4, 0 to 9.9: biggest difference %.6f" % abs(Y[w(0, 9.9)] - o[w(0, 9.9)]).max(), "| ball, r5 against r1 stem %.7f" % abs(S["fx-ball"][w(19.9, 22)] - sf.read("stems-r1/fx-ball.wav")[0][w(22.0, 24.1)]).max())
print("stop, 0.1 s of music 15.6 to 16.9:", " ".join("%.0f" % d(S["music"][w(t, t + .1)]) for t in np.arange(15.6, 16.9, .1)), "| mix 20 ms before %.0f, after %.0f" % (d(Y[w(16.728, 16.748)]), d(Y[w(16.752, 16.772)])))
print("silences: 16.8-19.9 %.1f, 22.3-27.7 %.1f, 28.9-29.08 %.1f, last 0.1 s %.1f, last sample %.6f" % (d(Y[w(16.8, 19.9)]), d(Y[w(22.3, 27.7)]), d(Y[w(28.9, 29.08)]), d(Y[w(33.9, 34)]), abs(Y[-1]).max()))
print("theme, 0.2 s:", " ".join("%.0f" % d(S["music-theme"][w(t, t + .2)]) for t in np.arange(29.0, 33.9, .2)), "| LUFS %.1f" % pl.Meter(SR).integrated_loudness(S["music-theme"][w(29.1, 33.2)]))
s1 = sf.read("../s1r7/stems/music-with-tail.wav")[0]; a, b = S["music-theme"][w(29.088, 33.088)].mean(1), s1[:4 * SR].mean(1)
g = lambda x: x / np.sqrt(np.convolve(x ** 2, np.ones(SR // 2) / (SR // 2), "same") + 1e-12); print("same playing as scene 1's opening: likeness %.3f" % np.corrcoef(g(a), g(b))[0, 1])
j = 29.1 + H["file_next"] - .02 - H["file_first"]; m = S["music-theme"].mean(1)
for t in (j - .55, j - .3, j + .02, j + .2, j + .4): F = np.abs(np.fft.rfft(m[w(t, t + .25)] * np.hanning(round(.25 * SR)), 1 << 18)); q = np.fft.rfftfreq(1 << 18, 1 / SR); pk = [i for i in range(400, 9000) if F[i] == F[i - 60:i + 61].max() and F[i] > .15 * F[400:9000].max()]; print("  ring at %.2f (join %.2f): %.0f dB, notes Hz" % (t, j, d(m[w(t, t + .25)])), " ".join("%.0f" % q[i] for i in pk))
q = abs(np.diff(S["music-theme"][w(j - .5, j + .5)].mean(1))); print("largest step at the ring's join %.6f, elsewhere %.6f" % (q[round(.44 * SR):round(.52 * SR)].max(), q.max()))
from scipy.signal import butter, sosfiltfilt
ph = butter(4, [350, 6000], "band", fs=SR, output="sos"); kb = sosfiltfilt(ph, Y[w(27.5, 29.05)].mean(1)); print("on a phone (350 Hz up): knees loudest 50 ms %.0f, air %.0f, ball %.0f, theme %.0f" % (max(d(kb[i:i + 2400]) for i in range(30000, 70000, 480)), d(kb[:12000]), max(d(sosfiltfilt(ph, Y[w(19.9, 20.3)].mean(1))[i:i + 2400]) for i in range(0, 16000, 480)), d(sosfiltfilt(ph, Y[w(29.1, 32)].mean(1)))))
J = "cues-s6-r5.json"
if "write" in sys.argv: assert not os.path.exists(J), "cues exist, not written again"; json.dump(C, open(J + ".part", "w"), indent=1, ensure_ascii=False); os.rename(J + ".part", J); print("wrote", J)
