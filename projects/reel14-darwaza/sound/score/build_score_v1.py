"""Reel 14 Darwaza: score v1 (music only, no ducking), SCORE-PREP-BRIEF.md, against EMOTION-PACING.md section 4/5.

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
CLOCK = dict(bloom=6.40, s2=7.43, bell_dead=13.03, jump=14.33, shoes=16.53, timejump=19.53, s3=23.53,
             empty_step=30.73, slam=33.23, tease=35.43, cab=38.43, switch=41.73, smile_fails_05c=44.73,
             s3_end=48.23, end=54.23)
END = CLOCK["end"]; N = int(END * SR)

# ---- segments: (reel in, reel out, shift = reel - track) ----
S1 = CLOCK["bloom"] - 0.15          # 6.25: track 0.18 attack lands at 6.43
S2 = -5.00                          # P6 onset (38.70) at 33.70 = slam + 0.47; upper Sa (51.25) at 46.25 = 05c + 1.52
SPLICE = (32.60, 33.40)             # reel; seg1 there = track 26.35-27.15 (rest), seg2 = track 37.60-38.40 (rest)

x, sr = sf.read(SRC); assert sr == SR and x.ndim == 1


def seg(shift):
    """the whole track placed on the reel clock with reel = track + shift"""
    out = np.zeros(N); i0 = int(round(shift * SR))
    a, b = max(0, -i0), min(len(x), N - i0)
    out[a + i0:b + i0] = x[a:b]
    return out


t = np.arange(N) / SR
g1 = np.clip((SPLICE[1] - t) / (SPLICE[1] - SPLICE[0]), 0, 1)
raw = seg(S1) * np.sin(g1 * np.pi / 2) + seg(S2) * np.cos(g1 * np.pi / 2)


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
BRIDGES = [
    ("bell dead: held Sa", (12.00, 12.85), 12.60, 13.10, 14.30, 14.80, -3.0),       # track rest 6.85-8.0
    ("shoes: held ga", (16.85, 17.65), 17.45, 17.90, 19.25, 19.75, -3.0),           # track rest 11.6-13.0
    ("S3 opens: held ma", (21.25, 22.25), 22.85, 23.30, 25.50, 26.00, -3.0),        # track rest 16.85-19.2
    ("slam: held ma (splice)", (30.75, 31.75), 32.15, 32.60, 33.70, 34.20, -3.0),   # track rests 26.35 / 37.1
    ("tease: held ma", (34.30, 35.20), 35.40, 35.95, 38.80, 39.30, -3.0),           # track decay+rest 40.5-43.75
    ("switch line end: held komal re'", (41.95, 42.55), 42.40, 42.65, 42.95, 43.25, -3.0),  # track rest 47.65-47.95
    ("05c start: held Pa", (43.05, 44.00), 44.25, 44.60, 45.35, 45.85, -3.0),       # track rest 49.45-50.35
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
CONTOUR = [(0.0, -60), (CLOCK["bloom"], -40), (9.20, -6),        # from nothing in the bloom, warm and low under scene 2
           (16.30, -6), (19.00, -2),                             # rise 1: the small shoes
           (21.50, 0), (23.00, 0),                               # rise 2: the time jump, the theme alone
           (25.80, -6), (30.40, -6),                             # low under scene 3's lines (ducking comes later)
           (33.20, 0), (35.20, 0),                               # empty step > slam break: rise 3, P6 answers the slam
           (37.80, -6), (41.50, -6),                             # low under the tease and his laugh
           (44.30, 2), (48.50, 2),                               # swell: switch, wet smile, 05c (upper Sa at 46.25)
           (51.20, 0), (52.70, 0), (END, -30)]                   # on into scene 4's sky; listening end only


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


ref = y[int(19.5 * SR):int(23.0 * SR)]
Iref, _ = lufs(ref)
y *= 10 ** ((-21.0 - Iref) / 20)
Iall, tp = lufs(y)
assert tp < -3, tp
st = np.stack([y, y], 1)
sf.write(D / "score_v1.wav", st, SR, subtype="PCM_24")

# ---- dip table: 1 s windows vs the centred 10 s running median, from 9.2 (after the fade in) to 52.7 ----
w1 = SR; l1 = rms_db(y, w1); c1 = np.arange(len(l1)) + 0.5
dips = []
for i, c in enumerate(c1):
    if c < 9.2 or c > 52.7:
        continue
    nb = l1[(c1 >= c - 5) & (c1 <= c + 5) & (c1 >= 9.2) & (c1 <= 52.7)]
    dips.append(dict(sec=f"{c - 0.5:.0f}-{c + 0.5:.0f}", rms_db=round(float(l1[i]), 1),
                     median10_db=round(float(np.median(nb)), 1), dip_db=round(float(np.median(nb) - l1[i]), 1),
                     contour_db=round(float(contour(np.array([c]))[0]), 1)))
worst = max(dips, key=lambda d: d["dip_db"])
# 0.25 s floor check: the quietest quarter second vs its 10 s median (catches short holes the 1 s table hides)
l4 = rms_db(y, SR // 4); c4 = (np.arange(len(l4)) + 0.5) / 4
holes = []
for i, c in enumerate(c4):
    if 9.2 <= c <= 52.7:
        nb = l1[(c1 >= c - 5) & (c1 <= c + 5) & (c1 >= 9.2) & (c1 <= 52.7)]
        holes.append((round(float(np.median(nb) - l4[i]), 1), round(float(c), 2)))
holes.sort(reverse=True)

json.dump(dict(track=dict(file=str(SRC), title="Bansuri sample E bass (raga Bhairav alap)", author="Prithoo",
                          source="https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg",
                          licence="public domain", sa="E4"),
               clock=CLOCK, segments=[dict(reel=[0, SPLICE[1]], shift=S1, track=[0, round(SPLICE[1] - S1, 2)]),
                                      dict(reel=[SPLICE[0], END], shift=S2, track=[round(SPLICE[0] - S2, 2),
                                                                                    round(END - S2, 2)])],
               splice=SPLICE, bridges=blog, leveler=dict(target_db=round(float(target), 1), amount=0.6, max_db=6,
                                                          smooth_s=1.2),
               contour=CONTOUR, loudness=dict(integrated_lufs=Iall, true_peak_dbfs=tp, ref_0db_section_lufs=-21.0),
               worst_dip_1s=worst, worst_holes_025s=holes[:6], dip_table=dips),
          open(D / "score_v1.json", "w"), indent=1)
print("I", Iall, "TP", tp, "worst 1 s dip", worst, "worst 0.25 s holes", holes[:6])
for d in dips:
    print(d["sec"], d["rms_db"], d["median10_db"], d["dip_db"], d["contour_db"])
