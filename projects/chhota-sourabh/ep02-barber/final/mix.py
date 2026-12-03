#!/usr/bin/env python3
"""Sound for ep 02 final (no music; the audio agent adds it): room tone + fan (loop-crossfaded), opening snips and
the blow (step1 cues), and the betrayal test's foley (mix2.py sources, levels and hair ticks) at the final times.
Cues from final/timing.json. Sources: ../step1/sfx/src (CC0, ../step1/SOUNDS.md). Run with .venv-parler python.
v5 (V5-SOUND-BRIEF.md): `mix.py v5` takes the opening's cues from v5/sound/v5cues.py (snips speeding up, featured
ticks, sniff, blow, flutter) and writes out/mix-nomusic-v5.wav; without it the v4 path is unchanged."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
SRC = HERE / "../step1/sfx/src"
SR = 48000
T = json.load(open(HERE / "timing.json"))
FPS = T["fps"]; TOTAL = T["total_frames"] / FPS; N = int(round(TOTAL * SR))
rng = np.random.default_rng(3)
V5 = "v5" in sys.argv[1:]
SFX = T["sfx"]
if V5:
    sys.path.insert(0, str(HERE / "v5/sound"))
    import v5cues
    T, SFX, OPEN5 = v5cues.load_cues(HERE / "timing.json")
    print("v5 opening cues:", OPEN5.name)


def load(sid, a, b, filt="anull"):
    x = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", str(SRC / f"fs-{sid}.wav"),
                        "-af", filt, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64).copy()


def fade(x, fi=0.004, fo=0.06):
    i, o = int(fi * SR), min(int(fo * SR), len(x) // 2)
    x[:i] *= np.linspace(0, 1, i); x[-o:] *= np.linspace(1, 0, o) ** 2
    return x


def lvl(x, db, rms=False):
    r = np.sqrt(np.mean(x ** 2)) if rms else np.max(np.abs(x))
    return x * 10 ** (db / 20) / (r + 1e-12)


def bed(sid, a, filt, db):
    """TOTAL-long bed that loops: one extra second past the end is crossfaded over the head."""
    x = load(sid, a, a + TOTAL + 1.0, filt)
    head, tail = x[:N].copy(), x[N:N + SR]
    w = np.linspace(0, 1, len(tail))
    head[:len(tail)] = head[:len(tail)] * np.sqrt(w) + tail * np.sqrt(1 - w)
    return lvl(head, db, True)


mix = bed(705480, 36.0, "highpass=f=70,lowpass=f=5500", -40) + bed(455671, 4.0, "highpass=f=60,lowpass=f=2500", -48)


def put(x, t):
    on = int(t * SR); seg = x[: max(0, min(len(x), N - on))]; mix[on:on + len(seg)] += seg


SNIPS = [t for t in (0.6965, 3.2974, 5.7339, 8.0337, 9.3809, 10.2106, 12.2557)]
STROKES = [1.54, 15.44, 9.14]
si = 4 if V5 else 0          # v5: the soft snips keep v4's snip samples (the 4 opening snips came first there)
for c in SFX:
    s, t = c["sound"], c["t"]
    if V5 and v5cues.render(c, load, lvl, fade, put):
        continue
    if s in ("snip", "snip_soft"):
        a = SNIPS[si % len(SNIPS)]; si += 1
        db = -19 if s == "snip_soft" else [-12, -13.5, -12.5, -14][(c.get("n", 1) - 1) % 4]   # no two snips alike
        put(fade(lvl(load(792726, a - 0.01, a + 0.30), db), 0.003, 0.12), t - 0.01)
    elif s == "blow":
        put(fade(lvl(load(432170, 4.48, 4.82), -19), 0.003, 0.12), t - 0.01)
    elif s == "puff":       # a small breath, not the big blow: shorter and quieter
        put(fade(lvl(load(432170, 4.50, 4.70, "highpass=f=250"), -25), 0.004, 0.10), t - 0.01)
    elif s == "tick":       # soft tick as a hair lands on his face (the test's hair tick)
        tick = rng.normal(0, 1, int(0.012 * SR)) * np.exp(-np.linspace(0, 9, int(0.012 * SR)))
        tick = np.convolve(tick, [1, -0.9], "same")
        put(lvl(tick, -36 - rng.uniform(0, 3)), t)
    elif s == "pickup":
        put(fade(lvl(load(123011, 0.07, 0.50), -20)), t - 0.01)
    elif s == "stroke":
        i = c["n"] - 1; a = STROKES[i]
        put(fade(lvl(load(575858, a, a + 0.44, "highpass=f=300"), [-13, -14, -15][i])), t - 0.01)
        for k in range(3):  # hair-fall ticks as the bits land
            tick = rng.normal(0, 1, int(0.012 * SR)) * np.exp(-np.linspace(0, 9, int(0.012 * SR)))
            tick = np.convolve(tick, [1, -0.9], "same")
            put(lvl(tick, -38 - 2 * k), t + 0.55 + 0.13 * k + rng.uniform(0, 0.05))
    elif s == "setdown":
        put(fade(lvl(load(637747, 0.47, 1.00), -15)), t - 0.01)
    elif s == "setdown_bounce":
        put(fade(lvl(load(637747, 0.47, 0.70), -27), fo=0.03), t - 0.01)

st = np.stack([mix, mix * 0.97], 1).astype(np.float32)
raw = HERE / "out/mix-pre.wav"
raw.parent.mkdir(exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(raw)],
               input=st.tobytes(), check=True)
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "ebur128", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); pk = 20 * np.log10(np.max(np.abs(st)))
g = min(-16 - lufs, -1.5 - pk + 4)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", f"volume={g:.2f}dB,alimiter=limit=0.79:level=false",
                "-ar", str(SR), str(HERE / ("out/mix-nomusic-v5.wav" if V5 else "out/mix-nomusic.wav"))], check=True)
raw.unlink(); print(f"pre {lufs:.1f} LUFS gain {g:+.1f}")
