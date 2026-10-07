# S1 music bed (Sourabh, 2026-10-05; the reel-wide mix reuses these settings). Writes video-p2/s1/music.wav at FINAL levels
# (it is added after the voice+foley loudness gain, before the limiter). Two layers, both CC BY 4.0 (credit in the caption):
#   strings: "Unraveling" by Scott Buckley, from 5 s into the file, scene 0.00, 2 s fade in, about -32 LUFS
#   piano:   "Sad Trio" by Kevin MacLeod, from 20 s into the file, at Mummy's lie line, 2 s fade in, about -29 LUFS
# Ducked 13 dB under any voice (envelope from voice.wav, 0.25 s hold), 8 dB dips under the
# Part 2 whoosh-hit and buzz, the call-end tone and the pillow thump so they sit clearly above.
# v8 (2026-10-06): the grey scold flashback is removed (no +2 dB memory lift) and the timeline after voice 9.40 is 2.00 s
# earlier (DUR 47.20); the layers still play their files straight through, so the bed is one continuous piece.
# v9 (2026-10-06 night): 6.00 s of silence inserted in the freeze (the cinematic PART 2 title + narrator): DUR 53.20, LEAD 21.90;
# no music from 4.57 (Sad Trio's hard stop) to the cut to her room at 12.80, where the strings fade back in.
import subprocess, sys, wave, numpy as np
W = "video-p2/s1"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
import json; TM = json.load(open(f"{W}/times.json"))   # v12: every time comes from make_s1.py (times.json)
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else TM["DUR"]
import os; NOFADE = os.environ.get("NOFADE") == "1"   # NOFADE=1 writes music-join.wav (no end fade) for the S1 to S3 join
# file, file offset, scene start, scene end (None = to the end), LUFS, fade in, fade out, level envelope [(t, dB)], leveller
# v12 HOOK REWORK (2026-10-07, DUR 29.70): NO music in the hook or the freeze (0 to BACK_AT: her face, the lie, him at her
# door, the split freeze, PART 2, the narrator). The bed starts after the title: the strings ("Unraveling") fade in softly
# from silence as we come back to her room (BACK_AT, 1.5 s), under Neha's "Pakka?"; the piano ("Sad Trio") joins on her
# "Arre, busy hoga..." shot (PIANO_AT, 1.2 s), where she covers for him again. +5 dB tail from the hall (M_AT), as v11.
# S2's continuation is kept EXACT: each layer's file offset is chosen so it reaches the same file position at S1's end
# (strings 49.95, piano 48.00), so S2 to S7 continue the bed unchanged (their music.py mirror these LAYERS for S1's gain).
OFF_B = TM["OFF_B"]; BACK = TM["BACK_AT"]
PIANO_AT = round(17.45 + OFF_B, 2)                              # 18.67: shot j ("Arre, busy hoga...")
K_AT, M_AT, CALLEND = round(25.25 + OFF_B, 2), round(26.25 + OFF_B, 2), round(24.30 + OFF_B, 2)   # the pillow, the hall end, the call-end tone
END_S, END_P = 49.95, 48.00                                    # file positions at S1's end (S2 starts there)
# The LUFS targets keep v11's ABSOLUTE layer gains (strings -11.1 dB, piano +8.4 dB): the shorter v12 segments measure
# louder/quieter, and -32/-29 would have moved the S2 to S5 continuation by -2.7/-0.2 dB. Same file region, same level as v11.
LAYERS = [("unraveling.mp3", round(END_S - (DUR - BACK), 3), BACK, None, -29.3, 1.5, 1.5, [(BACK, 0), (M_AT, 0), (M_AT + 1.5, 5)], None),
          ("sad-trio.mp3", round(END_P - (DUR - PIANO_AT), 3), PIANO_AT, None, -28.8, 1.2, 1.5, [(PIANO_AT, 0), (M_AT, 0), (M_AT + 1.5, 5)], None)]
DIPS = [(CALLEND - 0.05, CALLEND + 0.65, -8.0), (K_AT + 0.10, K_AT + 0.75, -14.0)]   # the call-end tone + smile drop, the pillow thump
print("S1_LAYERS for s2 to s5 music.py:", [(f, off, t0, tg, fi, fo) for f, off, t0, _, tg, fi, fo, _, _ in LAYERS])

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
for a, b, d in DIPS: tgt = np.where((t > a) & (t < b), np.minimum(tgt, d), tgt)
env = np.zeros_like(tgt); e = 0.0
for i, x in enumerate(tgt):   # attack 80 ms going down, release 400 ms coming up
    c = 1 - np.exp(-1 / (100 * (0.08 if x < e else 0.25))); e += (x - e) * c; env[i] = e
gl = np.interp(np.arange(n) / SR, t, 10 ** (env / 20)); out *= gl[:, None]
with wave.open(f"{W}/music-join.wav" if NOFADE else f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS after ducking")
