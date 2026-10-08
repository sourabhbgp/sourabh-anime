# S4 music: the same bed S3 ends on (strings "Unraveling", Scott Buckley, CC BY 4.0; piano "Sad Trio", Kevin MacLeod,
# CC BY 4.0), each file continued at S3's end point (S3's file positions + S3's DUR, from make_s3.py --dur), S1's own
# gains, starting at S3's end level (-3 dB): no fade in, no step. Per layer EASE (sine-shaped between points): the
# piano rises gently on the photo (script: "soft piano rises"), holds through the card and his face, and both layers
# ease back to -3 dB as the idea arrives (S5 starts at this level). Writes video-p2/s4/music.wav at FINAL levels.
#   JOIN=1: no 10 ms end guard, writes music-join.wav (for the join script)
import os, re, subprocess, sys, wave, numpy as np
import sys as _s; _s.path.insert(0, "video-p2"); import bedpos   # PINNED positions (bedpos.py)
W = "video-p2/s4"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 23.30
S2_DUR = float(re.search(r'DUR = "s2", ([0-9.]+)', open("video-p2/s2/make_s2.py").read()).group(1))
S3_DUR = float(subprocess.run(["python3", "video-p2/s3/make_s3.py", "--dur"], capture_output=True, text=True, check=True).stdout)
S1_DUR, TAIL_DB = 29.70, 5.0   # v12 S1 (2026-10-07, the hook rework; v11 43.10, v10 44.30, v9 53.20, v8 47.20, v7 49.20)
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]   # v12 (s1/music.py prints these): same end positions (49.95, 48.00), v11 gains (-11.1, +8.4 dB)
# v5 (STORYBOARD-v5 music table), every point from make_s4.py --times: the piano rises on the photo (shot 3) and the
# memory rides the same bed; back to now the bed steps down under his inner voice (a thought sits on top, as S2); it
# lifts on the hold on his face after the voice, then steps back to -3 dB for the decision (S5 starts at this level)
TM = __import__("json").loads(subprocess.run(["python3", "video-p2/s4/make_s4.py", "--times"], capture_output=True, text=True, check=True).stdout)
ST = TM["start"]; RISE = float(os.environ.get("RISE", ST["p"])); NOW = ST.get("pq", ST["bk"]);   # (S4 v6 held: no pq, back to now on the bk cut)
VEND = TM["voice_end"]; IDEA = ST["i"]; PHN = ST.get("ph", round(IDEA + 0.80, 2))   # (version five: no ph: back to -3 dB by mid-idea)
EASE = {"unraveling.mp3": [(0.0, -3.0), (RISE, -3.0), (RISE + 2.0, -1.0), (NOW, -1.0), (NOW + 1.0, -4.0), (VEND, -4.0), (IDEA, -1.0), (PHN, -3.0), (DUR, -3.0)],
        "sad-trio.mp3":   [(0.0, -3.0), (RISE, -3.0), (RISE + 2.0, 1.0), (NOW, 1.0), (NOW + 1.0, -2.0), (VEND, -2.0), (IDEA, 1.0), (PHN, -3.0), (DUR, -3.0)]}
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
    pos = bedpos.p4(f)   # PINNED (bedpos.py): the positions S4 v5 was approved on, whatever S2/S3 lengths are
    cont = np.zeros((n, 2)); c = dec(f"{M}/{f}", pos, DUR)[:n]; cont[:len(c)] = c
    layer = cont * g * (10 ** (curve(EASE[f], t) / 20))[:, None]; layers[f] = layer; out += layer
    print(f"{f}: S1 gain {20*np.log10(g) - TAIL_DB:+.1f} dB + tail {TAIL_DB:+.0f} dB, from file {pos:.2f} s (S3 {S3_DUR:.2f})")
p = layers["sad-trio.mp3"].mean(1)
print("piano RMS dBFS, 0.25 s bins from", RISE - 0.5, ":", " ".join(f"{20*np.log10(np.sqrt(np.mean(p[int(a*SR):int((a+.25)*SR)]**2))+1e-9):.0f}" for a in np.arange(RISE - 0.5, RISE + 2.0, 0.25)))
if not JOIN: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open(f"{W}/music-join.wav" if JOIN else f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS")
