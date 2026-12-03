#!/usr/bin/env python3
"""Ep 02 v11 sound (V11-BRIEF.md), from v10/sound/mix_v10.py. New in v11: the clump-fall whoosh and tick in B, the sneeze
build (67167 inhale) into a child-like CC0 "aachoo" (Freesound 686480, its "choo" onset at 0.47 s placed on the sneeze frame,
which sits on the song's bar 72.38), a short whoosh for the hair burst, silence on the barber's drop, the brush grab again
and the boy's small sniff. The song carries the held "ghabraaye" over the sneeze and fades out by the barber's drop.
Run (from ep02-barber/): ../../../.venv-voice/bin/python final/v11/sound/mix_v11.py
v10 note: Ep 02 v10 sound (V10-BRIEF.md), from v9/sound/mix_v9.py. New in v10: the three strokes matched by RMS (v9 stroke 2 sat
about 12 dB under), the barber's puff on his arm (432170), the hit on the cut to the jaw-drop close, a slow tiny whoosh
under the last clump's fall (569258 slowed), the dry tick on its landing, and a nasal sneeze inhale (67167) that the hard
cut to frame 0 chops. Song: source = reel t + 59.15 (opens on the "Sar" vocal at 59.18; "aaja" 3 frames after the pickup).
v9 note follows. Ep 02 v9 sound (V9-BRIEF.md), from v9/sound/mix_v9.py. One command builds:
  out/final-v9-nomusic-clean.mp4   picture + scissors, brush and small foley only (the Edits base: no song, no bed)
  out/preview-sarjo-v9.mp4         PRIVATE preview: the same sounds + "Sar Jo Tera Chakraye" from frame 0
Run (from ep02-barber/):  ../../../.venv-voice/bin/python final/v10/sound/mix_v10.py
New vs v9: the stroke-3 hit (a tiny whoosh pitched down into a soft low tap, on the push-in) and the topper's dry tick
(a canvas tap, short and high) where the clump lands on his nose. Song: one contiguous stretch, source = reel t + S,
S = 64.86 ("aaja") - P = 59.09, so the reel opens on "Sar jo tera chakraaye" (vocal at 59.18), 0.08 s fade-in; fade
over the last second (the held "ghabraaye" starts 72.09, 0.4 s before the end, so the fade starts 1.0 s from the end)."""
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
T = json.loads((FINAL / "timing-v11.json").read_text())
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
        x = fade(load(575858, a, a + 0.44, "highpass=f=300"))
        ref = lvl(fade(load(575858, STROKES[0], STROKES[0] + 0.44, "highpass=f=300")), -13)
        rms = lambda y: np.sqrt(np.mean(y ** 2)) + 1e-12
        x = x * rms(ref) / rms(x) * 10 ** ([0, -0.5, -1.0][i] / 20)            # v10: equal loudness (RMS), not equal peak
        pk = np.max(np.abs(x))
        if pk > 10 ** (-9 / 20):
            x *= 10 ** (-9 / 20) / pk
        put(stereo(x), t - 0.01)
    elif s == "puff":
        put(stereo(fade(lvl(load(432170, 4.48, 4.80, "highpass=f=200"), -21), 0.005, 0.08)), t - 0.02)
    elif s == "whoosh_fall":
        d = (c["end"] - c["frame"]) / FPS
        w = load(569258, 0.0, 0.6, "atempo=0.6," + ps(-3) + ",lowpass=f=4000")
        env = np.abs(w); pk = int(np.argmax(np.convolve(env, np.ones(480) / 480, "same")))
        w = w[max(0, pk - int(d * SR)):pk + int(0.03 * SR)]
        put(stereo(fade(lvl(w, -27), 0.15, 0.05)), c["end"] / FPS - len(w) / SR + 0.03)
    elif s == "inhale":                                                           # v11: the build, handing over to the sneeze's "ah"
        d = (c["end"] - c["frame"]) / FPS - 0.30
        x = load(67167, 0.36, 0.36 + d + 0.05, "highpass=f=250," + ps(3))
        x = lvl(x, -17)
        x[: int(0.06 * SR)] *= np.linspace(0, 1, int(0.06 * SR))
        x = x[: int(d * SR)]
        x[-int(0.08 * SR):] *= np.linspace(1, 0, int(0.08 * SR))
        put(stereo(x), t)
    elif s == "sneeze":                                                           # child-like CC0 sneeze: "ah" then "CHOO" on the frame
        x = load(686480, 0.12, 1.12, "highpass=f=150")
        x = fade(lvl(x, -12), 0.02, 0.10)
        put(stereo(x), t - (0.47 - 0.12))
    elif s == "whoosh_burst":
        w = load(569258, 0.0, 0.6, ps(2) + ",highpass=f=500")
        env = np.abs(w); pk = int(np.argmax(np.convolve(env, np.ones(480) / 480, "same")))
        w = fade(lvl(w[max(0, pk - int(0.06 * SR)):pk + int(0.25 * SR)], -21), 0.01, 0.10)
        put(stereo(w), t + 0.03)
    elif s == "sniff":
        put(stereo(fade(lvl(load(67167, 1.36, 1.68, "highpass=f=300," + ps(4)), -24), 0.02, 0.08)), t)
    elif s == "setdown":
        put(stereo(fade(lvl(load(637747, 0.47, 1.00), -15))), t - 0.01)
    elif s == "hit":
        w = load(569258, 0.0, 0.6, ps(-4) + ",lowpass=f=5000")
        env = np.abs(w); pk = int(np.argmax(np.convolve(env, np.ones(480) / 480, "same")))
        w = fade(lvl(w[max(0, pk - int(0.30 * SR)):pk + int(0.06 * SR)], -20), 0.12, 0.04)
        put(stereo(w), t - len(w) / SR + 0.05)
        tap = fade(lvl(load(623624, 0.0, 0.117, ps(-9)), -18), 0.001, 0.05)
        put(stereo(tap), t)
    elif s == "tick":
        put(stereo(fade(lvl(load(623624, 0.0, 0.08, ps(4) + ",highpass=f=900"), -24), 0.001, 0.03)), t - 0.003)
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
pre = OUTD / "mix-v11-pre.wav"; clean = OUTD / "mix-clean-v11.wav"
wav(mix, pre)
run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af", LIM, "-t", f"{TOTAL}", "-c:a", "pcm_f32le", str(clean)])
pre.unlink()
print(f"gains: ear snips {g_open:+.1f} dB, later {G4:+.1f} dB -> {clean.name}")

