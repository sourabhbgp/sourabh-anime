# S9 v7 music = music_v6.py with SHIFT 11.10 (the FINAL card plan: the bed out over the quiet's first 1.00 s, then silence
# with the hall clock until the bright cue on her laugh).
# S9 v6 music (card section, PLAN option B): S8 v2's warm bed fades out (amplitude cosine) over the first 1.00 s (the quiet),
# true silence through the spoon, the mic, her 'ye kya?' and the AHEM; then v4's bright cue and narrator ducks + 2.90.
# S9 v4 music = music.py (v3) with the S8 -> S9 bed carried longer (EASE below); writes music-v4.wav / music-join-v4.wav.
# S9 music (STORYBOARD v3 MUSIC table, plus the S11 narrator close on the tail):
#  1. S7's bed carried on (strings "Unraveling", Scott Buckley; piano "Sad Trio", Kevin MacLeod; both CC BY 4.0), each file
#     continued at S7's end position (S1 positions + S2 + S3 + S4 + S5 + S7 lengths), S1's own gains, starting at S7's END
#     levels (PALM_P / PALM_S): no step. Held to 1.00, faded OUT 1.00 to 2.20 (sine). Silence 2.20 to 14.48 (the spoon,
#     the ahem, the a cappella song).
#  2. The BRIGHT CUE in on her first laugh burst at 14.48 (0.20 s fade-in from the cue's downbeat), ducked under her line
#     15.24 to 19.38, up to full for the ear pull, ducked under the narrator (S11 from NARR_AT, his measured windows) with
#     small rises in his two longer gaps, faded out over the last 1.5 s with the picture.
#     MUSIC = the cue (Sourabh picks: path + start offset of the downbeat). Default "Heartwarming" by Kevin MacLeod
#     (CC BY 4.0) from 2.10 s, its first full-band entry (onset 2.12; the 0.3 to 2.1 s before it is a soft lead-in).
#     MUSIC = None renders S9 with silence from 2.20 (voice and foley only).
# Writes video-p2/s9/music.wav at FINAL levels (the mix adds it after the voice/foley gain).
#   JOIN=1: no 10 ms end guard, 5 ms of pre-roll before S9 0.00 (the join's crossfade with S7), writes music-join.wav
import os, subprocess, sys, wave, numpy as np
# ---- the scene lengths before S9 (reel order S1 S2 S3 S4 S5 S7; S6 and S8 do not exist): the RENDERS' real durations
S1_DUR = 29.70        # v12 S1 (2026-10-07, the hook rework; v11 43.10)
S2_DUR = 11.90        # S2 v6
S3_DUR = float(subprocess.run(["python3", "video-p2/s3/make_s3.py", "--dur"], capture_output=True, text=True, check=True).stdout)   # S3 v7 15.40 (v6 11.20); read live so S9 stays on the chain bed.py builds
S4_DUR = 23.30        # S4 v5 (699 frames)
S5_DUR = 617 / 30     # S5 v2 (617 frames)
S7_DUR = 1544 / 30    # S7 v5 (1544 frames, 51.4667)
MUSIC = ("../everyday-ai-mummy-birthday-hi/media/music/src/Heartwarming.mp3", 2.10)   # Sourabh picks: (path, downbeat s)
W = "video-p2/s9"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else float(subprocess.run(["python3", "video-p2/s9/make_s9v7.py", "--dur"], capture_output=True, text=True, check=True).stdout)
NARR_AT = float(subprocess.run(["python3", "video-p2/s9/make_s9v7.py", "--narr"], capture_output=True, text=True, check=True).stdout)
TAIL_DB = 5.0
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]   # v12 (s1/music.py prints these; as s7/music.py)
OFF = -60.0
PALM_P, PALM_S = (float(os.environ.get(k, v)) for k, v in (("PALM_P", "7.0"), ("PALM_S", "1.0")))   # S7's end levels
# v4 (2026-10-07, review: about 1 s of dead air after the sweets): the warm bed carries under her eyes filling and his
# panic and the spoon, then a SHORT sine fade 2.25 to 2.62 and about 0.3 s of deliberate silence before the throat clear (2.90)
def afade(t0, t1, lev, out=True, n=12):
    pts = []
    for k in range(n + 1):
        u = k / n; a = np.cos(np.pi / 2 * u) if out else np.sin(np.pi / 2 * u)
        pts.append((t0 + (t1 - t0) * u, max(OFF, lev + 20 * np.log10(max(a, 1e-6)))))
    return pts
# review v3 (b): the fade is shaped in AMPLITUDE (a cosine from full to zero over 2.15 to 2.60), not in dB (a dB-sine
# drops most of the level in its last tenth and read as a 0.3 s cut); then about 0.3 s of silence before the throat clear
sys.path.insert(0, "video-p2/s6s8"); import bed as _bed
# (creator, 2026-10-08) the end of S8 v2's 3.50 s equal-power fade (it starts at S8 4.53 = S9 -1.47): silence by S9 2.03
_F0 = float(subprocess.run(["python3", "video-p2/s8/make_s8v2.py", "--fade"], capture_output=True, text=True, check=True).stdout) - _bed.S8_DUR   # (v2 -1.47; tight -1.07)
EASE = {"sad-trio.mp3":   _bed.eqp(_F0, 3.50, PALM_P, 0.0, _F0 + 3.50) + [(DUR, OFF)],
        "unraveling.mp3": _bed.eqp(_F0, 3.50, PALM_S, 0.0, _F0 + 3.50) + [(DUR, OFF)]}
