"""Thoda Waqt S1: S1-FINAL-space with the scene cut moved 1.75 s later (34.67 -> 36.42; Sourabh 2026-11-17, the last
shot is 1.75 s longer). Written by the Scene 2 motion builder; space_s1.py (the audio agent's) is untouched.

Everything is the approved space mix's stems (stems-S1-FINAL-space: voice, rain, fx, music) and its master chain
(+11.42 dB, the 4x-oversampled limiter at -1.9 dBFS), EXCEPT the rain after the old cut: the space rain thins by about
10 dB right after 34.67 (the old ring-out). It now keeps its level to the new cut, from the main rain stem
(stems/rain.wav, which runs to 36.67; the space rain is the same rain about 1.9 dB lower: gain 0.80, checked), with
0.3 s crossfades in and out, and thins after 36.42 exactly as the space rain did after 34.67 (its own tail, shifted).
The music (the ring-out) is untouched: it already runs past 36.42.
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S1/extend_cut_s1.py
Out:  S1-FINAL-space-cut3642.wav
"""
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 48000
GAIN_DB = 11.42
OLD, NEW = 34.67, 36.42
G = 0.80
X = 0.3


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f",
                                         "f32le", "-"], capture_output=True, check=True).stdout,
                         np.float32).reshape(-1, 2).copy()


def write(p, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


sd = HERE / "stems-S1-FINAL-space"
S = {k: load(sd / f"{k}.wav") for k in ["voice", "rain", "fx", "music"]}
N = len(S["music"])
main = np.zeros((N, 2), np.float32)
m = load(HERE / "stems" / "rain.wav")[:N]
main[:len(m)] = m * G
tail = np.zeros((N, 2), np.float32)                 # the space rain's thinning, moved to the new cut
d = int(round((NEW - OLD) * SR))
tail[d:] = S["rain"][:N - d]
t = np.arange(N) / SR


def ramp(a, b):
    return np.clip((t - a) / (b - a), 0, 1) ** 0.5   # equal-power-ish


w_in = ramp(OLD - X - 0.1, OLD - 0.1)               # space rain -> main rain just before the old thinning
w_out = ramp(NEW - 0.1, NEW - 0.1 + X)              # main rain -> shifted thinning tail just after the new cut
rain = S["rain"] * (1 - w_in)[:, None] + main * (w_in * (1 - w_out))[:, None] + tail * (w_in * w_out)[:, None]
x = S["voice"] + rain + S["fx"] + S["music"]
x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
pre = HERE / "_premix_cut3642.wav"
write(pre, x)
out = HERE / "S1-FINAL-space-cut3642.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={GAIN_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
write(HERE / "_rain_cut3642.wav", rain)
print("done", out)
