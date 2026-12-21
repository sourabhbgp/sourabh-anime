"""Checks for scene 2 r3b and the cue file for the picture. Run from sound/s2r3b, packages as build_s2r3b.py:
python check_s2r3b.py [scratch folder for the phone and join copies]. Writes cues-s2r3b.json and join-s1r7-s2r3b.wav (for listen.html)."""
import json, re, subprocess, sys, glob, numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfiltfilt
Q = json.load(open("params-s2r3b.json")); SR = 48000; NE = round(Q["length"] * SR); OUT = sys.argv[1] if len(sys.argv) > 1 else "."
S = {p.split("/")[-1][:-4]: sf.read(p, always_2d=True)[0] for p in sorted(glob.glob("stems/*.wav"))}
d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); w = lambda a, b: slice(int(a * SR), int(b * SR)); I = lambda y: pl.Meter(SR).integrated_loudness(y)
bp = lambda x: sosfiltfilt(butter(4, [300, 4000], "band", fs=SR, output="sos"), x, axis=0)
for f in ("s2-r3b.wav", "s2-r3b-nomusic.wav"):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; y = sf.read(f)[0]
    print(f, "len", len(y) / SR, "I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1], "clipped", int((abs(y) > .999).sum()), "digital zeros", int((abs(y).max(1) == 0).sum()), "mono change %.1f" % (I(y) - I(np.repeat(y.mean(1)[:, None], 2, 1))))
y = sf.read("s2-r3b.wav")[0]; st = [pl.Meter(SR, block_size=3.0).integrated_loudness(y[w(a, a + 3)]) for a in np.arange(0, Q["length"] - 3, .5)]; print("loudest 3 s window %.1f LUFS" % max(st))
def spans(x, rel, gap, top=None):
    v = x.mean(1); e = np.array([d(v[i:i + 240]) for i in range(0, len(v) - 240, 240)]); top = e.max() if top is None else top; on = e > top - rel; i = 0; o = []
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + gap].any(): j += 1
            if j - i > 2: o.append((round(i / 200, 2), round(j / 200, 2), round(float(e[i:j].max()), 1)))
            i = j
        i += 1
    return o
cues = {"_": "Scene 2 r3b, MEASURED from the stems of s2-r3b.wav. SCENE seconds, 0.00 = end of scene 1 (film 29.80); frame = round(s * 30). Word groups: start and end of the audible voice (30 dB under its loudest). Sounds: start and end (30 dB under the sound's loudest), and its loudest moment.",
        "length_s": Q["length"], "word_groups": {}, "sounds": {}, "beds": {}, "music": {}}
print("word groups:")
names = {"A": ["E1 PAPA Aur,", "E1 PAPA taiyaari kaisi chal rahi hai?"], "BETA": ["E1 BETA Badhiya,", "E1 BETA Papa."], "B": ["E2 PAPA Aur,", "E2 PAPA taiyaari?"]}
for k in ("A", "BETA", "B"):
    sp = spans(S[f"line-{k}"][:NE], 30, 12); print("  ", k, sp)
    if len(sp) > 2:                                       # merge breaths into the two groups: the longest gap splits them
        g = int(np.argmax([sp[i + 1][0] - sp[i][1] for i in range(len(sp) - 1)])); sp = [(sp[0][0], sp[g][1]), (sp[g + 1][0], sp[-1][1])]
    if len(sp) == 1:                                      # "Badhiya, Papa." runs together at this threshold: split at the deepest 10 ms dip between the words
        v = S[f"line-{k}"][:NE].mean(1); a, b = sp[0][0], sp[0][1]; e = [(d(v[w(t, t + .01)]), t) for t in np.arange(a + .35, b - .25, .005)]; m_ = min(e)[1]
        sp = [(a, round(m_ - .02, 2)), (round(m_ + .03, 2), b)]
    for n, s_ in zip(names[k], sp): cues["word_groups"][n] = [s_[0], s_[1]]
def loudest(x, sec=.03):
    v = np.convolve(x.mean(1) ** 2, np.ones(int(sec * SR)) / int(sec * SR), "same"); return round(int(np.argmax(v)) / SR, 2)
print("sounds (start-end, loudest at):")
for k in sorted(S):
    if k.startswith("fx-"):
        sp = spans(S[k][:NE], 30, 20); x = S[k][:NE]; pk = []
        for a, b, _ in sp: pk.append(round(a + loudest(x[w(a, b)]), 2))
        cues["sounds"][k[3:]] = [{"start": a, "end": b, "loudest": p} for (a, b, _), p in zip(sp, pk)]; print("  ", k, [(a, b, p) for (a, b, _), p in zip(sp, pk)])
for k in ("bed-rain", "bed-birds", "bed-kids"):
    sp = spans(S[k][:NE], 20, 60); cues["beds"][k[4:]] = [[a, b] for a, b, _ in sp]; print("  ", k, sp)
