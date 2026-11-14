#!/usr/bin/env python3
"""Checks before anyone listens (I cannot listen, so the numbers stand in): writes build/CHECK.md.
  1. every line's loudness in our master vs the same words in the posted reel (out/final-instagram-c.mp4)
  2. her S5 call in the body vs the same words in the posted hook (must be within 1 LU)
  3. music vs room bed in 300 Hz to 4 kHz wherever the music should be heard (the reel eight lesson)
  4. integrated loudness, true peak, the loudest 3 s window (no window above about -10 LUFS)
  5. phone sim + mono fold-down: line loudness change and dialogue-over-rest margin on the phone
  6. timeline.json total = wav length; every cut and line inside the file; no em-dash in any text output
  7. per-scene loudness table and where the body limiter works hardest"""
import json, os, sys, glob, re
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import cues as C

OUT = []
p = lambda s="": OUT.append(s)
M = decode(os.path.join(AUDIO, "film-audio-v5.wav"))
V = decode(os.path.join(AUDIO, "stems/voice.wav")); R = decode(os.path.join(AUDIO, "stems/room-foley.wav"))
MU = decode(os.path.join(AUDIO, "stems/music.wav"))
REF = decode(os.path.join(OLD, "out/final-instagram-c.mp4"))
TL = json.load(open(os.path.join(AUDIO, "timeline.json")))


def seg_lufs(x, a, b):
    """gated-free K-weighted loudness over [a, b] (a short integrated reading for one line)"""
    from scipy.signal import lfilter
    y = x[int(a * SR):int(b * SR)]
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    k = lfilter(b2, a2, lfilter(b1, a1, y, axis=0), axis=0)
    # gate out the quiet 100 ms blocks below -30 dB relative so inner pauses do not count
    blk = int(0.1 * SR); ps = np.array([(k[i:i + blk] ** 2).sum(axis=1).mean() for i in range(0, len(k) - blk, blk)])
    if len(ps) == 0: return -99
    ps = ps[10 * np.log10(ps + 1e-12) > 10 * np.log10(ps.max()) - 20]
    return -0.691 + 10 * np.log10(ps.mean() + 1e-12)


# --- 1 + 2. lines vs the posted reel (posted C time = 13.90 + B time, B = voice-full-b.wav time)
p("# Film 02 audio v5: checks\n")
p("## 1. Line loudness: ours vs the posted reel (same words, short integrated, LUFS)\n")
p("| line | starts on | ours | posted | diff |"); p("|---|---|---|---|---|")
src = {l[0]: (l[3], l[4]) for l in C.LINES}
diffs = []
for l in TL["lines"]:
    if l["id"].startswith("LA"):
        continue                                   # his laugh is new in v2: nothing to compare in the posted reel
    b0, b1 = src[l["id"]]
    a, b = l["in"], l["out"]
    off = l["in"] - (a - 0)  # same
    ours = seg_lufs(M, a, b)
    pa = 13.90 + b0 + (a - [x for x in C.LINES if x[0] == l["id"]][0][5]); pb = pa + (b - a)
    post = seg_lufs(REF, pa, pb)
    diffs.append((l["id"], ours - post))
    p(f"| {l['id']} {l['text'][:38]} | {l['starts_on']} | {ours:.1f} | {post:.1f} | {ours - post:+.1f} |")
hook_call = seg_lufs(M, 0.005, 2.40)
body_call = [l for l in TL["lines"] if l["id"] == "L07a"][0]
bc = seg_lufs(M, body_call["in"], body_call["out"] - 0.05)
hk = decode(os.path.join(OLD, "video-v9c/hook/hook.wav"))[:int(C.HOOK_END * SR)]
GFm = [float(l.split("film gain ")[1].split(" dB")[0]) for l in open(os.path.join(AUDIO, "build/build-report.txt")) if "film gain" in l][0]
ref = hk * db(GFm); ours = M[:len(ref)]
blk = int(0.05 * SR); worst_h = min(20 * np.log10((np.abs(ours[i:i + blk]).max() + 1e-9) / (np.abs(ref[i:i + blk]).max() + 1e-9))
                                    for i in range(0, len(ref) - blk, blk) if np.abs(ref[i:i + blk]).max() > 1e-3)
p(f"\nHook: the posted hook raised by the film gain ({GFm:+.2f} dB); the limiters take its loudest peaks down by at most {-worst_h:.1f} dB")
p(f"\n## 2. Her call: hook {hook_call:.1f} vs S5 body {bc:.1f} LUFS: difference {bc - hook_call:+.1f} LU (target within 1)\n")

