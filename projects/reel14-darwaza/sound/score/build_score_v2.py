"""Reel 14 Darwaza: score v2 = v1 retimed to the r4 cut (BUILD-R4-BRIEF.md, 2026-12-04; build_score_v1.py untouched).
r4 clock (reel s): bloom 6.567, scene 2 7.433, bell dead 12.433, jump 13.433, shoes 16.033, time jump 19.033, S3-01a
23.633, empty step 30.333, slam 32.833, tease 34.933, cab 38.367, switch 41.433, 05c 44.433, out 47.933, end 49.333
(1.0 s black). Seg 1 is split in P1's rest (track 6.85-8.0) so P2 lands 0.2 s after the jump: seg 1a reel = track +
6.417, seg 1b reel = track + 5.583; seg 2 reel = track - 5.297 (upper Sa on 05c + 1.52, P6 0.57 s after the slam).
The contour ends in the black (score tail), no run-on. v1 docstring follows:
Reel 14 Darwaza: score v1 (music only, no ducking), SCORE-PREP-BRIEF.md, against EMOTION-PACING.md section 4/5.

Track: "Bansuri sample E bass" (raga Bhairav alap) by Prithoo, Wikimedia Commons, public domain
(https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg), reel six's music, Sourabh's pick for Darwaza.
Sa = E4. One continuous bed on the plan's reel clock (48.23 s + 6 s run-on = 54.23 s):
  seg 1: track from 0.0, first note in the bloom (attack at reel 6.43); runs straight through scene 2, the time jump
         and scene 3 to the empty step (P1..P4).
  splice: inside two rests (track 26.35-28.15 and 37.1-38.7, both at the -37 dB floor), equal-power over 0.8 s, under
         a held ma: skips P5 (track 28.2-36.8, the loudest phrase) so that
  seg 2: P6 answers the slam, P7 climbs under the cab lines, P8's upper Sa (track 51.25) lands in 05c.
Rests are bridged with a held copy of the note before (averaged spectrum, 3 dB under, reel 13 build_half1.py method),
then a gentle leveler (partial, +/-6 dB) and the plan contour (qsin ramps 2.5-3 s). No speech ducking here.
Run from the repo root: .venv-voice/bin/python projects/reel14-darwaza/sound/score/build_score_v1.py
"""
import json, subprocess
from pathlib import Path
import numpy as np
import soundfile as sf

D = Path("projects/reel14-darwaza/sound/score")
SRC = D / "src/bansuri-bhairav-alap-E.wav"
SR = 48000

# ---- the plan's reel clock (EMOTION-PACING.md section 4). Retime here when the picture changes. ----
CLOCK = dict(bloom=6.567, s2=7.433, bell_dead=12.433, jump=13.433, shoes=16.033, timejump=19.033, s3=23.633,
             empty_step=30.333, slam=32.833, tease=34.933, cab=38.367, switch=41.433, smile_fails_05c=44.433,
             s3_end=47.933, end=49.333)
END = CLOCK["end"]; N = int(END * SR)

# ---- segments: (reel in, reel out, shift = reel - track) ----
S1 = CLOCK["bloom"] - 0.15          # 6.417: track 0.18 attack lands at 6.60 (seg 1a)
S1B = CLOCK["jump"] + 0.20 - 8.05   # 5.583: P2 (track 8.05) 0.2 s after the jump (seg 1b)
SPLICE0 = (13.28, 13.56)            # reel; seg1a = track 6.86-7.14, seg1b = track 7.70-7.98: both in P1's rest
S2 = CLOCK["smile_fails_05c"] + 1.52 - 51.25   # -5.297: upper Sa at 05c + 1.52; P6 (38.70) at 33.40 = slam + 0.57
SPLICE = (32.30, 33.10)             # reel; seg1b there = track 26.72-27.52 (rest), seg2 = track 37.60-38.40 (rest)

x, sr = sf.read(SRC); assert sr == SR and x.ndim == 1


def seg(shift):
    """the whole track placed on the reel clock with reel = track + shift"""
    out = np.zeros(N); i0 = int(round(shift * SR))
    a, b = max(0, -i0), min(len(x), N - i0)
    out[a + i0:b + i0] = x[a:b]
    return out


t = np.arange(N) / SR
g0 = np.clip((SPLICE0[1] - t) / (SPLICE0[1] - SPLICE0[0]), 0, 1)
g1 = np.clip((SPLICE[1] - t) / (SPLICE[1] - SPLICE[0]), 0, 1)
s1 = seg(S1) * np.sin(g0 * np.pi / 2) + seg(S1B) * np.cos(g0 * np.pi / 2)
raw = s1 * np.sin(g1 * np.pi / 2) + seg(S2) * np.cos(g1 * np.pi / 2)


