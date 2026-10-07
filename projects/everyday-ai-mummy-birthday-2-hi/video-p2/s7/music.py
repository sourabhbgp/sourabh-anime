# S7 music: the same bed S5 ends on (strings "Unraveling", Scott Buckley, CC BY 4.0; piano "Sad Trio", Kevin MacLeod,
# CC BY 4.0), each file continued at S5's end point (S5's file positions + S5's length), S1's own gains, starting at S5's
# END levels (piano +1 dB, strings -1 dB): no fade in, no step. Level moves only (no new cue), per layer EASE
# (sine-shaped between points), STORYBOARD-v4's music table (times below, scene time). No end fade (S8 continues
# the bed). Writes video-p2/s7/music.wav at FINAL levels.
#   JOIN=1: no 10 ms end guard, 5 ms of pre-roll before S7 0.00 (the join's crossfade), writes music-join.wav
#   The scene lengths are the constants below (S4, S5: set to the renders' real durations, so the join's S5 stem and
#   this continuation meet sample-exact; the join pads S5's stems to the render length).
import os, re, subprocess, sys, wave, numpy as np
# ---- the scene lengths before S7 (reel order S1 S2 S3 S4 S5). S4 and S5 are rebuilt in parallel: these are their PLANNED
# lengths; set each to its render's real duration (ffprobe) once rendered, so the bed continues sample-exact.
S1_DUR = 29.70        # v12 S1 (2026-10-07, the hook rework; v11 43.10, v10 44.30, v9 53.20, v8 47.20, v7 49.20)
S2_DUR = 11.90        # S2 v6 render
S3_DUR = 11.20
S4_DUR = 23.30        # S4 v5 render (699 frames, ffprobe 2026-10-07)
S5_DUR = 617 / 30     # S5 v2 render: 20.5667 (617 frames, ffprobe 2026-10-07; make_s5.py --dur says 20.55, stems padded to the render)
W = "video-p2/s7"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else float(subprocess.run(["python3", "video-p2/s7/make_s7.py", "--dur"], capture_output=True, text=True, check=True).stdout)
TAIL_DB = 5.0
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]   # v12 (s1/music.py prints these): same end positions (49.95, 48.00), v11 gains (-11.1, +8.4 dB)
OFF = -60.0
# v5 render (STORYBOARD-v4 music table, scene time): 0 to 30.60 as v3; OUT 30.60 to 31.60; no music under the step,
# the line, the take and her bright reply; THE HELD NOTE: the strings alone at about -40 dBFS RMS under the card front
# (in by 38.35, sine), CUT dead (10 ms) on the 39.35 cut with the clock: the silence is a stop; her piano back on the
# thumb with a 0.6 s sine fade in (41.55); easing up while she holds the card to her heart; THE ONE RISE 44.95 to 46.95
# (0.3 s before the palm cut), held under the hand-back and the grin; S8 continues from here.
TALK_P, TALK_S = float(os.environ.get("TALK_P", "-11.0")), float(os.environ.get("TALK_S", "-13.0"))
IN_P, READ_P, PALM_P, PALM_S = (float(os.environ.get(k, v)) for k, v in (("IN_P", "-5.0"), ("READ_P", "3.0"), ("PALM_P", "7.0"), ("PALM_S", "1.0")))
HOLD_S = float(os.environ.get("HOLD_S", "-17.0"))   # the held note (tuned on levels.py "card front": about -40 dBFS RMS)
EASE = {"sad-trio.mp3":   [(0.0, 1.0), (1.20, OFF), (9.30, OFF), (11.80, TALK_P), (24.54, TALK_P), (25.04, TALK_P + 1.5),
                           (25.64, TALK_P + 1.5), (26.14, TALK_P), (30.60, TALK_P), (31.60, OFF), (41.55, OFF),
                           (42.15, IN_P), (44.95, READ_P), (46.95, PALM_P), (DUR, PALM_P)],
        "unraveling.mp3": [(0.0, -1.0), (1.20, OFF), (9.30, OFF), (11.80, TALK_S), (30.60, TALK_S), (31.60, OFF),
                           (38.15, OFF), (38.35, HOLD_S), (39.34, HOLD_S), (39.35, OFF), (44.95, OFF), (46.95, PALM_S), (DUR, PALM_S)]}
JOIN = os.environ.get("JOIN") == "1"
PRE = 0.05   # decode 50 ms early and drop it: an mp3 seek starts with a few ms of ramp
XF = 0.005 if JOIN else 0.0   # JOIN: 5 ms of pre-roll (the bed BEFORE S7 0.00) for the S5/S7 equal-power crossfade in the join

def dec(f, off, dur):
    pre = min(PRE, off)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{off - pre:.4f}", "-t", f"{dur + pre:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[int(round(pre * SR)):]

def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    return float([l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1])

def curve(pts, t):
    """sine-shaped (smoothstep of a half cosine) between the points"""
    out = np.empty_like(t)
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
    pos = off + (S1_DUR - t0) + S2_DUR + S3_DUR + S4_DUR + S5_DUR
    cont = np.zeros((n, 2)); c = dec(f"{M}/{f}", pos - XF, DUR + XF)[:n]; cont[:len(c)] = c
    db = curve(EASE[f], t); gain = 10 ** (db / 20); gain[db <= OFF + 0.01] = 0.0     # "off" is truly silent
    out += cont * g * gain[:, None]
    print(f"{f}: S1 gain {20*np.log10(g) - TAIL_DB:+.1f} dB + tail {TAIL_DB:+.0f} dB, from file {pos:.2f} s (S5 {S5_DUR:.4f})")
if not JOIN: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open(f"{W}/music-join.wav" if JOIN else f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS")
