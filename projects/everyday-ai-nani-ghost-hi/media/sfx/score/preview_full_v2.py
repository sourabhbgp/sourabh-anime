"""Issue 2: the whole reel with v2 = only M1 and M3 (research: two tracks + silence; no music in the scares) (Sourabh: does changing tracks this often
break the rhythm?). On full-audio-v3 (the old S11, so it matches full-v3d's picture). Placements as auditioned.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/media/sfx/score/preview_full.py
Writes out/music-full/full-music-v2.wav and .mp4 (+ the picture without music cues as now.mp4).
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d

H = Path(__file__).resolve().parent
P = H.parents[2]
sys.path.insert(0, str(P / "media/voice/s5"))
from mix_s5 import lufs  # noqa: E402

SR = 48000
O = P / "out/music-full"
# id, file, track offset, in, out, fade in, fade out (0 = hard cut 20 ms), level from, level to, duck dB under speech
CUES = [
    ("M1", "m1/src/Ishikari Lore.mp3", 0.0, 19.93, 41.73, 1.5, 3.5, -27.0, -27.0, -9.0),
    ("M3", "m2/src/Long Note Four.mp3", 0.0, 65.43, 84.90, 2.0, 0.0, -31.0, -26.0, -8.0),
]


def dec(f, ss=0.0, t=None):
    a = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def main():
    O.mkdir(exist_ok=True)
    scene = dec(P / "out/full-audio-v3.wav")
    e = np.abs(scene).mean(1)
    env = uniform_filter1d(maximum_filter1d(e, int(0.25 * SR)), int(0.5 * SR))
    edb = 20 * np.log10(env + 1e-9)
    mus = np.zeros_like(scene)
    for cid, f, off, a, b, fi, fo, l0, l1, dk in CUES:
        L = int((b - a) * SR)
        m = dec(H / f, off, b - a + 1)[:L]
        m = m * 10 ** ((-29.0 - lufs(m.mean(1))) / 20)
        g = 10 ** (np.linspace(l0, l1, L) / 20) / 10 ** (-29.0 / 20)
        g[:int(fi * SR)] *= np.linspace(0, 1, int(fi * SR)) ** 2
        k = int((fo or 0.02) * SR)
        g[-k:] *= np.linspace(1, 0, k) ** 2
        i = int(a * SR)
        if dk:
            act = np.clip((edb[i:i + L] + 30) / 12, 0, 1)
            g *= 10 ** (dk * act / 20)
        mus[i:i + L] += m * g[:, None]
        print(cid, f"{a:.2f}-{b:.2f}")
    mix = scene + mus
    pre = O / "_pre.wav"
    wavfile.write(pre, SR, mix.astype(np.float32))
    wav = O / "full-music-v2.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af",
                    "aresample=192000,alimiter=limit=0.79:level=disabled:attack=1:release=150,aresample=48000",
                    "-c:a", "pcm_s24le", str(wav)], check=True)
    pre.unlink()
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(P / "out/full-v3d.mp4"), "-i", str(wav),
                    "-map", "0:v", "-map", "1:a", "-vf", "scale=720:-2", "-c:v", "libx264", "-crf", "21", "-preset", "veryfast",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(O / "full-music-v2.mp4")], check=True)


if __name__ == "__main__":
    main()