# ---------------------------------------------------------------- song
AAJA, HELD, BAR_NEXT, FADE_IN = 64.86, 72.09, 75.05, 0.03
S = T["song_src_at_0"]
fo_end = min(BAR_NEXT - 0.10 - S, TOTAL - 0.10)
fo_st = min(HELD - S, fo_end - 1.0)
src_end = fo_end + S
print(f"song src {S:.2f}-{src_end:.2f} at reel 0-{fo_end:.3f} | fade {fo_st:.3f}-{fo_end:.3f}")
win = []
sn = [c["t"] for c in ear]
win.append((min(sn) - 0.1, max(sn) + 0.25, -3.0))
early = [c["t"] for c in late if c["sound"] == "snip_soft" and c["t"] < P]
if early:
    win.append((min(early) - 0.1, max(early) + 0.25, -2.0))
st = [c["t"] for c in late if c["sound"] == "stroke"]
win.append((min(st) - 0.1, max(st) + 0.3, -3.0))
for c in late:
    if c["sound"] in ("setdown", "tick", "puff", "sneeze"):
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
prew = OUTD / "mix-preview-v11.pre.wav"; prev = OUTD / "mix-preview-v11.wav"; songw = OUTD / "mix-preview-v11.song.wav"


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
json.dump(dict(song_src_at_0=S, P=P, S=S, fade_in=FADE_IN, fo_st=fo_st, fo_end=fo_end, rides=merged, g_open=g_open, g4=G4, song_gain=sg,
               sfx=[{k: c[k] for k in ("sound", "frame", "t")} for c in T["sfx"]]), open(HERE / "cues-v11.json", "w"), indent=1)
vid = OUTD / "final-v11-nomusic.mp4"
for a, o in ((clean, OUTD / "final-v11-nomusic-clean.mp4"), (prev, OUTD / "preview-sarjo-v11.mp4")):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(a), "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", f"{TOTAL}", str(o)])
    print("out", o)
