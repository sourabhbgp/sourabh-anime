"""Issue 2, M4 (S8, the peeks): audition creepy tracks under the real scene audio
(full-audio-v3 96.1 to 114.1). Enters on peek 1 (100.96, 1 s fade in), RISES through peek 2 and the fast shut
(-33 to -20 LUFS), HARD cut (20 ms) as peek 3 opens on the empty corridor (108.06): the near silence, relief, the hit.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/media/sfx/score/m4/audition_m4.py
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

O = P / "out/music-m4"
SR, T0, T = 48000, 96.1, 18.0
IN, CUT = 100.96 - T0, 108.06 - T0  # peek 1 opens .. peek 3 opens (empty): dead cut
TRACKS = {"Penumbra": 30.0, "Gathering Darkness": 20.0, "The Descent": 0.0, "Giant Wyrm": 20.0}
SRC = {"Gathering Darkness": H.parent / "m2/src"}


def dec(f, ss=0.0, t=None):
    a = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


scene = dec(P / "out/full-audio-v3.wav", T0, T)
n = len(scene)
L = int((CUT - IN) * SR)
for t, off in TRACKS.items():
    k = t.lower().replace(" ", "-")
    m = dec(SRC.get(t, H / "src") / f"{t}.mp3", off, CUT - IN + 1)[:L]
    m = m * 10 ** ((-29.0 - lufs(m.mean(1))) / 20)
    ramp = 10 ** (np.linspace(-33.0, -20.0, L) / 20) / 10 ** (-29.0 / 20)  # rise under the steps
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