# --- 3. music over the bed (300 Hz to 4 kHz) in gaps where the music should be heard
p("## 3. Music vs room bed, 300 Hz to 4 kHz (2 s windows with no speech)\n")
speech = [(l["in"] - 0.3, l["out"] + 0.6) for l in TL["lines"]]
worst = []
for t in np.arange(C.CUT_T["S1-01"], TL["total"] - 2, 2.0):
    if any(a < t + 2 and b > t for a, b in speech):
        continue
    mu = band_rms_db(MU[int(t * SR):int((t + 2) * SR)]); ro = band_rms_db(R[int(t * SR):int((t + 2) * SR)])
    worst.append((mu - ro, t))
worst.sort()
p("Lowest margins (music minus room+foley, dB): " + ", ".join(f"{t:.0f}s {d:+.1f}" for d, t in worst[:10]))
p(f"\nWindows where room+foley is louder than the music in the band: {sum(1 for d, t in worst if d < 0)} of {len(worst)} "
  "(expected only on the loud game S5-03/S7-01, the temple bell, the clang, foley hits)\n")

# --- 4. loudness, peaks, 3 s windows
I, TP = lufs(os.path.join(AUDIO, "film-audio-v5.wav"))
ts, st = short_term(M, 3.0, 0.5)
p(f"## 4. Master: integrated {I:.1f} LUFS, true peak {TP:.1f} dBTP, loudest 3 s window {st.max():.1f} LUFS at {ts[st.argmax()]:.1f} s\n")
sc = TL["scenes"]; names = list(sc)
p("| scene | start | short-term median | max |"); p("|---|---|---|---|")
for i, s in enumerate(names):
    a = sc[s]; b = sc[names[i + 1]] if i + 1 < len(names) else TL["total"]
    m = (ts >= a) & (ts < b - 3)
    if m.sum():
        p(f"| {s} | {a:.2f} | {np.median(st[m]):.1f} | {st[m].max():.1f} |")

# --- 5. phone + mono
phone = filt(M, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300,lowpass=f=6000,equalizer=f=1500:t=q:w=1:g=3,pan=stereo|c0=c0|c1=c0")
vph = filt(V, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300,lowpass=f=6000,equalizer=f=1500:t=q:w=1:g=3,pan=stereo|c0=c0|c1=c0")
rest = filt(R + MU, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300,lowpass=f=6000,equalizer=f=1500:t=q:w=1:g=3,pan=stereo|c0=c0|c1=c0")
p("\n## 5. Phone sim (mono, 300 Hz to 6 kHz): dialogue over everything else, per line (dB, want 10 or more)\n")
low = []
for l in TL["lines"]:
    a, b = l["in"], l["out"]
    d = seg_lufs(vph, a, b) - seg_lufs(rest, a, b)
    low.append((d, l["id"]))
low.sort()
p(", ".join(f"{i} {d:.1f}" for d, i in low))
mono = M.mean(axis=1, keepdims=True).repeat(2, 1)
p(f"\nMono fold-down: integrated stereo {lufs(M)[0]:.1f} vs mono {lufs(mono)[0]:.1f} LUFS")

# --- 6. timeline + text checks
n = len(M) / SR
p(f"\n## 6. timeline.json total {TL['total']:.3f} s, wav {n:.3f} s ({'OK' if abs(n - TL['total']) < 0.01 else 'MISMATCH'})")
last = TL["cuts"][-1]
p(f"last cut ends {last['start'] + last['length']:.3f} (picture end {TL['picture_end']}), tail {TL['tail_after_picture']} s")
bad = []
for f in glob.glob(os.path.join(AUDIO, "*.md")) + glob.glob(os.path.join(AUDIO, "*.html")) + glob.glob(os.path.join(AUDIO, "*.json")) + glob.glob(os.path.join(AUDIO, "scripts/*.py")):
    if chr(0x2014) in open(f, encoding="utf-8").read():
        bad.append(os.path.basename(f))
p(f"em-dash check: {'none' if not bad else 'FOUND in ' + ', '.join(bad)}")

# --- 7. where the limiter works (body pre-limiter vs master)
pre = V + R + MU
pre[:int(C.HOOK_END * SR)] = 0
blk = int(0.05 * SR)
gr = []
for i in range(int(C.HOOK_END * SR), len(pre) - blk, blk):
    a = np.abs(pre[i:i + blk]).max(); b = np.abs(M[i:i + blk]).max()
    if a > 0: gr.append((20 * np.log10(b / a + 1e-12), i / SR))
gr.sort()
p("\n## 7. Body limiter: largest gain reductions (dB at time): " + ", ".join(f"{g:.1f} at {t:.2f}" for g, t in gr[:8]))
open(os.path.join(AUDIO, "build/CHECK.md"), "w").write("\n".join(OUT) + "\n")
print("\n".join(OUT))
