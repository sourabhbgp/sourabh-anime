"""Measure one scene and write its cue file. Run: python check345.py s3|s4|s5 (packages as build_s3.py). Read-back copies go to $OUT."""
import sys, os, json, re, subprocess, glob, numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfiltfilt
sc = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(f"{HERE}/../{sc}"); SR = 48000; OUT = os.environ.get("OUT", ".")
S = {p.split("/")[-1][:-4]: sf.read(p, always_2d=True)[0] for p in sorted(glob.glob("stems/*.wav"))}; Y = sf.read(f"{sc}-r1.wav")[0]; L = len(Y) / SR
d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); w = lambda a, b: slice(int(a * SR), int(b * SR)); bp = lambda x: sosfiltfilt(butter(4, [300, 4000], "band", fs=SR, output="sos"), x, axis=0)
wb = lambda x: sosfiltfilt(butter(3, [300, 10000], "band", fs=SR, output="sos"), x, axis=0)
W = dict(re.findall(r's\.line\("([\w-]+)".*?\[((?:"[^"]*"(?:, )?)+)\]\)', open(f"build_{sc}.py").read())); W = {k: re.findall(r'"([^"]*)"', v) for k, v in W.items()}
def spans(x, rel, gap):
    v = x.mean(1); e = np.array([d(v[i:i + 240]) for i in range(0, len(v) - 240, 240)]); on = e > e.max() - rel; i = 0; o = []
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + gap].any(): j += 1
            if j - i > 3: o.append([i / 200, j / 200])
            i = j
        i += 1
    return o
cues = {"_": f"Scene {sc[1]}, MEASURED from the stems of {sc}-r1.wav. SCENE seconds, 0.00 = the cut in; frame = round(s * 30). Word groups: audible start and end (28 dB under the line's loudest). Sounds: start, end, loudest moment.", "length_s": round(L, 2), "word_groups": {}, "sounds": {}, "music": None}
for k, names in W.items():
    x = S["line-" + k]; sp = spans(x, 28, 8); a, b = sp[0][0], sp[-1][1]
    if len(names) == 1: G = [(a, b)]
    else:                                                 # the split between two groups: the longest gap, or the deepest dip in the middle half
        gaps = [(sp[i + 1][0] - sp[i][1], i) for i in range(len(sp) - 1)]
        if gaps and max(gaps)[0] >= .04: i = max(gaps)[1]; G = [(a, sp[i][1]), (sp[i + 1][0], b)]
        else:
            v = x.mean(1); q = min((d(v[w(t, t + .02)]), t) for t in np.arange(a + .3 * (b - a), a + .75 * (b - a), .005))[1]; G = [(a, q), (q + .02, b)]
    if '@' in names[1:2].__str__(): c = float(names[1].split('@')[1]); G = [(a, c - .01), (c + .01, b)]; names[1] = names[1].split('@')[0]
    for n, (p, q) in zip(names, G): cues["word_groups"][n] = [round(float(p), 2), round(float(q), 2)]
def top(x, a, b): v = np.convolve(x[w(a, b)].mean(1) ** 2, np.ones(240) / 240, "same"); return round(float(a + int(v.argmax()) / SR), 2)
for k in S:
    if k.startswith("fx-"): cues["sounds"][k[3:]] = [{"start": round(a, 2), "end": round(b, 2), "loudest": top(S[k], a, b)} for a, b in spans(S[k], 26, 16)]
if "music" in S:
    m = np.abs(S["music"]).max(1); nz = np.nonzero(m > 1e-4)[0]; cues["music"] = {"piece": "Schubert, Andantino D959 (Pitman), file 49.87 s on, unbroken", "first_note": 5.8, "fade_from": 15.15, "silent_from": round(float(nz[-1]) / SR, 2)}
cues["plan_times_moved (plan > now)"] = json.load(open(f"{HERE}/moves345.json"))[sc]; json.dump(cues, open(f"cues-{sc}.json", "w"), indent=1, ensure_ascii=False)
print("==", sc); [print("  ", n, t, "%.2f s" % (t[1] - t[0])) for n, t in cues["word_groups"].items()]; print("  ", {k: [(e["start"], e["end"], e["loudest"]) for e in v] for k, v in cues["sounds"].items()}, cues["music"])
for f in (f"{sc}-r1.wav", f"{sc}-r1-nomusic.wav"):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; y = sf.read(f)[0]
    print("  ", f, "len", len(y) / SR, "I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1], "clipped", int((abs(y) > .999).sum()), "digital zeros", int((abs(y).max(1) == 0).sum()))
mt = pl.Meter(SR, block_size=.2); bed = S["room"] + S.get("music", 0); fx = S["effects"]; rest = bed + fx
print("   lines: LUFS | over everything else, full / phone band (dB)")
for k in W:
    g = [v for n, v in cues["word_groups"].items() if n in W[k]]; a, b = g[0][0], g[-1][1]; x = S["line-" + k]
    print(f"     {k:11s} {mt.integrated_loudness(x):6.1f} | {d(x[w(a, b)]) - d(rest[w(a, b)]):5.1f} / {d(bp(x)[w(a, b)]) - d(bp(rest)[w(a, b)]):5.1f}")
print("   sounds: loudest 24 ms over room + music, 300 Hz to 10 kHz (dB)")
for k, v in cues["sounds"].items():
    P, R = wb(S["fx-" + k]), wb(bed); print("     ", k, [round(d(P[w(e["loudest"] - .012, e["loudest"] + .012)]) - d(R[w(max(0, e["loudest"] - .3), e["loudest"] + .3)])) for e in v])
print("   room per 1 s:", " ".join(f"{d(S['room'][w(t, t + 1)]):.0f}" for t in range(int(L))), "| largest 50 ms bump %.1f dB" % (max(d(S["room"][w(t, t + .05)]) for t in np.arange(0, L - .05, .05)) - d(S["room"])))
if "music" in S:
    M = S["music"]; print("   music against scene 1's voice (-12.9), LU:", " ".join(f"{a}-{b}:{pl.Meter(SR, block_size=.4).integrated_loudness(M[w(a, b)]) + 12.9:.1f}" for a, b in ((5.8, 7.2), (7.5, 8), (8.05, 9.3), (10.25, 11.4), (11.5, 13.3), (13.8, 14.85), (15.0, 15.8))), "| over room, phone band", " ".join(f"{d(bp(M)[w(a, b)]) - d(bp(S['room'])[w(a, b)]):.0f}" for a, b in ((5.8, 7.2), (8.05, 9.3), (11.5, 13.3), (13.8, 14.85))))
sf.write(f"{OUT}/{sc}-phone.wav", bp(Y.mean(1)), SR, subtype="PCM_24")
