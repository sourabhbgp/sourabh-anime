"""Issue 2: the whole reel with the picked music cues in place. v1 = M1 to M4; v2 = M1 + M3 (preview_full_v2.py);
v3 sets (argv: more | less): more = M1 to M5, less = M1 + M3 + M5 (Sourabh: make every version, decide later).
M5 = Ishikari Lore returns: M5a the next morning (S10 cut 127.51 to the door closing 135.8, before the bag swell),
M5b low under the CTA (139.68 to the end, 1.5 s fade out).
Originally: the whole reel with the picked music cues M1 to M4 in place (Sourabh: does changing tracks this often
break the rhythm?). On full-audio-v3 (the old S11, so it matches full-v3d's picture). Placements as auditioned.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/media/sfx/score/preview_full.py
Writes out/music-full/full-music-v1.wav and .mp4 (+ the picture without music cues as now.mp4).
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
    ("M1", "m1/src/Nu Flute.mp3", 0.0, 19.93, 41.73, 1.5, 3.5, -27.0, -27.0, -9.0),
    ("M2", "m2/src/Unseen Horrors.mp3", 0.0, 45.17, 51.94, 1.0, 0.0, -34.0, -24.0, 0.0),
    ("M3", "m2/src/Long Note Four.mp3", 0.0, 65.43, 84.90, 2.0, 0.0, -31.0, -26.0, -8.0),
    ("M4", "m2/src/Gathering Darkness.mp3", 20.0, 100.96, 108.06, 1.0, 0.0, -33.0, -20.0, 0.0),
    ("M5a", "m1/src/Nu Flute.mp3", 0.0, 127.51, 135.80, 1.5, 1.5, -27.0, -27.0, -9.0),
    ("M5b", "m1/src/Nu Flute.mp3", 8.0, 139.68, 152.73, 1.0, 1.5, -30.0, -30.0, -8.0),
]
SETS = {"v1": ["M1", "M2", "M3", "M4"], "more": ["M1", "M2", "M3", "M4", "M5a", "M5b"], "less": ["M1", "M3", "M5a", "M5b"]}
SET = sys.argv[1] if len(sys.argv) > 1 else "v1"
NAME = "full-music-v1" if SET == "v1" else f"full-music-v3-{SET}"
CUES = [c for c in CUES if c[0] in SETS[SET]]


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
    wav = O / f"{NAME}.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af",
                    "aresample=192000,alimiter=limit=0.79:level=disabled:attack=1:release=150,aresample=48000",
                    "-c:a", "pcm_s24le", str(wav)], check=True)
    pre.unlink()
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(P / "out/full-v3d.mp4"), "-i", str(wav),
                    "-map", "0:v", "-map", "1:a", "-vf", "scale=720:-2", "-c:v", "libx264", "-crf", "21", "-preset", "veryfast",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(O / f"{NAME}.mp4")], check=True)


if __name__ == "__main__":
    main()
