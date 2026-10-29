"""Issue 2, M1 (morning, S2+S3): audition tracks under the real scene audio (full-audio-v3 16.93 to 43.17).
Music from S2's start (clip 3.0 s), 1.5 s fade in, ducked under speech (envelope follower on the scene audio),
3.5 s fade out into S4. Writes out/music-m1/<track>.wav and .mp4 (+ now.mp4 = no music).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/media/sfx/score/m1/audition_m1.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d

H = Path(__file__).resolve().parent
P = H.parents[3]
O = P / "out/music-m1"
SR, T0, T = 48000, 16.93, 26.24
TRACKS = sys.argv[1:] or ["Nu Flute", "Ishikari Lore", "Village Consort", "Wholesome"]
BASE, DUCK = -27.0, -9.0  # music level in gaps (LUFS) and extra dip under speech (dB)


def dec(f, ss=0.0, t=None):
    a = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def lufs(x):
    sys.path.insert(0, str(P / "media/voice/s5"))
    from mix_s5 import lufs as L
    return L(x)


scene = dec(P / "out/full-audio-v3.wav", T0, T)
n = len(scene)
# speech/activity envelope -> duck gain (smooth, 60 ms attack-ish via max filter, 700 ms release via smoothing)
e = np.abs(scene).mean(1)
env = uniform_filter1d(maximum_filter1d(e, int(0.25 * SR)), int(0.5 * SR))
edb = 20 * np.log10(env + 1e-9)
act = np.clip((edb - (-38)) / 10, 0, 1)  # 0 = quiet gap, 1 = speech
duck = 10 ** (DUCK * act / 20)
for t in TRACKS:
    k = t.lower().replace(" ", "-")
    m = dec(H / "src" / f"{t}.mp3", 0, T)
    m = m * 10 ** ((BASE - lufs(m.mean(1))) / 20)
    out = np.zeros((n, 2))
    i0 = int(3.0 * SR)
    seg = m[: n - i0]
    g = np.ones(len(seg))
    fi = int(1.5 * SR)
    g[:fi] = np.linspace(0, 1, fi) ** 2
    fo0, fo = int((21.3 - 3.0) * SR), int(3.5 * SR)
    g[fo0:fo0 + fo] = np.linspace(1, 0, fo) ** 2
    g[fo0 + fo:] = 0
    out[i0:i0 + len(seg)] = seg * g[:, None]
    out *= duck[:, None]
    mix = scene + out
    pk = np.abs(mix).max()
    if pk > 0.89:
        mix *= 0.89 / pk
    wavfile.write(O / f"{k}.wav", SR, mix.astype(np.float32))
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(O / "pic.mp4"), "-i", str(O / f"{k}.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(O / f"{k}.mp4")], check=True)
    print(k, "done")
