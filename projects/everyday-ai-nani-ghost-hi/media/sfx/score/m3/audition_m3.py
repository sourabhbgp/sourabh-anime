"""Issue 2, M3 (time passing + the silent call): audition night-dread tracks under the real audio
(full-audio-v3 62.4 to 88.4). Music in at the time-passing beat (global 65.43, 2 s fade in), low and ducked under the
bell and his lines, a slight rise in the call's silence, HARD cut at 84.90 so the first soft knock (85.37) lands in
silence (S7 stays without music). Tracks from media/sfx/score/m2/src (already downloaded).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/media/sfx/score/m3/audition_m3.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d

H = Path(__file__).resolve().parent
P = H.parents[3]
sys.path.insert(0, str(P / "media/voice/s5"))
from mix_s5 import lufs  # noqa: E402

O = P / "out/music-m3"
SRC = H.parent / "m2/src"
SR, T0, T = 48000, 62.4, 26.0
IN, CUT = 65.43 - T0, 84.90 - T0
TRACKS = {"Lightless Dawn": 0.0, "Long Note Four": 0.0, "Darkest Child": 0.0, "Dark Times": 0.0}


def dec(f, ss=0.0, t=None):
    a = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


scene = dec(P / "out/full-audio-v3.wav", T0, T)
n = len(scene)
e = np.abs(scene).mean(1)
env = uniform_filter1d(maximum_filter1d(e, int(0.25 * SR)), int(0.5 * SR))
act = np.clip((20 * np.log10(env + 1e-9) + 30) / 12, 0, 1)
duck = 10 ** (-8.0 * act / 20)
L = int((CUT - IN) * SR)
for t, off in TRACKS.items():
    k = t.lower().replace(" ", "-")
    m = dec(SRC / f"{t}.mp3", off, CUT - IN + 1)[:L]
    m = m * 10 ** ((-29.0 - lufs(m.mean(1))) / 20)
    ramp = 10 ** (np.linspace(-31.0, -26.0, L) / 20) / 10 ** (-29.0 / 20)
    fi = int(2.0 * SR)
    ramp[:fi] *= np.linspace(0, 1, fi) ** 2
    ramp[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    out = np.zeros((n, 2))
    i0 = int(IN * SR)
    out[i0:i0 + L] = m * ramp[:, None]
    out *= duck[:, None]
    mix = scene + out
    pk = np.abs(mix).max()
    if pk > 0.89:
        mix *= 0.89 / pk
    wavfile.write(O / f"{k}.wav", SR, mix.astype(np.float32))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(O / "pic.mp4"), "-i", str(O / f"{k}.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(O / f"{k}.mp4")], check=True)
    print(k, "done")
