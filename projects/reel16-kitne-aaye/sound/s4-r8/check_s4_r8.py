"""Measures s4-r8 from its stems (film clock, 0.00 = the cut in) -> cues-s4-r8.json. bash ../s6/run.sh check_s4_r8.py"""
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
NM = {"ask": "BETA Mummy... thodi der aapke paas baith jaaun?", "aao": "MUMMY Aao na, beta.", "breath-out": "BETA (long breath out)", "breath-in": "BETA (breath in, held)", "breath-go": "BETA (lets it go)", "m1": "BETA Mummy...", "m2": "MUMMY Taiyaari kaisi chal rahi hai, beta?", "m3": "BETA Haan... theek hai.", "m4": "MUMMY Kuch bol rahe the?", "m5": "BETA Kuch nahi. Aap tension mat lo."}
C = {"_": "Scene 4 round 8, measured from stems/. SCENE seconds in the FILM clock (r4's trimmed head), 0.00 = the cut in; frame = round(s * 30). Word parts: 28 dB under the line's loudest.", "length_s": 23.2, "words": {}, "sounds": {}}; L = {}
bed = rd("stems/room.wav") + rd("stems/music.wav") + rd("stems/effects.wav"); mt = pl.Meter(SR, block_size=.2)
for k, n in NM.items():
    x = rd(f"stems/line-{k}.wav"); sp = spans(x); g = [list(sp[0])]
    for a, b in sp[1:]:
        if a - g[-1][1] > .06: g.append([a, b])
        else: g[-1][1] = b
    C["words"][n] = g; L[k] = (g[0][0], g[-1][1]); i, j = int(L[k][0] * SR), int(L[k][1] * SR); print(f"{k:10} {L[k][0]:.2f} to {L[k][1]:.2f}  LUFS {mt.integrated_loudness(np.vstack([x[i:j], np.zeros((max(0, 9700-j+i), 2))])):.1f}, over the rest {dB(x[i:j]) - dB(bed[i:j]):.0f} dB  parts", g)
for k in ("needles", "cushion", "cloth", "cushion-back"): C["sounds"][k] = spans(rd(f"stems/fx-{k}.wav"), 26, 16); print(k, C["sounds"][k])
print("cheek lands %.2f > Mummy... : %.2f s | Mummy... > Taiyaari %.2f | her line > Haan %.2f | hai > Kuch bol %.2f | the > Kuch nahi %.2f" % (5.80 - B, L["m1"][0] - 5.80 + B, L["m2"][0] - L["m1"][1], L["m3"][0] - L["m2"][1], L["m4"][0] - L["m3"][1], L["m5"][0] - L["m4"][1]))
m = rd("stems/music.wav"); r = rd("../s4/stems-r3/music.wav"); q = lambda x, a: dB(x[int(a * SR):int((a + .5) * SR)]); print("piano, every 0.5 s, dB:", " ".join(f"{t:.1f}:{q(m, t):.0f}" for t in np.arange(5, 22.6, .5)))
f = 20 * np.log10(np.sqrt(np.convolve(m.mean(1) ** 2, np.ones(4800) / 4800, "same")) + 1e-9); a, b = L["m4"][1], L["m5"][0]; z = f[int(a * SR):int(b * SR)]; print("piano in the silence %.2f to %.2f: 0.1 s peak %.1f, median %.1f; whole scene median %.1f, highest %.1f at %.2f" % (a, b, z.max(), np.median(z), np.median(f[int(5.2 * SR):]), f.max(), f.argmax() / SR))
C["silence"] = [a, b]; C["music"] = "Schubert D959 Andantino (Pitman), first note 5.13 = file 49.87, unbroken to 67.94 at the cut; scene 5 goes on to 69.88 at its 1.94, then the note 78.41 falls at its 1.97 as before"; json.dump(C, open("cues-s4-r8.json", "w"), indent=1)
y = rd("s4-r8.wav"); print("clipped", int((abs(y) > .99).sum()), "peak %.2f" % (20 * np.log10(abs(y).max())), "quietest 0.1 s %.0f dB" % min(dB(y[i:i + 4800]) for i in range(0, len(y) - 4800, 4800)))

p0, p1 = L["m1"][1], L["m2"][0]; i, j = int(p0 * SR), int(p1 * SR); z = f[i:j]; br = lambda k: max(dB(rd(f"stems/line-{k}.wav")[q:q + 1440]) for q in range(i, j, 240)); print("PAUSE %.2f to %.2f = %.2f s: piano 0.1 s peak %.1f, median %.1f; room+needles+piano %.1f; breath in %.1f, let go %.1f (loudest 30 ms); in at +%.2f, go at +%.2f" % (p0, p1, p1 - p0, z.max(), np.median(z), dB(bed[i:j]), br("breath-in"), br("breath-go"), L["breath-in"][0] - p0, L["breath-go"][0] - p0))
