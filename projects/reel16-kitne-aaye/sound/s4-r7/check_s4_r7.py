"""Measures s4-r7 from its stems (film clock, 0.00 = the cut in) -> cues-s4-r7.json. bash ../s6/run.sh check_s4_r7.py"""
import json, glob, numpy as np, soundfile as sf, pyloudnorm as pl
SR = 48000; rd = lambda f: sf.read(f, always_2d=True)[0]; dB = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); B = 20 / 30
def spans(x, rel=28, gap=8):
    v = x.mean(1); e = np.array([dB(v[i:i + 240]) for i in range(0, len(v) - 240, 240)]); on = e > e.max() - rel; i = 0; o = []
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + gap].any(): j += 1
            if j - i > 3: o.append((round(i / 200, 2), round(j / 200, 2)))
            i = j
        i += 1
    return o
NM = {"ask": "BETA Mummy... thodi der aapke paas baith jaaun?", "aao": "MUMMY Aao na, beta.", "breath-out": "BETA (long breath out)", "breath-in": "BETA (small breath in)", "m1": "BETA Mummy... main", "m2": "MUMMY Taiyaari ho gayi, beta?", "m3": "BETA Haan... ho rahi hai.", "m4": "MUMMY Kuch bol rahe the?", "m5": "BETA Kuch nahi. Aap tension mat lo."}
C = {"_": "Scene 4 round 7, measured from stems/. SCENE seconds in the FILM clock (r4's trimmed head), 0.00 = the cut in; frame = round(s * 30). Word parts: 28 dB under the line's loudest.", "length_s": 21.5, "words": {}, "sounds": {}}; L = {}
bed = rd("stems/room.wav") + rd("stems/music.wav") + rd("stems/effects.wav"); mt = pl.Meter(SR, block_size=.2)
for k, n in NM.items():
    x = rd(f"stems/line-{k}.wav"); sp = spans(x); g = [list(sp[0])]
    for a, b in sp[1:]:
        if a - g[-1][1] > .06: g.append([a, b])
        else: g[-1][1] = b
    C["words"][n] = g; L[k] = (g[0][0], g[-1][1]); i, j = int(L[k][0] * SR), int(L[k][1] * SR); print(f"{k:10} {L[k][0]:.2f} to {L[k][1]:.2f}  LUFS {mt.integrated_loudness(np.vstack([x[i:j], np.zeros((max(0, 9700-j+i), 2))])):.1f}, over the rest {dB(x[i:j]) - dB(bed[i:j]):.0f} dB  parts", g)
for k in ("needles", "cushion", "cloth", "cushion-back"): C["sounds"][k] = spans(rd(f"stems/fx-{k}.wav"), 26, 16); print(k, C["sounds"][k])
print("cheek lands %.2f > Mummy... : %.2f s | main ends - she starts: overlap %.2f | her line > Haan %.2f | hai > Kuch bol %.2f | the > Kuch nahi %.2f" % (5.80 - B, L["m1"][0] - 5.80 + B, L["m1"][1] - L["m2"][0], L["m3"][0] - L["m2"][1], L["m4"][0] - L["m3"][1], L["m5"][0] - L["m4"][1]))
m = rd("stems/music.wav"); r = rd("../s4/stems-r3/music.wav"); q = lambda x, a: dB(x[int(a * SR):int((a + .5) * SR)]); print("piano, every 0.5 s, dB:", " ".join(f"{t:.1f}:{q(m, t):.0f}" for t in np.arange(5, 21, .5)))
f = 20 * np.log10(np.sqrt(np.convolve(m.mean(1) ** 2, np.ones(4800) / 4800, "same")) + 1e-9); a, b = L["m4"][1], L["m5"][0]; z = f[int(a * SR):int(b * SR)]; print("piano in the silence %.2f to %.2f: 0.1 s peak %.1f, median %.1f; whole scene median %.1f, highest %.1f at %.2f" % (a, b, z.max(), np.median(z), np.median(f[int(5.2 * SR):]), f.max(), f.argmax() / SR))
C["silence"] = [a, b]; C["music"] = "Schubert D959 Andantino (Pitman), first note 5.13 = file 49.87, unbroken to 66.24 at the cut; scene 5 goes on to 67.95 at its 1.71, then from 78.15, so that the note 78.41 falls at its 1.97 as before"; json.dump(C, open("cues-s4-r7.json", "w"), indent=1)
y = rd("s4-r7.wav"); print("clipped", int((abs(y) > .99).sum()), "peak %.2f" % (20 * np.log10(abs(y).max())), "quietest 0.1 s %.0f dB" % min(dB(y[i:i + 4800]) for i in range(0, len(y) - 4800, 4800)))

g = C["words"][NM["m1"]]; p0, p1 = g[0][1], g[1][0]; i, j = int(p0 * SR), int(p1 * SR); z = f[i:j]; print("PAUSE %.2f to %.2f = %.2f s: piano 0.1 s peak %.1f, median %.1f; room+needles+piano %.1f; breath in alone %.1f (loudest 30 ms)" % (p0, p1, p1 - p0, z.max(), np.median(z), dB(bed[i:j]), max(dB(rd("stems/line-breath-in.wav")[q:q + 1440]) for q in range(i, j - 1440, 240))))
