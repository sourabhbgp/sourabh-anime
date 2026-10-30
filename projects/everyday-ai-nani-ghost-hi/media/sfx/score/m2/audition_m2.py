"""Issue 2, M2 (S5, Mummy's steps, the false scare): audition creepy tracks under the real scene audio
(full-audio-v3 42.17 to 61.17; S5 starts at clip 3.0). The music enters with S5 (1.0 s fade in), RISES under the six
steps (-34 to -24 LUFS), HARD cut (20 ms) with the existing bed at S5 6.77 (clip 9.77), then silence: the creak, Mummy.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/media/sfx/score/m2/audition_m2.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile

H = Path(__file__).resolve().parent
P = H.parents[3]
sys.path.insert(0, str(P / "media/voice/s5"))
from mix_s5 import lufs  # noqa: E402

O = P / "out/music-m2"
SR, T0, T = 48000, 42.17, 19.0
IN, CUT = 3.0, 9.77
TRACKS = {"Unseen Horrors": 0.0, "Echoes of Time": 0.0, "Darkest Child": 0.0, "Gathering Darkness": 0.0}


def dec(f, ss=0.0, t=None):
    a = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


scene = dec(P / "out/full-audio-v3.wav", T0, T)
n = len(scene)
L = int((CUT - IN) * SR)
for t, off in TRACKS.items():
    k = t.lower().replace(" ", "-")
    m = dec(H / "src" / f"{t}.mp3", off, CUT - IN + 1)[:L]
    m = m * 10 ** ((-29.0 - lufs(m.mean(1))) / 20)
    ramp = 10 ** (np.linspace(-34.0, -24.0, L) / 20) / 10 ** (-29.0 / 20)  # rise under the steps
    fi = int(1.0 * SR)
    ramp[:fi] *= np.linspace(0, 1, fi) ** 2
    ramp[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))  # hard cut
    out = np.zeros((n, 2))
    i0 = int(IN * SR)
    out[i0:i0 + L] = m * ramp[:, None]
    mix = scene + out
    pk = np.abs(mix).max()
    if pk > 0.89:
        mix *= 0.89 / pk
    wavfile.write(O / f"{k}.wav", SR, mix.astype(np.float32))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(O / "pic.mp4"), "-i", str(O / f"{k}.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(O / f"{k}.mp4")], check=True)
    print(k, "done")
