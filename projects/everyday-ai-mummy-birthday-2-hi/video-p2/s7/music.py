# S7 music: the same bed S5 ends on (strings "Unraveling", Scott Buckley, CC BY 4.0; piano "Sad Trio", Kevin MacLeod,
# CC BY 4.0), each file continued at S5's end point (S5's file positions + S5's length), S1's own gains, starting at S5's
# END levels (piano +1 dB, strings -1 dB): no fade in, no step. Level moves only (no new cue), per layer EASE
# (sine-shaped between points), the STORYBOARD's music table: the card's warmth gives way to the clock, the knock and her
# side felt not heard, the bed low under the talk, OUT under his hesitation breath (26.40 to 27.40) so "Happy
# birthday... Mummy" lands on the hall's quiet, no music 27.40 to 38.90 (the card, the recognition, the thumb), her piano
# back almost inaudible on the inside (38.90), easing up while she reads, the ONE rise of the scene on the palm
# (44.60 to 46.60), held for S8. No end fade (S8 continues the bed). Writes video-p2/s7/music.wav at FINAL levels.
#   JOIN=1: no 10 ms end guard, writes music-join.wav (for the join script)
#   S5's length: the S5 render's real duration (21.1333 s, 634 frames) when it exists, so the join's S5 stem and this
#   continuation meet sample-exact (the join pads S5's stems to the render length); else make_s5.py --dur.
import os, re, subprocess, sys, wave, numpy as np
W = "video-p2/s7"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else float(subprocess.run(["python3", "video-p2/s7/make_s7.py", "--dur"], capture_output=True, text=True, check=True).stdout)
S2_DUR = float(re.search(r'DUR = "s2", ([0-9.]+)', open("video-p2/s2/make_s2.py").read()).group(1))
S3_DUR = float(subprocess.run(["python3", "video-p2/s3/make_s3.py", "--dur"], capture_output=True, text=True, check=True).stdout)
S4_DUR = float(subprocess.run(["python3", "video-p2/s4/make_s4.py", "--dur"], capture_output=True, text=True, check=True).stdout)
S5_RENDER = "video-p2/s5/render/s5-v1.mp4"
S5_DUR = (float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", S5_RENDER], capture_output=True, text=True, check=True).stdout)
          if os.path.exists(S5_RENDER) else float(subprocess.run(["python3", "video-p2/s5/make_s5.py", "--dur"], capture_output=True, text=True, check=True).stdout))
S1_DUR, LEAD, TAIL_DB = 49.20, 15.90, 5.0
S1_LAYERS = [("unraveling.mp3", 8.0, 5.25, -32.0, 1.5, 1.5), ("sad-trio.mp3", 21.6, 4.90 + LEAD, -29.0, 1.2, 1.5)]
OFF = -60.0
# v2 (review 1, Sourabh 2026-10-06): the bed fades fully OUT by the end of the clock shot (1.20): no music under the knock
# or her side. It comes back very low only once her face is on screen (0.4 s after the cut to her, over 2.5 s, under her first line), sits
# low under the talk, OUT under his hesitation breath, out through the card and the one 1.5 s silence, then her piano
# returns at the inside shot at about -30 dB RMS (in the joined mix), easing up while she reads, and the palm rise to about
# -20 dB. Times are v1 storyboard times mapped by make_s7.py's X() (the knock lengthened the opening by SH).
XMAP = __import__("json").loads(subprocess.run(["python3", "video-p2/s7/make_s7.py", "--xmap"], capture_output=True, text=True, check=True).stdout)
X = lambda t: t + max([0.0] + [k for a, k in XMAP if t >= a - 1e-9])   # v1 -> v2 (the knock, his side waiting, the door)
TALK_P, TALK_S = float(os.environ.get("TALK_P", "-11.0")), float(os.environ.get("TALK_S", "-13.0"))
IN_P, READ_P, PALM_P, PALM_S = (float(os.environ.get(k, v)) for k, v in (("IN_P", "-5.0"), ("READ_P", "3.0"), ("PALM_P", "7.0"), ("PALM_S", "1.0")))
EASE = {"sad-trio.mp3":   [(0.0, 1.0), (1.20, OFF), (X(4.95), OFF), (X(7.45), TALK_P), (X(20.19), TALK_P), (X(20.69), TALK_P + 1.5),
                           (X(21.29), TALK_P + 1.5), (X(21.79), TALK_P), (X(26.40), TALK_P), (X(27.40), OFF), (X(38.90), OFF),
                           (X(39.40), IN_P), (X(41.80), IN_P), (X(44.60), READ_P), (X(46.60), PALM_P), (DUR, PALM_P)],
        "unraveling.mp3": [(0.0, -1.0), (1.20, OFF), (X(4.95), OFF), (X(7.45), TALK_S), (X(26.40), TALK_S), (X(27.40), OFF),
                           (X(44.60), OFF), (X(46.60), PALM_S), (DUR, PALM_S)]}
JOIN = os.environ.get("JOIN") == "1"
PRE = 0.05   # decode 50 ms early and drop it: an mp3 seek starts with a few ms of ramp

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

n = int(round(DUR * SR)); out = np.zeros((n, 2)); t = np.arange(n) / SR
for f, off, t0, target, fin, fout in S1_LAYERS:
    seg = dec(f"{M}/{f}", off, S1_DUR - t0)
    fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
    fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
    g = 10 ** ((target - lufs(seg)) / 20) * 10 ** (TAIL_DB / 20)
    pos = off + (S1_DUR - t0) + S2_DUR + S3_DUR + S4_DUR + S5_DUR
    cont = np.zeros((n, 2)); c = dec(f"{M}/{f}", pos, DUR)[:n]; cont[:len(c)] = c
    db = curve(EASE[f], t); gain = 10 ** (db / 20); gain[db <= OFF + 0.01] = 0.0     # "off" is truly silent
    out += cont * g * gain[:, None]
    print(f"{f}: S1 gain {20*np.log10(g) - TAIL_DB:+.1f} dB + tail {TAIL_DB:+.0f} dB, from file {pos:.2f} s (S5 {S5_DUR:.4f})")
if not JOIN: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open(f"{W}/music-join.wav" if JOIN else f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS")
