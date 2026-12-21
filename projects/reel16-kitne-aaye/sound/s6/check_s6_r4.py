"""Measure s6-r4 and write cues-s6-r4.json (whole or not at all). bash run.sh check_s6_r4.py"""
import json, glob, os, numpy as np, soundfile as sf, pyloudnorm as pl
SR = 48000; S = {p.split("/")[-1][:-4]: sf.read(p, always_2d=True)[0] for p in glob.glob("stems-r4/*.wav")}; Y = sf.read("s6-r4.wav")[0]; W = json.load(open("stems-r4/words.json")); O = json.load(open("cues-s6.json"))
d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); w = lambda a, b: slice(round(a * SR), round(b * SR))
def spans(x, rel, gap):
    m = x.mean(1); e = np.array([d(m[i:i + 240]) for i in range(0, len(m) - 240, 240)]); on = np.flatnonzero(e > e.max() - rel); g = np.split(on, np.flatnonzero(np.diff(on) > gap) + 1); return [(q[0] / 200, (q[-1] + 1) / 200) for q in g if len(q) > 3]
C = {"_": "The ending, round 4 (no night door), MEASURED from the stems of s6-r4.wav. SCENE seconds, 0.00 = the cut out of scene 5; frame = round(s * 30). S6-1 is 10.00 s, not 10.20: so the piano stops on a held note.", "length_s": round(len(Y) / SR, 2),
 "pictures": {"S6-1 bed": 0.0, "S6-3 door morning": 10.0, "S6-4a his face": 13.5, "S6-5 floor": 17.5, "S6-4b his face": 20.1, "black": 22.7, "end": 23.7}, "all_sound_stops": 14.45, "word_groups": {}, "sounds": {}}
for k, n in W.items():
    sp = spans(S["line-" + k], 28, 16); a, b = sp[0][0], sp[-1][1]
    if len(n) == 1: G = [(a, b)]
    else: i = max(range(len(sp) - 1), key=lambda i: sp[i + 1][0] - sp[i][1]); G = [(a, sp[i][1]), (sp[i + 1][0], b)]
    for q, g in zip(n, G): C["word_groups"][q] = [round(t, 2) for t in g]
sh = lambda x: round(x - 4.4, 3)
for k in ("vessel", "tick", "ball", "roll"): C["sounds"][k] = [{a: sh(b) for a, b in x.items()} for x in O["sounds"][k]]
C["sounds"]["her-breath"] = [{"start": round(a, 2), "end": round(b, 2), "loudest": round(a + np.convolve(S["fx-her-breath"][w(a, b)].mean(1) ** 2, np.ones(240) / 240, "same").argmax() / SR, 2).item()} for a, b in spans(S["fx-her-breath"], 26, 16)]
C["music"] = {"piece": "Schubert, Andantino D959 (Pitman), running on from scene 5, file 93.34 at 0.00", "under the voice (dB)": {"0.00 to 14.45": -23}, "stops dead": 14.45}
for k, t in C["word_groups"].items(): print("%-30s %5.2f %5.2f" % (k, *t))
for k, t in C["sounds"].items(): print("  ", k, [(x["start"], x["end"], x["loudest"]) for x in t])
print("sec    " + " ".join("%4d" % t for t in range(23)))
for k in ("voice", "effects", "room", "music"): print("%-7s" % k, " ".join("%4.0f" % d(S[k][w(t, t + 1)]) if d(S[k][w(t, t + 1)]) > -99 else "   ." for t in range(23)))
print("line LUFS", {k: round(pl.Meter(SR, block_size=.2).integrated_loudness(S["line-" + k]), 1) for k in W}); o = sf.read("s6-r1.wav")[0]
print("stop: 20 ms before %.0f, after %.0f | silence 14.5-17.6 %.1f, 19.9-22.7 %.1f, black %.1f" % (d(Y[w(14.43, 14.45)]), d(Y[w(14.452, 14.472)]), d(Y[w(14.5, 17.6)]), d(Y[w(19.9, 22.7)]), d(Y[w(22.7, 23.69)])))
print("against r1 moved 4.40: from 14.46 on, biggest difference %.7f; voice+effects+air 10.1 to the end %.7f" % (abs(Y[w(14.46, 23.7)] - o[w(18.86, 28.1)]).max(), max(abs(S[k][w(10.1, 23.7)] - sf.read(f"stems-r1/{k}.wav")[0][w(14.5, 28.1)]).max() for k in ("line-subah", "fx-vessel", "fx-tick", "fx-ball", "fx-roll", "bed-birds", "bed-morning-air"))))
print("cut into the morning, 50 ms levels 9.7 to 10.3:", " ".join("%.0f" % d(Y[w(t, t + .05)]) for t in np.arange(9.7, 10.3, .05)), "| pause after Khud 5.3 to 6.8, 0.1 s:", " ".join("%.0f" % d(Y[w(t, t + .1)]) for t in np.arange(5.3, 6.8, .1)))
rest = S["room"] + S["music"]; print("breath over the rest:", ["%.0f over %.0f" % (d(S["fx-her-breath"][w(x["start"], x["end"])]), d(rest[w(x["start"], x["end"])])) for x in C["sounds"]["her-breath"]])
m = S["music"].mean(1); print("music 0.1 s, 13.2 to 14.5:", " ".join("%.0f" % d(m[w(t, t + .1)]) for t in np.arange(13.2, 14.5, .1)))
s5 = sf.read("../s5/s5-r3.wav")[0]; z = np.vstack([sf.read("../s5/stems-r3/music.wav")[0][-SR:], S["music"][:SR]]); q = abs(np.diff(z, axis=0)).max(1); print("piano at the scene join: step %.6f, usual %.6f" % (q[SR - 1], np.percentile(q, 99)))
J = "cues-s6-r4.json"; assert not os.path.exists(J), "cues exist, not written again"; json.dump(C, open(J + ".part", "w"), indent=1, ensure_ascii=False); os.rename(J + ".part", J); print("wrote", J)