# the bright cue: FULL = its loudness at full level (LUFS, final mix); ducks in dB under it
FULL, DUCK_HER, DUCK_NARR, GAP_RISE = (float(os.environ.get(k, v)) for k, v in (("FULL", "-22.0"), ("DUCK_HER", "-8.0"), ("DUCK_NARR", "-9.0"), ("GAP_RISE", "4.0")))
SHIFT = float(subprocess.run(["python3", "video-p2/s9/make_s9v7.py", "--lead"], capture_output=True, text=True, check=True).stdout) - 2.90   # v7: the song 11.10 s later (make_s9v7.py; trim 2026-10-08: 9.10, read from its LEAD)
B_IN = 14.48 + SHIFT
N = lambda t: NARR_AT + t        # S11 file time -> scene time (windows: soft laugh 0.02 to 1.12, words 1.28 to 3.46, 4.06 to 4.78, 5.20 to 7.78, 8.26 to 9.28)
BRIGHT = _bed.eqp(B_IN, 1.50, DUCK_HER, B_IN, B_IN + 1.50, out=False) + [   # (creator) an equal-power rise over 1.50 s from her laugh, straight to the level under her line (no burst)
          (19.38 + SHIFT, DUCK_HER), (NARR_AT, -3.0),
          (N(0.30), -4.0), (N(1.20), DUCK_NARR),
          (N(3.46), DUCK_NARR), (N(3.66), DUCK_NARR + GAP_RISE), (N(3.86), DUCK_NARR + GAP_RISE), (N(4.06), DUCK_NARR),
          (N(7.78), DUCK_NARR), (N(7.95), DUCK_NARR + GAP_RISE), (N(8.10), DUCK_NARR + GAP_RISE), (N(8.26), DUCK_NARR),
          (DUR - 1.50, DUCK_NARR), (DUR, OFF)]
JOIN = os.environ.get("JOIN") == "1"
PRE = 0.05
XF = 0.005 if JOIN else 0.0

def dec(f, off, dur):
    pre = min(PRE, off)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{off - pre:.4f}", "-t", f"{dur + pre:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[int(round(pre * SR)):]

def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    return float([l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1])

def curve(pts, t):
    out = np.full_like(t, pts[0][1])
    for (a, da), (b, db) in zip(pts[:-1], pts[1:]):
        m = (t >= a) & (t <= b)
        u = (t[m] - a) / max(b - a, 1e-9); out[m] = da + (db - da) * (1 - np.cos(np.pi * u)) / 2
    return out

nx = int(round(XF * SR)); n = int(round(DUR * SR)) + nx; out = np.zeros((n, 2)); t = np.maximum(np.arange(n) / SR - XF, 0.0)
for f, off, t0, target, fin, fout in S1_LAYERS:
    seg = dec(f"{M}/{f}", off, S1_DUR - t0)
    fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
    fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
    g = 10 ** ((target - lufs(seg)) / 20) * 10 ** (TAIL_DB / 20)
    sys.path.insert(0, 'video-p2/s6s8'); import bed   # v6: the chain's own positions (bed.py, pinned S4/S5): S8 v2's start + its length
    pos = bed.start_pos('s8', f) + bed.S8_DUR
    cont = np.zeros((n, 2)); c = dec(f"{M}/{f}", pos - XF, min(DUR, 3.0) + XF)[:n]; cont[:len(c)] = c
    db = curve(EASE[f], t); gain = 10 ** (db / 20); gain[db <= OFF + 0.01] = 0.0
    out += cont * g * gain[:, None]
    print(f"{f}: S1 gain {20*np.log10(g) - TAIL_DB:+.1f} dB + tail {TAIL_DB:+.0f} dB, from file {pos:.2f} s (S7 {S7_DUR:.4f})")
if MUSIC:
    path, off = MUSIC; L = DUR - B_IN
    seg = dec(path, off, L)
    ref = dec(path, off, min(L, 12.0)); g = 10 ** ((FULL - lufs(ref)) / 20)       # FULL = the cue's own first 12 s at 0 dB
    i0 = int(round((B_IN + XF) * SR)); m = min(len(seg), n - i0)
    db = curve(BRIGHT, t[i0:i0 + m]); gain = 10 ** (db / 20); gain[db <= OFF + 0.01] = 0.0
    out[i0:i0 + m] += seg[:m] * g * gain[:, None]
    print(f"bright cue {path.split('/')[-1]} from {off:.2f} s at {B_IN:.2f}: {20*np.log10(g):+.1f} dB (full {FULL} LUFS), ducks her {DUCK_HER}, narrator {DUCK_NARR}")
else: print("MUSIC = None: silence from 2.20")
if not JOIN: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open(f"{W}/music-join-v7.wav" if JOIN else f"{W}/music-v7.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS")
