"""Checks for scene 2: loudness, real times, levels against the voice, the join to scene 1. Run from sound/s2, packages as build_s2.py."""
import json, re, subprocess, glob, numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfiltfilt, resample_poly
Q = json.load(open("cues-s2.json")); S = {p.split("/")[-1][:-4]: sf.read(p)[0] for p in sorted(glob.glob("stems/*.wav"))}; SR = 48000; NE = round(Q["length"] * SR)
d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); L = lambda y: pl.Meter(SR, block_size=.2).integrated_loudness(y); w = lambda a, b: slice(int(a * SR), int(b * SR))
bp = lambda x: sosfiltfilt(butter(4, [300, 8000], "band", fs=SR, output="sos"), x, axis=0)
for f in ("s2-r1-nomusic.wav", "s2-r1-m2.wav", "s2-r1-m2-take2.wav"):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; y = sf.read(f)[0]
    print(f, "len", len(y) / SR, "I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1], "clipped", int((abs(y) > .999).sum()), "zeros", int((abs(y).max(1) == 0).sum()), "mono change %.1f" % (L(y) - L(y.mean(1))))
for n in S:
    if n in ("room", "music-2-with-tail"): continue
    v = S[n].mean(1); e = np.array([d(v[i:i + 480]) for i in range(0, len(v) - 480, 480)]); on = e > max(e.max() - 24, -60); i = 0; o = []; gap = 6 if n.startswith("voice") else 12
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + gap].any(): j += 1
            if j - i > 1: o.append(f"{i / 100:.2f}-{j / 100:.2f} ({e[i:j].max():.0f})")
            i = j
        i += 1
    print(f"  {n:13s}", " ".join(o))
v, z, r = S["voice-1"], S["music-2-with-tail"], S["room"]; fx = sum(S[k] for k in ("breath-in", "mmm", "papa-throat", "bangles", "laugh", "boy-breath", "clock"))
for a, b, n in ((.65, 1.3, "breath"), (1.28, 1.5, "mmm"), (1.52, 1.95, "throat"), (2.1, 3.48, "sirf.."), (3.62, 5.5, "tumhare.."), (5.62, 6.33, "mannat hai"), (6.45, 7.0, "far laugh"), (7.0, 7.9, "clock, eyes")):
    print(f"  {n:12s} voice {d(v[w(a, b)]):6.1f} sounds {d(fx[w(a, b)]):6.1f} music {d(z[w(a, b)]):6.1f} room {d(r[w(a, b)]):6.1f} | phone band: voice {d(bp(v)[w(a, b)]):6.1f} sounds {d(bp(fx)[w(a, b)]):6.1f} music {d(bp(z)[w(a, b)]):6.1f} room {d(bp(r)[w(a, b)]):6.1f}")
A = Q["film_start"]; print("music LUFS per 0.5 s, under scene 1 voice:", " ".join(f"{t:.1f}:{pl.Meter(SR, block_size=.4).integrated_loudness(z[w(t, t + .6)]) - L(sf.read(Q['s1_voice_stem'])[0]):.0f}" for t in np.arange(0, 11.4, .5)))
s1 = sf.read(f"../s1r5/hook-plus-s1-r5-m2.wav")[0]; s2 = sf.read("s2-r1-m2.wav")[0]; c = round(A * SR); J = np.vstack([s1[:c], s2]); k = np.abs(np.diff(J[c - 4800:c + 4800].mean(1)))
print("join to scene 1: biggest sample step at the cut %.4f, in the 0.1 s around it %.4f" % (k[4796:4802].max(), k.max()), "| 0.1 s levels around it", [round(d(J[c + i * 4800:c + (i + 1) * 4800]), 1) for i in range(-5, 6)])
sf.write("/private/tmp/claude-501/s/602275086883/scratchpad/join.wav", J[c - 6 * SR:], SR)
for f in ("s2-r1-m2", "s2-r1-m2-take2"):
    y = sf.read(f + ".wav")[0].mean(1); p = bp(y); sf.write(f"/private/tmp/claude-501/s/602275086883/scratchpad/{f}-phone.wav", p, SR); sf.write(f"/private/tmp/claude-501/s/602275086883/scratchpad/{f}-full.wav", y, SR)
