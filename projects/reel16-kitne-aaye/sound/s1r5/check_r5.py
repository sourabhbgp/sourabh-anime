"""Checks for the round 5 sound. Run from sound/s1r5, packages as build_r5.py."""
import json, re, subprocess, numpy as np, soundfile as sf, os
Q = json.load(open("cues-r5.json")); os.chdir("../music"); exec(open("build_music.py").read().split('if __name__')[0].replace('json.load(open("cues.json"))', "Q")); os.chdir("../s1r5")
v, fx, bed, nw = (rd(f"stems/{k}.wav") for k in ("voice", "effects", "room", "new-sounds")); V = pl.Meter(SR).integrated_loudness(v); bp = lambda x: np.repeat(sosfiltfilt(butter(4, [300, 8000], "band", fs=SR, output="sos"), x.mean(1))[:, None], 2, 1)
pv = bp(v); Vp = pl.Meter(SR).integrated_loudness(pv); pbl = loud(bp(bed), .8); m = lambda c, a, q: 10 * np.log10(np.mean(10 ** (c[int((a - T0) * 100):int((q - T0) * 100)] / 10))); r = lambda x, a, b: 20 * np.log10(np.sqrt(np.mean(x[smp(a):smp(b)] ** 2)) + 1e-9)
# against round 3: no music, no new sounds, spoon apart; from 7.60 on it must be the same + 1.00 s
R3 = [rd(f"../s1/stems-r2/{k}.wav") for k in ("hall", "street", "breath", "laugh", "paper", "ball", "batoff", "slide", "pat", "spoon")]; old = sum(R3); a = smp(7.60); n = min(len(old), NE - SR); d = (fx + bed - nw)[a:a + n - (a - SR)] - old[a - SR:n]
print("room + effects from 7.60 against round 3 + 1.00 s, largest difference %.1f dB" % (20 * np.log10(np.abs(d).max() + 1e-12)))
print("new sounds over room+voice, peak 30 ms:", [(k, t, round(max(r(nw, t + i * .01 - .05, t + i * .01 - .02) for i in range(14)), 1), round(r(v, t, t + .12), 1), round(r(bed, t, t + .12), 1)) for k, t in (("fingers", 16.70), ("toe", 18.10), ("papa", 19.15))])
ROWS = [("4.00-5.80 the glide, alone", 4, 5.8), ("6.60-12.30 joy", 6.6, 12.3), ("12.50-16.20 the fall", 13.2, 15.6), ("16.25-21.20 sister, bat", 16.9, 21.2), ("21.45-21.80 haan?", 21.45, 21.8), ("21.80-23.10 hands", 22.2, 23.1), ("24.20-28.90 almirah, last line", 24.2, 28.9), ("29.00-30.60 smile goes", 29.5, 30.6), ("tail", 30.6, 33.9)]
for k in "123":
    z = rd(f"stems/music-{k}-with-tail.wav"); l = loud(z, .8); lp = loud(bp(z), .8); print(f"\noption {k}: music under voice | phone band under phone voice | phone music over room")
    for t, a, q in ROWS: print(f"  {t:32s}{m(l, a, q) - V:6.1f} {m(lp, a, q) - Vp:6.1f}" + (f" {m(lp, a, q) - m(pbl, a, q):6.1f}" if a < 30 else ""))
    print("  haan? over the music: full %.1f phone %.1f | last line %.1f phone %.1f" % (r(v, 21.45, 21.8) - r(z, 21.45, 21.8), r(pv, 21.45, 21.8) - r(bp(z), 21.45, 21.8), r(v, 27.95, 28.86) - r(z, 27.95, 28.86), r(pv, 27.95, 28.86) - r(bp(z), 27.95, 28.86)))
    f = loud(z, .25)[:int((END - T0 + 3) * 100)] - V; s = [l[i:i + 100].mean() - V for i in range(0, len(l) - 130, 50)]; print("  1 s windows", " ".join(f"{T0 + i * .5:.1f}:{x:.0f}" for i, x in enumerate(s)), "| quietest .25 s %.1f at %.2f" % (f.min(), T0 + f.argmin() / 100))
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"hook-plus-s1-r5-m{k}.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    o = sf.read(f"hook-plus-s1-r5-m{k}.wav", dtype="int32")[0]; h = sf.read("../s1/hook-plus-s1-r3.wav", dtype="int32")[0]; j = np.abs(np.diff(o[4 * SR - 48:4 * SR + 48] / 2 ** 31, axis=0)).max()
    print("  I", re.search(r"I:\s+(\S+)", e)[1], "TP", re.search(r"Peak:\s+(\S+)", e)[1], "length", len(o) / SR, "hook identical", bool((o[:4 * SR] == h[:4 * SR]).all()), "| largest step at 4.00 %.4f" % j)
