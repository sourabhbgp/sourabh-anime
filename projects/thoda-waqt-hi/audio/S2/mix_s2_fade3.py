"""Thoda Waqt, Scene 2: R2-nomusic with a SLOW 3 s music fade across the cut (Sourabh 2026-11-17, new match cut).

Written by the Scene 2 motion builder; mix_s2_r2.py (the audio agent's) is untouched. The same stems-A (voice, room,
fx unchanged), the same master gain and limiter; only the fade of Scene 1's ring-out changes: 3.0 s from the cut
(equal-power cos^2 shape: it leaves slowly, then thins into the morning) instead of 1.0 s.
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_fade3.py
Out:  S2-FINAL-R2-fade3.wav/.mp3, stems-R2-fade3/music.wav
"""
import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "S1"
SR = 48000
MASTER_DB = json.loads((S1 / "timing.json").read_text())["master_gain_db"]
T = json.loads((HERE / "timing.json").read_text())
N = int(round(T["total"] * SR))
FADE = 3.0


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f",
                                         "f32le", "-"], capture_output=True, check=True).stdout,
                         np.float32).reshape(-1, 2).copy()


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


st = {n: load(HERE / "stems-A" / f"{n}.wav")[:N] for n in ["voice", "room", "fx", "music"]}
ring = st["music"].copy()
nf = int(FADE * SR)
ring[:nf] *= (np.cos(np.linspace(0, np.pi / 2, nf)) ** 2)[:, None]
ring[nf:] = 0.0
write(HERE / "stems-R2-fade3" / "music.wav", ring)
mix = st["voice"] + st["room"] + st["fx"] + ring
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
pre = HERE / "_premix_fade3.wav"
write(pre, mix)
out = HERE / "S2-FINAL-R2-fade3.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
y = load(out)
y[:240] *= np.linspace(0, 1, 240)[:, None]  # the scene alone starts mid-note: no click (the join uses its own de-click)
write(out, y)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)
print("done", out)
