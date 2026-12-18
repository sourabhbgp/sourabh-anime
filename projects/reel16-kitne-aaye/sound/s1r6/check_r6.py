"""Checks for the round 6 sound. Run from sound/s1r6, packages as build_r6.py."""
import json, re, subprocess, numpy as np, soundfile as sf, os
Q = json.load(open("cues-r6.json")); os.chdir("../music"); exec(open("build_music.py").read().split('if __name__')[0].replace('json.load(open("cues.json"))', "Q")); os.chdir("../s1r6")
v, fx, bed, nw = (rd(f"stems/{k}.wav") for k in ("voice", "effects", "room", "new-sounds")); V = pl.Meter(SR).integrated_loudness(v); bp = lambda x: np.repeat(sosfiltfilt(butter(4, [300, 8000], "band", fs=SR, output="sos"), x.mean(1))[:, None], 2, 1)
pv = bp(v); Vp = pl.Meter(SR).integrated_loudness(pv); pbl = loud(bp(bed), .8); m = lambda c, a, q: 10 * np.log10(np.mean(10 ** (c[int((a - T0) * 100):int((q - T0) * 100)] / 10))); r = lambda x, a, b: 20 * np.log10(np.sqrt(np.mean(x[smp(a):smp(b)] ** 2)) + 1e-9)
d5 = round(.8 * SR); R = {k: rd(f"../s1r5/stems/{k}.wav") for k in ("voice", "effects", "room", "new-sounds")}; big = lambda x: round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1)
print("voice against round 5 - 0.80 s, largest difference", big(v - R["voice"][d5:][:NE])); a = smp(6.80)
print("effects without the three small ones, from 6.80:", big(((fx - nw) - (R["effects"] - R["new-sounds"])[d5:][:NE])[a:]), "| room from 6.80:", big((bed - R["room"][d5:][:NE])[a:]))
pk = lambda x, t, w=.2: max((r(x, t - .1 + i * .005, t - .07 + i * .005), round(t - .1 + i * .005 + .015, 3)) for i in range(int(w / .005)))
for k, t, t5 in (("fingers", 16.10, 16.70), ("toe", 17.50, 18.10), ("papa", 18.30, 19.15)): print(k, "loudest 30 ms %.1f at %.3f" % pk(nw, t), "| round 5 %.1f" % pk(R["new-sounds"], t5)[0], "| sample peak %.1f, r5 %.1f" % (big(nw[smp(t - .1):smp(t + .2)]), big(R["new-sounds"][smp(t5 - .1):smp(t5 + .2)])), "| room %.1f voice %.1f" % (r(bed, t, t + .1), r(v, t, t + .1)))
z = rd("stems/music-with-tail.wav"); l = loud(z, .8); lp = loud(bp(z), .8); print("music under voice | phone | phone music over room")
for n, a, q in (("4.00-5.00 glide", 4, 5), ("5.80-11.50 joy", 5.8, 11.5), ("fall", 12.4, 14.8), ("sister, bat", 16.1, 20.4), ("haan?", 20.65, 21.0), ("hands", 21.4, 22.3), ("almirah, last line", 23.4, 28.1), ("smile goes", 28.7, 29.8), ("tail", 29.8, 33.1)): print(f"  {n:22s}{m(l, a, q) - V:6.1f} {m(lp, a, q) - Vp:6.1f}" + (f" {m(lp, a, q) - m(pbl, a, q):6.1f}" if a < 29.8 else ""))
for n, a, b in (("haan?", 20.65, 21.0), ("last line", 27.15, 28.06), ("Papa!", 5.81, 6.2)): print("  %s over the music: full %.1f phone %.1f" % (n, r(v, a, b) - r(z, a, b), r(pv, a, b) - r(bp(z), a, b)))
s = [l[i:i + 100].mean() - V for i in range(0, len(l) - 130, 50)]; print("  1 s windows", " ".join(f"{T0 + i * .5:.1f}:{x:.0f}" for i, x in enumerate(s)))
f = loud(z, .25)[:int((END - T0 + 3) * 100)]; tl = np.interp(np.arange(len(f)) / 100 + T0, *zip(*C["level"])); w = f - V - tl; print("  quietest .25 s against the planned line:", [(round(T0 + i / 100, 2), round(w[i], 1)) for i in range(20, len(w) - 20, 1) if w[i] == w[max(0, i - 60):i + 60].min() and w[i] < -4])
print("  onset of the big chord, film time %.2f" % (4.0 + 33.63 - 8.382))
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", "hook-plus-s1-r6.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
o = sf.read("hook-plus-s1-r6.wav", dtype="int32")[0]; h = sf.read("../s1/hook-plus-s1-r3.wav", dtype="int32")[0]; D = np.abs(np.diff(o[4 * SR - 4800:4 * SR + 4800] / 2 ** 31, axis=0)).max(1)
print("  I", re.search(r"I:\s+(\S+)", e)[1], "TP", re.search(r"Peak:\s+(\S+)", e)[1], "length", len(o) / SR, "hook identical", bool((o[:4 * SR] == h[:4 * SR]).all()), "| step at 4.00 %.4f, normal steps before %.4f after %.4f" % (D[4799], D[:4790].max(), D[4810:].max()))
