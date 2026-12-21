"""Checks for scene 2 v5: loudness, real times of every word group and sound, music against the voice, cleared windows, the join to scene 1.
Run from sound/s2v5, packages as build_s2v5.py. Writes phone and join versions to ../../../../../private scratch (argument 1, a folder)."""
import json, re, subprocess, sys, glob, numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfiltfilt
Q = json.load(open("cues-s2v5.json")); SR = 48000; NE = round(Q["length"] * SR); OUT = sys.argv[1] if len(sys.argv) > 1 else "."
S = {p.split("/")[-1][:-4]: sf.read(p, always_2d=True)[0] for p in sorted(glob.glob("stems/*.wav"))}
d = lambda y: 20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9); w = lambda a, b: slice(int(a * SR), int(b * SR)); I = lambda y: pl.Meter(SR).integrated_loudness(y)
bp = lambda x: sosfiltfilt(butter(4, [300, 4000], "band", fs=SR, output="sos"), x, axis=0)
for f in ("s2-r1.wav", "s2-r1-take2.wav", "s2-r1-nomusic.wav"):
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; y = sf.read(f)[0]
    print(f, "len", len(y) / SR, "I", re.search(r"I:\s+(\S+)", t)[1], "TP", re.search(r"Peak:\s+(\S+)", t)[1], "clipped", int((abs(y) > .999).sum()), "digital zeros", int((abs(y).max(1) == 0).sum()), "mono change %.1f" % (I(y) - I(np.repeat(y.mean(1)[:, None], 2, 1))))
def spans(x, rel, gap, top=None):
    v = x.mean(1); e = np.array([d(v[i:i + 240]) for i in range(0, len(v) - 240, 240)]); top = e.max() if top is None else top; on = e > top - rel; i = 0; o = []
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j + gap].any(): j += 1
            if j - i > 2: o.append((i / 200, j / 200, e[i:j].max() - top))
            i = j
        i += 1
    return o
print("word groups (start-end, loudest dB against the loudest word): voice set 1 | set 2")
for k in sorted(x for x in S if x.startswith("line-")): print("  ", k, " ".join(f"{a:.2f}-{b:.2f}({m:.0f})" for a, b, m in spans(S[k][:NE], 30, 12)))
print("sounds (start-end, loudest dB):")
for k in sorted(S):
    if k.startswith("fx-"): print("  ", k, " ".join(f"{a:.2f}-{b:.2f}({m + d(S[k][:NE].max()):.0f})" for a, b, m in spans(S[k][:NE], 30, 20)))
v1, m, r, fx = S["voice-1"], S["music-with-tail"], S["room"], S["effects"]; VS = I(sf.read(Q["s1_voice_stem"])[0])
def L(x, a, b): return pl.Meter(SR, block_size=.4).integrated_loudness(x[w(a, b)])
print("music against the scene 1 voice level (LU) | phone band music over room (dB):")
for n, a, b in (("evening 1, Papa", 1.25, 3.37), ("Badhiya, Papa", 3.45, 4.34), ("hold, melt 1", 4.4, 6.4), ("evening 2, Aur taiyaari", 6.5, 7.62), ("hold, melt 2", 7.7, 9.4), ("evening 3", 9.4, 11.6), ("ring out", 11.7, 12.9), ("after 13.0", 13.0, 16.9)):
    print(f"   {n:26s} {L(m, a, b) - VS if d(m[w(a, b)]) > -90 else -99:6.1f}   {d(bp(m)[w(a, b)]) - d(bp(r)[w(a, b)]):6.1f}")
print("music 0.1 s RMS 4.0 to 13.2:", " ".join(f"{t:.1f}:{d(m[w(t, t + .1)]):.0f}" for t in np.arange(4.0, 13.2, .1)))
for n, a, b in (("voice", 1.25, 3.37), ("voice", 6.5, 7.62)): print(f"   {n} {a}-{b} over music: full {d(v1[w(a, b)]) - d(m[w(a, b)]):.1f} phone {d(bp(v1)[w(a, b)]) - d(bp(m)[w(a, b)]):.1f}; over room {d(v1[w(a, b)]) - d(r[w(a, b)]):.1f}")
print("cleared windows: loudest 50 ms of effects, room, music (dB):")
pk = lambda x: 20 * np.log10(np.sqrt(np.convolve(x.mean(1) ** 2, np.ones(2400) / 2400, "same")).max() + 1e-9)
for a, b in ((11.65, 12.55), (15.4, 16.9)): print(f"   {a}-{b}: effects {pk(fx[w(a, b)]):.0f} room {pk(r[w(a, b)]):.0f} music {pk(m[w(a, b)]):.0f} | room median 50 ms {np.median([d(r[w(t, t + .05)]) for t in np.arange(a, b - .05, .05)]):.0f}")
print("room RMS per second:", " ".join(f"{t}:{d(r[w(t, t + 1)]):.0f}" for t in range(17)))
j1 = sf.read("../s1r7/hook-plus-s1-r7.wav")[0]; s2 = sf.read("s2-r1.wav")[0]; J = np.vstack([j1, s2]); c = len(j1); k = np.abs(np.diff(J[c - 4800:c + 4800], axis=0)).max(1)
print("join to scene 1 r7: step at the cut %.4f, largest step in the 0.1 s around %.4f, normal before %.4f" % (k[4799], k[4790:4810].max(), k[:4700].max()), "| 0.1 s levels around:", [round(d(J[c + i * 4800:c + (i + 1) * 4800]), 1) for i in range(-5, 6)])
sf.write(f"{OUT}/join-s1r7-s2.wav", J[c - 8 * SR:], SR, subtype="PCM_24")
for f in ("s2-r1", "s2-r1-take2"):
    y = sf.read(f + ".wav")[0]; sf.write(f"{OUT}/{f}-phone.wav", bp(y.mean(1)), SR, subtype="PCM_24")