m, v1, r, fx = S["music-with-tail"], S["voice"], S["room"], S["effects"]; VS = I(sf.read(Q["s1_voice_stem"])[0]); notes = json.load(open("stems/music-notes.json"))
ma = np.abs(m[:NE]).max(1); lastsnd = float(np.nonzero(ma > 1e-5)[0][-1] / SR)
cues["music"] = {"runs_on_from_scene_1": True, "last_note_struck": notes["last_note_scene_s"], "silent_from": round(lastsnd, 2), "restarts": []}
def L(x, a, b): return pl.Meter(SR, block_size=.4).integrated_loudness(x[w(a, b)])
print("music against the scene 1 voice level (LU) | phone band music over room (dB):")
for n, a, b in (("E1 Papa", 1.25, 3.37), ("E1 Badhiya Papa", 3.45, 4.34), ("E1 hold", 4.4, 5.45), ("M1", 5.95, 7.15), ("E2 Aur taiyaari", 8.1, 9.25), ("E2 hold", 9.4, 11.05), ("M2", 11.55, 12.75), ("E3 to last note", 13.25, 14.75), ("ring", 14.75, 16.05), ("after 16.05", 16.05, 19.05)):
    print(f"   {n:20s} {L(m, a, b) - VS if d(m[w(a, b)]) > -90 else -99:6.1f}   {d(bp(m)[w(a, b)]) - d(bp(r)[w(a, b)]):6.1f}")
for a, b in ((1.25, 3.37), (3.45, 4.34), (8.1, 9.25)): print(f"   voice {a}-{b} over music: full {d(v1[w(a, b)]) - d(m[w(a, b)]):.1f}, phone {d(bp(v1)[w(a, b)]) - d(bp(m)[w(a, b)]):.1f}; over room {d(v1[w(a, b)]) - d(r[w(a, b)]):.1f}, phone {d(bp(v1)[w(a, b)]) - d(bp(r)[w(a, b)]):.1f}")
rm = [d(m[w(t, t + 1)]) for t in range(0, 16)]; print("music RMS per 1 s:", " ".join(f"{t}:{x:.0f}" for t, x in enumerate(rm)))
rr = [d(r[w(t, t + .5)]) for t in np.arange(0, 19, .5)]; print("room RMS per 0.5 s:", " ".join(f"{t:.1f}:{x:.0f}" for t, x in zip(np.arange(0, 19, .5), rr)))
pk = lambda x: 20 * np.log10(np.sqrt(np.convolve(x.mean(1) ** 2, np.ones(2400) / 2400, "same")).max() + 1e-9)
for a, b in ((15.25, 16.05), (17.7, 18.15), (18.5, 19.05)): print(f"   quiet {a}-{b}: effects {pk(fx[w(a, b)]):.0f} room {pk(r[w(a, b)]):.0f} music {pk(m[w(a, b)]) if d(m[w(a, b)]) > -120 else -999:.0f}")
sc = S["fx-scrape"]; print("scrape loudest 30 ms at %.2f, %.1f dB (s2-r2's: -) ; mix around it %.1f dB" % (loudest(sc[:NE]), 20 * np.log10(np.sqrt(np.convolve(sc.mean(1) ** 2, np.ones(1440) / 1440, 'same').max())), d((y - sc[:NE])[w(17.2, 17.5)])))
r2 = sf.read("../s2v5/s2-r2.wav")[0]; dd = y[:len(r2)] - r2[:len(y)]
for a, b in ((0, 1), (1, 3.4), (3.4, 4.4), (4.4, 5.45)): print(f"   s2-r2 vs r3b {a}-{b}: difference {d(dd[w(a, b)]) - d(r2[w(a, b)]):.1f} dB under r2")
j1 = sf.read("../s1r7/hook-plus-s1-r7.wav")[0]; J = np.vstack([j1, y]); c = len(j1); k = np.abs(np.diff(J[c - 4800:c + 4800], axis=0)).max(1)
print("join to scene 1 r7: step at the cut %.4f, largest in the 0.1 s around %.4f, normal before %.4f" % (k[4799], k[4790:4810].max(), k[:4700].max()), "| 0.1 s levels:", [round(d(J[c + i * 4800:c + (i + 1) * 4800]), 1) for i in range(-5, 6)])
sf.write("join-s1r7-s2r3b.wav", J[c - 4 * SR:], SR, subtype="PCM_24")
sf.write(f"{OUT}/s2-r3b-phone.wav", bp(y.mean(1)), SR, subtype="PCM_24")
for k in ("A", "BETA", "B"): sf.write(f"{OUT}/line-{k}.wav", S[f"line-{k}"][:NE].mean(1), SR, subtype="PCM_24")
json.dump(cues, open("cues-s2r3b.json", "w"), indent=1); print("wrote cues-s2r3b.json")
