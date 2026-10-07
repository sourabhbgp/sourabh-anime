# S5 music: the same bed S4 ends on (strings "Unraveling", Scott Buckley, CC BY 4.0; piano "Sad Trio", Kevin MacLeod,
# CC BY 4.0), each file continued at S4's end point (S4 file positions + S4_DUR below), S1's own
# gains, starting at S4's end level (-3 dB): no fade in, no step. Level moves only (no new cue), per layer EASE
# (sine-shaped between points): ducked under his whisper (a whisper vanishes against the bed), a little less under
# ChatGPT's answer, then a gentle lift of hope under the card montage, held through the close-up. No end fade (S7
# continues the bed). Writes video-p2/s5/music.wav at FINAL levels.
#   JOIN=1: no 10 ms end guard, writes music-join.wav (for the join script)
import os, re, subprocess, sys, wave, numpy as np
S4_DUR = 23.30   # S4 v5 render (699 frames, ffprobe 2026-10-07). The ONE place: change it after S4 re-renders
                 # (make_s5.py reads it too, for the clock grid). Was read from make_s4.py --dur.
W = "video-p2/s5"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 20.55
S2_DUR = float(re.search(r'DUR = "s2", ([0-9.]+)', open("video-p2/s2/make_s2.py").read()).group(1))
S3_DUR = float(subprocess.run(["python3", "video-p2/s3/make_s3.py", "--dur"], capture_output=True, text=True, check=True).stdout)
S1_DUR, TAIL_DB = 29.70, 5.0   # v12 S1 (2026-10-07, the hook rework; v11 43.10, v10 44.30, v9 53.20, v8 47.20, v7 49.20)
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]   # v12 (s1/music.py prints these): same end positions (49.95, 48.00), v11 gains (-11.1, +8.4 dB)
T = lambda sid: float(subprocess.run(["python3", "video-p2/s5/make_s5.py", "--start", sid], capture_output=True, text=True, check=True).stdout)
S5_LEAD = float(subprocess.run(["python3", "video-p2/s5/make_s5.py", "--lead"], capture_output=True, text=True, check=True).stdout)
GPT, END, MONT = S5_LEAD + 6.46, S5_LEAD + 14.07, T("cut")  # v2: ChatGPT from file 6.46, speech ends 14.07, the montage's first cut
WD, GD, LIFT = float(os.environ.get("WD", "-7.0")), float(os.environ.get("GD", "-5.0")), float(os.environ.get("LIFT", "4.0"))
EASE = {"unraveling.mp3": [(0.0, -3.0), (0.25, -3.0), (1.30, WD), (GPT, WD), (GPT + 0.6, GD), (END, GD), (MONT + 1.5, -3.0 + LIFT - 2.0), (DUR, -3.0 + LIFT - 2.0)],
        "sad-trio.mp3":   [(0.0, -3.0), (0.25, -3.0), (1.30, WD), (GPT, WD), (GPT + 0.6, GD), (END, GD), (MONT + 1.0, -3.0 + LIFT * 0.5), (MONT + 2.5, -3.0 + LIFT), (DUR, -3.0 + LIFT)]}   # v2: the lift eases up from the end of ChatGPT's line (15.37) into the montage, no step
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

n = int(round(DUR * SR)); out = np.zeros((n, 2)); t = np.arange(n) / SR; layers = {}
for f, off, t0, target, fin, fout in S1_LAYERS:
    seg = dec(f"{M}/{f}", off, S1_DUR - t0)
    fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
    fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
    g = 10 ** ((target - lufs(seg)) / 20) * 10 ** (TAIL_DB / 20)
    pos = off + (S1_DUR - t0) + S2_DUR + S3_DUR + S4_DUR
    cont = np.zeros((n, 2)); c = dec(f"{M}/{f}", pos, DUR)[:n]; cont[:len(c)] = c
    layer = cont * g * (10 ** (curve(EASE[f], t) / 20))[:, None]; layers[f] = layer; out += layer
    print(f"{f}: S1 gain {20*np.log10(g) - TAIL_DB:+.1f} dB + tail {TAIL_DB:+.0f} dB, from file {pos:.2f} s (S3 {S3_DUR:.2f}, S4 {S4_DUR:.2f})")
if not JOIN: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open(f"{W}/music-join.wav" if JOIN else f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS")
