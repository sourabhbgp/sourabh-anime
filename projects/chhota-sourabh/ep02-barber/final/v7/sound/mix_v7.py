#!/usr/bin/env python3
"""Ep 02 v7 sound (BASELINE-BRIEF.md). One command builds:

  out/final-v7-nomusic-clean.mp4   picture + scissors and brush sounds only (the Edits base: no song, no bed)
  out/preview-sarjo-v7.mp4         PRIVATE preview: the same sounds + "Sar Jo Tera Chakraye" from frame 0

Run (from ep02-barber/):  ../../../.venv-voice/bin/python final/v7/sound/mix_v7.py
Timing: final/timing-v7.json (build_v7.py). Sounds: ONLY scissors and brush. Opening: the two close ear snips (v6's sound:
blade slide into a dry click, v6 levels). Later: v6's 03W/03c/cold soft snips, the pickup grip, the 3 strokes, the set-down
knock + bounce (v4 sources and levels). No bed, no ticks, no breath, no pff, no zero beat.
Song: ONE contiguous stretch of sarjo.wav, no internal edit: source = reel t + S, S = 64.86 ("aaja" onset) - P, so "aaja"
lands on the pickup cut as in v4/v6 and every later line lands on the same picture as v6. With P = 6.70 s, S = 58.16:
frame 0 sits on beat 3 of mukhda 1's fill bar (bar line 56.63), snip 1 on beat 4 (58.60), snip 2 on the "Sar" downbeat
(59.26). Soft 0.6 s qsin fade-in from frame 0; qsin fade over the held last "ghabraaye" (from its start, 72.09) to 0.25 s
before the end; the interlude hit (75.05) is never reached. Rides as preview v4: 3 dB under the snips, 2 dB under the
early soft snips, 3 dB under the strokes and the knock, 120 ms ramps, merged windows.
Preview: sounds +2 dB, the song's gain sets -15 LUFS, limiter -3 dBFS 4x OS.
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
FINAL = HERE.parents[1]
sys.path.insert(0, str(FINAL / "v6/sound"))
SRC = FINAL / "../step1/sfx/src"
SR = 48000
SONG = FINAL / "music/preview/sarjo.wav"
OUTD = FINAL / "out"
T = json.loads((FINAL / "timing-v7.json").read_text())
FPS = T["fps"]; NF = T["total_frames"]; TOTAL = NF / FPS; N = int(round(TOTAL * SR))
P = T["P"] / FPS


def load(sid, a, b, filt="anull"):
    p = SRC / f"fs-{sid}.wav"
    x = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", str(p),
                        "-af", filt, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64).copy()


def fade(x, fi=0.004, fo=0.06):
    i, o = int(fi * SR), min(int(fo * SR), len(x) // 2)
    if i: x[:i] *= np.linspace(0, 1, i)
    if o: x[-o:] *= np.linspace(1, 0, o) ** 2
    return x


def lvl(x, db):
    return x * 10 ** (db / 20) / (np.max(np.abs(x)) + 1e-12)


def ps(st):
    return f"asetrate={SR * 2 ** (st / 12):.1f},aresample={SR}"


def stereo(x):
    return np.stack([x, x], 1)


SNIP_ON = [0.6965, 3.2974, 5.7339, 8.0337, 9.3809, 10.2106, 12.2557]      # click onsets in 792726 (as v6)
EAR_DB = (-12.0, -10.5); EAR_ST = (0.0, 1.5)
STROKES = [1.54, 15.44, 9.14]
ear = [c for c in T["sfx"] if c["sound"] == "snip"]
late = [dict(c) for c in T["sfx"] if c["sound"] != "snip"]
for i, c in enumerate([c for c in late if c["sound"] == "snip_soft"]):
    c["_i"] = i


def render_ear(c, put, i, n):
    q = i / max(1, n - 1)
    db = EAR_DB[0] + q * (EAR_DB[1] - EAR_DB[0]); st = EAR_ST[0] + q * (EAR_ST[1] - EAR_ST[0])
    a = SNIP_ON[i % len(SNIP_ON)]
    click = load(792726, a - 0.008, a + 0.22, ps(st) + ",highpass=f=400,treble=g=5:f=6000:t=s")
    click = fade(click, 0.002, 0.11)
    click = lvl(np.tanh(6.0 * click / (np.max(np.abs(click)) + 1e-12)), db)
    sl = load(393059, 0.290, 0.372, "highpass=f=1500," + ps(st))
    sl = lvl(fade(np.tanh(3.0 * sl / (np.max(np.abs(sl)) + 1e-12)), 0.025, 0.003), db - 1.0)
    put(stereo(sl), c["t"] - len(sl) / SR - 0.009)
    put(stereo(click), c["t"] - 0.008)


def render_late(c, put):
    s, t = c["sound"], c["t"]
    if s == "snip_soft":
        a = SNIP_ON[(4 + c["_i"]) % len(SNIP_ON)]
        put(stereo(fade(lvl(load(792726, a - 0.01, a + 0.30), -19), 0.003, 0.12)), t - 0.01)
    elif s == "pickup":
        put(stereo(fade(lvl(load(123011, 0.07, 0.50), -20))), t - 0.01)
    elif s == "stroke":
        i = (c.get("n", 1) - 1) % 3; a = STROKES[i]
        put(stereo(fade(lvl(load(575858, a, a + 0.44, "highpass=f=300"), [-13, -14, -15][i]))), t - 0.01)
    elif s == "setdown":
        put(stereo(fade(lvl(load(637747, 0.47, 1.00), -15))), t - 0.01)
    elif s == "setdown_bounce":
        put(stereo(fade(lvl(load(637747, 0.47, 0.70), -27), fo=0.03)), t - 0.01)


def stem(fn):
    a = np.zeros((N, 2))

    def put(x, t):
        on = int(round(t * SR))
        if on < 0:
            x, on = x[-on:], 0
        seg = x[: max(0, min(len(x), N - on))]
        a[on:on + len(seg)] += seg
    fn(put)
    return a


a_ear = stem(lambda put: [render_ear(c, put, i, len(ear)) for i, c in enumerate(ear)])
a_late = stem(lambda put: [render_late(c, put) for c in late])
G4 = 14.24          # v4/v6 gain of the later sounds
SNIP_PEAK = 0.5     # v6: loudest ear click peak before the -2 dBFS limiter
g_open = SNIP_PEAK - 20 * np.log10(np.max(np.abs(a_ear)) + 1e-12)
mix = a_ear * 10 ** (g_open / 20) + a_late * 10 ** (G4 / 20)


def wav(x, p, fmt="pcm_f32le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", fmt, str(p)], input=np.ascontiguousarray(x).astype(np.float64).tobytes(), check=True)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def lufs(p):
    m = run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])


LIM = "aresample=192000,alimiter=limit=0.794:attack=1:release=150:level=false,aresample=48000"
pre = OUTD / "mix-v7-pre.wav"; clean = OUTD / "mix-clean-v7.wav"
wav(mix, pre)
run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af", LIM, "-t", f"{TOTAL}", "-c:a", "pcm_f32le", str(clean)])
pre.unlink()
print(f"gains: ear snips {g_open:+.1f} dB, later {G4:+.1f} dB -> {clean.name}")

# ---------------------------------------------------------------- song
AAJA, HELD, BAR_NEXT, FADE_IN = 64.86, 72.09, 75.05, 0.6
S = AAJA - P
fo_st = HELD - S
fo_end = min(BAR_NEXT - 0.10 - S, TOTAL - 0.25)
src_end = fo_end + S
print(f"song src {S:.2f}-{src_end:.2f} at reel 0-{fo_end:.3f} | fade {fo_st:.3f}-{fo_end:.3f}")
win = []
sn = [c["t"] for c in ear]
win.append((0.0, max(sn) + 0.25, -3.0))
early = [c["t"] for c in late if c["sound"] == "snip_soft" and c["t"] < P]
if early:
    win.append((min(early) - 0.1, max(early) + 0.25, -2.0))
st = [c["t"] for c in late if c["sound"] == "stroke"]
win.append((min(st) - 0.1, max(st) + 0.3, -3.0))
for c in late:
    if c["sound"] == "setdown":
        win.append((c["t"] - 0.1, c["t"] + 0.3, -3.0))
merged = []
for w in sorted(win):
    if merged and w[0] - merged[-1][1] < 0.3:
        merged[-1] = (merged[-1][0], max(w[1], merged[-1][1]), min(w[2], merged[-1][2]))
    else:
        merged.append(w)
R = 0.12
fac = ["1"] + [f"(1-{1 - 10 ** (db / 20):.4f}*clip(min((t-{a - R:.3f})/{R},({b + R:.3f}-t)/{R}),0,1))" for a, b, db in merged]
vol = "*".join(fac)
GAIN = -1.0
song = (f"[1:a]atrim=start={S:.4f}:end={src_end:.4f},asetpts=PTS-STARTPTS,aresample=48000,"
        f"aformat=channel_layouts=stereo,afade=t=in:d={FADE_IN}:curve=qsin,"
        f"afade=t=out:st={fo_st:.4f}:d={fo_end - fo_st:.4f}:curve=qsin,volume={GAIN}dB,"
        f"apad=whole_dur={TOTAL},volume='{vol}':eval=frame[s]")
FOLEY_UP, PRE_TARGET = 2.0, -14.4
prew = OUTD / "mix-preview-v7.pre.wav"; prev = OUTD / "mix-preview-v7.wav"; songw = OUTD / "mix-preview-v7.song.wav"


def premix(sg):
    sgc = song.replace(f"volume={GAIN}dB", f"volume={sg:.2f}dB")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(clean), "-i", str(SONG), "-filter_complex",
         f"{sgc};[0:a]aformat=channel_layouts=stereo,volume={FOLEY_UP}dB[b];[b][s]amix=inputs=2:normalize=0:duration=first[p]",
         "-map", "[p]", "-t", f"{TOTAL}", "-c:a", "pcm_f32le", str(prew)])
    return sgc


sg = GAIN
for _ in range(5):
    premix(sg); L = lufs(prew)
    if abs(L - PRE_TARGET) < 0.1:
        break
    sg += (PRE_TARGET - L) * 1.15
sgc = premix(sg); L = lufs(prew)
LIMP = "aresample=192000,alimiter=limit=0.708:attack=1:release=150:level=false,aresample=48000"
run(["ffmpeg", "-v", "error", "-y", "-i", str(prew), "-af", LIMP, "-t", f"{TOTAL}", "-c:a", "pcm_f32le", str(prev)])
run(["ffmpeg", "-v", "error", "-y", "-i", str(clean), "-i", str(SONG), "-filter_complex", sgc,
     "-map", "[s]", "-t", f"{TOTAL}", "-c:a", "pcm_f32le", str(songw)])
prew.unlink()
print(f"preview: sounds {FOLEY_UP:+.1f} dB, song {sg:+.2f} dB, pre-limiter {L:.2f} LUFS")
json.dump(dict(P=P, S=S, fade_in=FADE_IN, fo_st=fo_st, fo_end=fo_end, rides=merged, g_open=g_open, g4=G4, song_gain=sg,
               sfx=[{k: c[k] for k in ("sound", "frame", "t")} for c in T["sfx"]]), open(HERE / "cues-v7.json", "w"), indent=1)
vid = OUTD / "final-v7-nomusic.mp4"
for a, o in ((clean, OUTD / "final-v7-nomusic-clean.mp4"), (prev, OUTD / "preview-sarjo-v7.mp4")):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(a), "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", f"{TOTAL}", str(o)])
    print("out", o)