def held_note(y, src, dur, seed, nfft=8192):
    """the note sounding in y[src] held for dur s: averaged magnitude spectrum, random phases, overlap-added"""
    a, b = int(src[0] * SR), int(src[1] * SR)
    hop = nfft // 4; win = np.hanning(nfft); rng = np.random.default_rng(seed)
    seg_ = y[a:b]
    mag = np.mean([np.abs(np.fft.rfft(seg_[i:i + nfft] * win)) for i in range(0, len(seg_) - nfft, hop // 2)], 0)
    n = int(dur * SR) + nfft; out = np.zeros(n)
    for i in range(0, n - nfft, hop):
        out[i:i + nfft] += np.fft.irfft(mag * np.exp(2j * np.pi * rng.random(len(mag))), nfft) * win
    out = out[nfft // 2:nfft // 2 + int(dur * SR)]
    return out * np.sqrt((seg_ ** 2).mean()) / np.sqrt((out ** 2).mean() + 1e-12)


# (name, source window reel, fade in start, full, fade out start, out end, dB vs source); all reel time
BRIDGES = [   # v1's bridges moved with their rests (track time + the new shift)
    ("bell dead: held Sa over P1's rest", (12.45, 13.20), 13.05, 13.30, 13.55, 13.85, -3.0),
    ("shoes: held ga", (16.40, 17.15), 16.95, 17.35, 18.45, 18.85, -3.0),          # track rest 11.6-13.0
    ("S3 opens: held ma", (20.58, 21.58), 22.18, 22.63, 24.83, 25.33, -3.0),       # track rest 16.85-19.2
    ("slam: held ma (splice)", (30.08, 31.08), 31.48, 31.93, 33.40, 33.90, -3.0),  # track rests 26.35 / 37.1
    ("tease: held ma", (34.00, 34.90), 35.10, 35.65, 38.50, 39.00, -3.0),          # track decay+rest 40.5-43.75
    ("switch line end: held komal re'", (41.65, 42.25), 42.10, 42.35, 42.65, 42.95, -3.0),  # track rest 47.65-47.95
    ("05c start: held Pa", (42.75, 43.70), 43.95, 44.30, 45.05, 45.55, -3.0),      # track rest 49.45-50.35
]
bridged = raw.copy(); blog = []
for k, (name, srcw, a0, a1, b0, b1, lvl) in enumerate(BRIDGES):
    h = held_note(raw, srcw, b1 - a0, 140 + k) * 10 ** (lvl / 20)
    tt = a0 + np.arange(len(h)) / SR
    g = np.sin(np.interp(tt, [a0, a1, b0, b1], [0, 1, 1, 0]) * np.pi / 2) ** 2
    i0 = int(a0 * SR); bridged[i0:i0 + len(h)] += h * g
    blog.append(dict(name=name, source=list(srcw), fade_in=[a0, a1], fade_out=[b0, b1], db_vs_source=lvl))


def rms_db(y, win, hop=None):
    hop = hop or win
    return np.array([10 * np.log10(np.mean(y[i:i + win] ** 2) + 1e-12) for i in range(0, len(y) - win + 1, hop)])


# ---- gentle leveler: pull 0.4 s level 60 % of the way to the phrase median, max +/-6 dB, smoothed over 1.2 s ----
w = int(0.4 * SR); hop = int(0.05 * SR)
lv = rms_db(bridged, w, hop); tc = (np.arange(len(lv)) * hop + w / 2) / SR
live = tc > CLOCK["bloom"] + 0.3
target = np.median(lv[live & (lv > -30)])
gdb = np.where(live, np.clip(0.6 * (target - lv), -6, 6), 0.0)
k = int(1.2 / 0.05); gdb = np.convolve(np.pad(gdb, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
lev = bridged * 10 ** (np.interp(t, tc, gdb) / 20)

# ---- the plan contour (dB vs the running bed; qsin ramps) ----
CONTOUR = [(0.0, -60), (CLOCK["bloom"], -40), (9.37, -6),      # from nothing in the bloom, warm and low under scene 2
           (15.80, -6), (18.40, -2),                             # rise 1: the small shoes
           (19.60, 0), (21.00, 0),                               # rise 2: the fade into the morning, the score alone
           (22.90, -6), (30.00, -6),                             # low under his rush and scene 3's lines
           (32.80, 0), (34.90, 0),                               # empty step > slam break: rise 3, P6 answers the slam
           (37.40, -6), (41.20, -6),                             # low under the tease and his laugh
           (44.00, 2), (47.93, 2),                               # swell: switch, wet smile, 05c (upper Sa at 45.95)
           (48.33, 1), (END, -30)]                               # the tail over the 1.0 s black


def contour(tt):
    out = np.empty_like(tt)
    for (ta, da), (tb, db_) in zip(CONTOUR[:-1], CONTOUR[1:]):
        m = (tt >= ta) & (tt <= tb)
        u = (tt[m] - ta) / max(tb - ta, 1e-9)
        out[m] = da + (db_ - da) * np.sin(u * np.pi / 2) ** 2   # qsin-shaped ramp in dB
    return out


cdb = contour(t)
y = lev * 10 ** (cdb / 20)

# ---- loudness: the 0 dB sections at about -21 LUFS short-term (absolute level set in the final mix) ----
def lufs(sig):
    p = D / "_tmp.wav"; sf.write(p, np.stack([sig, sig], 1), SR, subtype="FLOAT")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    p.unlink()
    tail = r[r.rfind("Summary:"):]
    I = float(tail.split("I:")[1].split("LUFS")[0]); tp = float(tail.split("Peak:")[1].split("dBFS")[0])
    return I, tp


ref = y[int(19.2 * SR):int(22.7 * SR)]   # v2: the rise 2 section
Iref, _ = lufs(ref)
y *= 10 ** ((-21.0 - Iref) / 20)
Iall, tp = lufs(y)
assert tp < -3, tp
st = np.stack([y, y], 1)
sf.write(D / "score_v2.wav", st, SR, subtype="PCM_24")

# ---- dip table: 1 s windows vs the centred 10 s running median, from 9.2 (after the fade in) to 52.7 ----
w1 = SR; l1 = rms_db(y, w1); c1 = np.arange(len(l1)) + 0.5
dips = []
for i, c in enumerate(c1):
    if c < 9.2 or c > 47.9:
        continue
    nb = l1[(c1 >= c - 5) & (c1 <= c + 5) & (c1 >= 9.2) & (c1 <= 47.9)]
    dips.append(dict(sec=f"{c - 0.5:.0f}-{c + 0.5:.0f}", rms_db=round(float(l1[i]), 1),
                     median10_db=round(float(np.median(nb)), 1), dip_db=round(float(np.median(nb) - l1[i]), 1),
                     contour_db=round(float(contour(np.array([c]))[0]), 1)))
worst = max(dips, key=lambda d: d["dip_db"])
# 0.25 s floor check: the quietest quarter second vs its 10 s median (catches short holes the 1 s table hides)
l4 = rms_db(y, SR // 4); c4 = (np.arange(len(l4)) + 0.5) / 4
holes = []
for i, c in enumerate(c4):
    if 9.2 <= c <= 47.9:
        nb = l1[(c1 >= c - 5) & (c1 <= c + 5) & (c1 >= 9.2) & (c1 <= 47.9)]
        holes.append((round(float(np.median(nb) - l4[i]), 1), round(float(c), 2)))
holes.sort(reverse=True)

json.dump(dict(track=dict(file=str(SRC), title="Bansuri sample E bass (raga Bhairav alap)", author="Prithoo",
                          source="https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg",
                          licence="public domain", sa="E4"),
               clock=CLOCK, segments=[dict(reel=[0, SPLICE0[1]], shift=S1), dict(reel=[SPLICE0[0], SPLICE[1]], shift=round(S1B, 3)),
                                      dict(reel=[SPLICE[0], END], shift=S2, track=[round(SPLICE[0] - S2, 2),
                                                                                    round(END - S2, 2)])],
               splice=[SPLICE0, SPLICE], bridges=blog, leveler=dict(target_db=round(float(target), 1), amount=0.6, max_db=6,
                                                          smooth_s=1.2),
               contour=CONTOUR, loudness=dict(integrated_lufs=Iall, true_peak_dbfs=tp, ref_0db_section_lufs=-21.0),
               worst_dip_1s=worst, worst_holes_025s=holes[:6], dip_table=dips),
          open(D / "score_v2.json", "w"), indent=1)
print("I", Iall, "TP", tp, "worst 1 s dip", worst, "worst 0.25 s holes", holes[:6])
for d in dips:
    print(d["sec"], d["rms_db"], d["median10_db"], d["dip_db"], d["contour_db"])
