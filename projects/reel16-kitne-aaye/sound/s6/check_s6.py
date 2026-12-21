"""Measure the ending: words, sounds, levels, joins; writes cues-s6.json. bash run.sh check_s6.py <version>"""
import sys, json, glob, numpy as np, soundfile as sf, pyloudnorm as pl
v = sys.argv[1]; SR = 48000; S = {p.split("/")[-1][:-4]: sf.read(p, always_2d=True)[0] for p in glob.glob(f"stems-{v}/*.wav")}; Y = sf.read(f"s6-{v}.wav")[0]; W = json.load(open(f"stems-{v}/words.json"))
d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); w = lambda a, b: slice(round(a * SR), round(b * SR))
def spans(x, rel, gap):
    m = x.mean(1); e = np.array([d(m[i:i + 240]) for i in range(0, len(m) - 240, 240)]); on = e > e.max() - rel; i = 0; o = []
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + gap].any(): j += 1
            if j - i > 3: o.append((i / 200, j / 200))
            i = j
        i += 1
    return o
C = {"_": f"The ending, MEASURED from the stems of s6-{v}.wav. SCENE seconds, 0.00 = the cut out of scene 5; frame = round(s * 30).", "length_s": round(len(Y) / SR, 2), "pictures": {"S6-1 bed": 0.0, "S6-2 door night": 9.2, "S6-3 door morning": 14.4, "S6-4a his face": 17.9, "S6-5 floor": 21.9, "S6-4b his face": 24.5, "black": 27.1, "end": 28.1}, "all_sound_stops": 18.85, "word_groups": {}, "sounds": {}}
for k, n in W.items():
    sp = spans(S["line-" + k], 28, 8); a, b = sp[0][0], sp[-1][1]
    if len(n) == 1: G = [(a, b)]
    else: i = max(range(len(sp) - 1), key=lambda i: sp[i + 1][0] - sp[i][1]); G = [(a, sp[i][1]), (sp[i + 1][0], b)]
    for q, g in zip(n, G): C["word_groups"][q] = [round(t, 2) for t in g]
for k in S:
    if k.startswith("fx-"): C["sounds"][k[3:]] = [{"start": round(a, 2), "end": round(b, 2), "loudest": round(a + np.convolve(S[k][w(a, b)].mean(1) ** 2, np.ones(240) / 240, "same").argmax() / SR, 2).item()} for a, b in spans(S[k], 26, 16)]
C["sounds"]["ball"] = [{"start": t, "loudest": round(t + np.convolve(S["fx-ball"][w(t, t + .08)].mean(1) ** 2, np.ones(96) / 96, "same").argmax() / SR, 3).item(), "end": round(t + .1, 2)} for t in (22.10, 22.73, 23.19, 23.52, 23.76)]
C["music"] = {"piece": "Schubert, Andantino D959 (Pitman), running on from scene 5, file 93.34 at 0.00", "under the voice (dB)": {"0.00 to 8.65": -23, "9.20 to 10.80": -29, "14.20 to 18.85": -23}, "stops dead": 18.85}
json.dump(C, open(f"cues-s6{'' if v == 'r1' else '-' + v}.json", "w"), indent=1, ensure_ascii=False)
for k, t in C["word_groups"].items(): print("%-28s %5.2f %5.2f" % (k, *t))
for k, t in C["sounds"].items(): print("  ", k, [(x["start"], x["end"], x["loudest"]) for x in t])
K = ("voice", "effects", "room", "music"); print("sec    " + " ".join("%4d" % t for t in range(28)))
for k in K: print("%-7s" % k, " ".join("%4.0f" % d(S[k][w(t, t + 1)]) if d(S[k][w(t, t + 1)]) > -99 else "   ." for t in range(28)))
print("line LUFS", {k: round(pl.Meter(SR, block_size=.2).integrated_loudness(S["line-" + k]), 1) for k in W})
rest = S["room"] + S["music"]
for k in ("her-breath", "quilt", "turns-over", "his-breath", "vessel", "tick", "ball", "roll"): print("  %-11s" % k, ["%.0f over %.0f" % (d(S["fx-" + k][w(x["start"], x["end"])]), d(rest[w(x["start"], x["end"])])) for x in C["sounds"][k]])
print("silence 18.9-22.0: %.1f | 24.3-27.1: %.1f | black %.1f" % (d(Y[w(18.9, 22)]), d(Y[w(24.3, 27.1)]), d(Y[w(27.1, 28.09)])), "| stop: 20 ms before %.0f, after %.0f" % (d(Y[w(18.83, 18.85)]), d(Y[w(18.852, 18.872)])))
