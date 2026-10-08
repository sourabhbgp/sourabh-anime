# S2 v7 music (STORY v7): S1 v13 ends in SILENCE (the clang stops the hook's music; title and narrator are dry), so the
# bed ENTERS here with a 2.0 s sine fade in, then sits 3 dB low as v6. The file positions are v6's plus CUT (1.40, the cut
# walk-in), so S2 v7 ENDS exactly where S3's music.py continues (S3 reads S2_DUR 11.90 from make_s2.py: unchanged).
# S1_DUR 29.70 below is now only the bed's position offset constant (S1 v12), kept so every later scene lines up.
# Writes music-v7.wav (JOIN=1: music-join-v7.wav). Was: S1's bed carried on unbroken (Sourabh, 2026-10-05: one continuous feel under the silent S2, low).
# Writes video-p2/s2/music.wav at FINAL levels (added after the foley gain, before the limiter, as S1).
# S1 (video-p2/s1/music.py) ends at 29.70 (v12; v11 43.10, v10 44.30, v9 53.20) with two layers at their tail level (+5 dB, unducked: no voice there):
#   strings "Unraveling" (Scott Buckley, CC BY 4.0): file 35.62 + (29.70 - 15.37) = 49.95 s at S2 0.00 (v12)
#   piano  "Sad Trio" (Kevin MacLeod, CC BY 4.0):    file 36.99 + (29.70 - 18.69) = 48.00 s at S2 0.00 (v12)
# The gains are S1's own (its segment LUFS gain recomputed exactly as S1 does), not a re-normalised 7.6 s slice.
# NOTE for the join: S1's music.py fades both layers out over its last 1.5 s (fout); the reel-wide mix must drop that
# fade or S2 enters on a level step. S2 has no fade in and only a 10 ms guard at its end (S3 continues the bed).
import subprocess, sys, wave, numpy as np
import sys as _s; _s.path.insert(0, "video-p2"); import bedpos   # PINNED positions (bedpos.py)
W = "video-p2/s2"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 10.50
CUT = 1.40
S1_DUR, TAIL_DB = 29.70, 5.0   # v12 S1 (2026-10-07, the hook rework; v11 43.10, v10 44.30, v9 53.20, v8 47.20, v7 49.20)
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]   # v12 (s1/music.py prints these): same end positions (49.95, 48.00), v11 gains (-11.1, +8.4 dB)
EASE = [(0.0, -60.0), (2.0, -3.0), (DUR, -3.0)]   # v7: fade in from silence (sine-shaped below), then v6's low level   # level change across S2 (dB): the join level, then 3 dB lower ("low") so the step, click and fan stay clear

import os; JOIN = os.environ.get("JOIN") == "1"   # JOIN=1 (join_s1_s3.sh): no 10 ms end guard, writes music-join.wav
PRE = 0.05   # decode 50 ms early and drop it: an mp3 seek starts with a few ms of ramp (a dip at every join, found 2026-10-06)

def dec(f, off, dur):
    pre = min(PRE, off)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{off - pre:.4f}", "-t", f"{dur + pre:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[int(round(pre * SR)):]

def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    return float([l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1])

n = int(round(DUR * SR)); out = np.zeros((n, 2))
for f, off, t0, target, fin, fout in S1_LAYERS:
    seg = dec(f"{M}/{f}", off, S1_DUR - t0)                      # S1's segment, S1's fades: S1's gain
    fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
    fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
    g = 10 ** ((target - lufs(seg)) / 20) * 10 ** (TAIL_DB / 20)
    cont = dec(f"{M}/{f}", bedpos.s2_start(f), DUR)[:n]   # pinned: ends where S3 starts (bedpos.py)
    out[:len(cont)] += cont * g
    print(f"{f}: S1 gain {20*np.log10(g) - TAIL_DB:+.1f} dB + tail {TAIL_DB:+.0f} dB, from file {off + S1_DUR - t0 + CUT:.2f} s")
_t = np.arange(n) / SR; _u = np.clip(_t / 2.0, 0, 1); _fade = np.sin(np.pi / 2 * _u) ** 2   # sine fade in, 0 to 2.0 s
out *= (_fade * 10 ** (-3.0 / 20))[:, None]          # EASE above, as code: silence -> -3 dB, sine
# v5: ducked under his inner voice (voice.wav, made by mix.sh) as S1 ducks under speech: 13 dB, 0.12 s hold,
# attack 80 ms down, release 250 ms up, so the bed rises in the gaps and after the last word
try:
    with wave.open(f"{W}/voice-v8.wav" if os.path.exists(f"{W}/voice-v8.wav") else f"{W}/voice-v7.wav") as r:   # (2026-10-08) the voice S2 v8 really plays (v8 tight moved it -1.70; v8d = v7 timing)
        ch = r.getnchannels(); v = np.frombuffer(r.readframes(r.getnframes()), "<i2").astype(float).reshape(-1, ch).mean(1) / 32768
except FileNotFoundError:
    v = np.zeros(n)
hop = SR // 100; kk = len(v) // hop
vdb = 20 * np.log10(np.sqrt((v[:kk * hop].reshape(kk, hop) ** 2).mean(1)) + 1e-9)
act = vdb > -50; a2 = act.copy()
for i in np.where(act)[0]: a2[i:i + 12] = True
tgt = np.where(a2, -13.0, 0.0); env = np.zeros_like(tgt); e = 0.0
for i, x in enumerate(tgt):
    c = 1 - np.exp(-1 / (100 * (0.08 if x < e else 0.25))); e += (x - e) * c; env[i] = e
out *= np.interp(np.arange(n) / SR, np.arange(len(env)) / 100, 10 ** (env / 20), right=1.0)[:, None]
if not JOIN: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open(f"{W}/music-join-v7.wav" if JOIN else f"{W}/music-v7.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS")
