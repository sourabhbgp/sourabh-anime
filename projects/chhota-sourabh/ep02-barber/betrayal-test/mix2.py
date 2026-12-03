#!/usr/bin/env python3
"""Sound for the betrayal test: room tone + fan, grab, 3 brush strokes on the contacts, soft hair ticks, set-down.
No music. Sources: ../step1/sfx/src (CC0, listed in ../step1/SOUNDS.md). Run with .venv-parler python."""
import json, re, subprocess
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
SRC = HERE / "../step1/sfx/src"
SR = 48000
T = json.load(open(HERE / "v2/timing.json"))
FPS = T["fps"]; TOTAL = T["total_frames"] / FPS; N = int(TOTAL * SR)
rng = np.random.default_rng(3)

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

mix = lvl(load(705480, 36.0, 36.0 + TOTAL, "highpass=f=70,lowpass=f=5500"), -40, True)
mix += lvl(load(455671, 4.0, 4.0 + TOTAL, "highpass=f=60,lowpass=f=2500"), -48, True)
mix[: int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))

def put(x, t):
    on = int(t * SR); seg = x[: max(0, min(len(x), N - on))]; mix[on:on + len(seg)] += seg

put(fade(lvl(load(123011, 0.07, 0.50), -20)), T["grab"] / FPS - 0.01)
for i, c in enumerate(T["stroke_contacts"]):  # each stroke runs ~0.4 s from the elbow contact
    a = [1.54, 15.44, 9.14][i]
    put(fade(lvl(load(575858, a, a + 0.44, "highpass=f=300"), [-13, -14, -15][i])), c / FPS - 0.01)
    for k in range(3):  # hair-fall ticks as the bits land
        tick = rng.normal(0, 1, int(0.012 * SR)) * np.exp(-np.linspace(0, 9, int(0.012 * SR)))
        tick = np.convolve(tick, [1, -0.9], "same")
        put(lvl(tick, -38 - 2 * k), c / FPS + 0.55 + 0.13 * k + rng.uniform(0, 0.05))
put(fade(lvl(load(637747, 0.47, 1.00), -15)), T["setdown"] / FPS - 0.01)
put(fade(lvl(load(637747, 0.47, 0.70), -27), fo=0.03), T["bounce"] / FPS - 0.01)  # tiny second tap: the bounce settles

st = np.stack([mix, mix * 0.97], 1).astype(np.float32)
raw = HERE / "v2/mix-pre.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(raw)], input=st.tobytes(), check=True)
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); pk = 20 * np.log10(np.max(np.abs(st)))
g = min(-16 - lufs, -1.5 - pk + 4)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:level=false",
                "-ar", str(SR), str(HERE / "v2/mix.wav")], check=True)
raw.unlink(); print(f"pre {lufs:.1f} LUFS gain {g:+.1f}")
