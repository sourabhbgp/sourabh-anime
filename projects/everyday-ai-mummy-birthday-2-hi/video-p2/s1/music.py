# S1 music bed (Sourabh, 2026-10-05; the reel-wide mix reuses these settings). Writes video-p2/s1/music.wav at FINAL levels
# (it is added after the voice+foley loudness gain, before the limiter). Two layers, both CC BY 4.0 (credit in the caption):
#   strings: "Unraveling" by Scott Buckley, from 5 s into the file, scene 0.00, 2 s fade in, about -32 LUFS
#   piano:   "Sad Trio" by Kevin MacLeod, from 20 s into the file, at Mummy's lie line, 2 s fade in, about -29 LUFS
# Ducked 13 dB under any voice (envelope from voice.wav, 0.25 s hold), up 2 dB in the grey memory, 8 dB dips under the
# Part 2 whoosh-hit and buzz, the call-end tone and the pillow thump so they sit clearly above.
import subprocess, sys, wave, numpy as np
W = "video-p2/s1"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR, LEAD = float(sys.argv[1]), float(sys.argv[2])
import os; NOFADE = os.environ.get("NOFADE") == "1"   # NOFADE=1 writes music-join.wav (no end fade) for the S1 to S3 join
# file, file offset, scene start, scene end (None = to the end), LUFS, fade in, fade out, level envelope [(t, dB)], leveller
# v5 opening (OPENING-PLAN.md, no narrator): Sad Trio from 117.0 (the passage part 1 ended on, two note onsets) through
#   part 1's leveller (video-v9b/mix/music.sh LEV, 10 s pre-roll) at -20 LUFS (part 1 S6 as posted: -19.3), full level from
#   0 (0.15 s fade), HARD STOP at 2.97 (10 ms): the ring comes out of silence. No music under ring 1 (3.00 to 4.40).
#   Strings ("Unraveling", 5.0) creep in under the freeze from 4.45 (-36 rising to -30 by the unfreeze), dip about 8 dB at
#   the tap, then carry on (ducked) under Neha into the lie line, where Sad Trio (20.0) joins at -29 as before.
LEV = "acompressor=threshold=-44dB:ratio=5:attack=600:release=3000:makeup=8:knee=8,acompressor=threshold=-26dB:ratio=3:attack=1500:release=5000:knee=6"
LAYERS = [("sad-trio.mp3", 115.40, 0.00, 4.57, -20.0, 0.15, 0.01, None, LEV),   # v7: the same passage end (119.97), stops dead at 4.57 before the ring
          ("unraveling.mp3", 8.0, 5.25, None, -32.0, 1.5, 1.5, [(5.25, -6), (6.80, 0), (11.60, 2), (11.90, 4), (12.20, 6), (5.55 + LEAD, 6), (7.55 + LEAD, 0), (27.25 + LEAD, 0), (28.75 + LEAD, 5)], None),
          ("sad-trio.mp3", 21.6, 4.90 + LEAD, None, -29.0, 1.2, 1.5, [(4.90 + LEAD, 0), (27.25 + LEAD, 0), (28.75 + LEAD, 5)], None)]
DIPS = [(24.25 + LEAD, 24.95 + LEAD, -8.0), (25.85 + LEAD, 26.50 + LEAD, -14.0)]          # scene time: whoosh-hit + buzz + tap, call-end, pillow thump
MEMORY = (8.85 + LEAD, 11.95 + LEAD)

def dec(f, off, dur, af=None, pre=10.0):
    if af:   # leveller with a pre-roll so it has settled, then the pre-roll is trimmed off
        p = min(pre, off)
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(off - p), "-t", f"{dur + p:.3f}", "-i", f, "-af", af, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
        return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[int(p * SR):]
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(off), "-t", f"{dur:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)

def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    ln = [l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")]
    return float(ln[-1].split()[1])

n = int(round(DUR * SR)); out = np.zeros((n, 2))
for f, off, t0, t1, target, fin, fout, lenv, af in LAYERS:
    i0 = int(round(t0 * SR)); seg = dec(f"{M}/{f}", off, (t1 or DUR) - t0, af)[: n - i0]
    fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
    raw = seg.copy()
    fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
    g = 10 ** ((target - lufs(seg)) / 20)   # the gain is always measured on the faded segment (S2 and S3 recompute it the same way)
    seg = (raw if (NOFADE and t1 is None) else seg) * g   # NOFADE: the joined reel drops S1's end fade so S2 continues the bed level
    if lenv:
        tt = t0 + np.arange(len(seg)) / SR; seg *= (10 ** (np.interp(tt, [a for a, _ in lenv], [d for _, d in lenv]) / 20))[:, None]
    out[i0:i0 + len(seg)] += seg
    print(f"{f}@{off}: gain {20*np.log10(g):+.1f} dB -> {lufs(seg):.1f} LUFS")

# duck envelope (dB), 100 Hz control rate
with wave.open(f"{W}/voice.wav") as r:
    ch = r.getnchannels(); v = np.frombuffer(r.readframes(r.getnframes()), "<i2").astype(float).reshape(-1, ch).mean(1) / 32768
hop = SR // 100; k = len(v) // hop
db = 20 * np.log10(np.sqrt((v[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
act = db > -50
hold = 12; a2 = act.copy()   # v5: 0.12 s hold so short pauses in the call lift the bed (no near-silent window)
for i in np.where(act)[0]: a2[i:i + hold] = True
t = np.arange(len(a2)) / 100
tgt = np.where(a2, -13.0, 0.0)
tgt += np.where((t > MEMORY[0]) & (t < MEMORY[1]) & ~a2, 2.0, 0.0)
for a, b, d in DIPS: tgt = np.where((t > a) & (t < b), np.minimum(tgt, d), tgt)
env = np.zeros_like(tgt); e = 0.0
for i, x in enumerate(tgt):   # attack 80 ms going down, release 400 ms coming up
    c = 1 - np.exp(-1 / (100 * (0.08 if x < e else 0.25))); e += (x - e) * c; env[i] = e
gl = np.interp(np.arange(n) / SR, t, 10 ** (env / 20)); out *= gl[:, None]
with wave.open(f"{W}/music-join.wav" if NOFADE else f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS after ducking")
