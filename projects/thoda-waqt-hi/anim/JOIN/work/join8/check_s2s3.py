"""join8: checks for S2 v14 and S3 v5e against v13 / v5d (length, audio null tests, black/freeze)."""
import subprocess
import sys
from pathlib import Path

import numpy as np

A = Path(__file__).resolve().parents[3]
SR = 48000


def run(c):
    return subprocess.run(c, capture_output=True, text=True).stdout + subprocess.run(c, capture_output=True, text=True).stderr


def nfr(p):
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                               "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)


def dur(p, s):
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration",
                                 "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip() or 0)


def pcm(p):
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-ac", "2", "-ar", str(SR), "-f", "f32le",
                        "-"], capture_output=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2)


def amd5(p):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-c", "copy", "-f", "md5", "-"],
                          capture_output=True, text=True).stdout.strip()


def db(x, ref):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) / (np.sqrt(np.mean(ref ** 2)) + 1e-12) + 1e-12)


def bf(p):
    e = subprocess.run(["ffmpeg", "-v", "info", "-i", str(p), "-vf", "blackdetect=d=0.2:pix_th=0.06,freezedetect=n=0.001:d=1.0",
                        "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    return [l.split("] ")[-1] for l in e.splitlines() if "black_start" in l or "freeze_start" in l]


for fps, suf in ((24, ""), (30, "-30fps")):
    print(f"==== {fps} fps")
    old, new = A / f"S2/S2-slideshow-v13{suf}.mp4", A / f"S2/S2-slideshow-v14{suf}.mp4"
    print("S2 frames v13/v14:", nfr(old), nfr(new), " video dur", dur(old, "v"), dur(new, "v"),
          " audio dur", dur(old, "a"), dur(new, "a"))
    x, y = pcm(old), pcm(new)
    n = min(len(x), len(y))
    x, y = x[:n], y[:n]
    w = np.ones(n, bool)
    w[int(6.80 * SR):int(7.80 * SR)] = False
    print(f"S2 audio v14-v13 outside 6.80-7.80 (decoded AAC): {db(y[w] - x[w], x[w]):.1f} dB;"
          f" inside: {db(y[~w] - x[~w], x[~w]):.1f} dB")
    print("S2 v14 black/freeze:", bf(new) or "none")
    old, new = A / f"S3/S3-slideshow-v5d{suf}.mp4", A / f"S3/S3-slideshow-v5e{suf}.mp4"
    print("S3 frames v5d/v5e:", nfr(old), nfr(new), " video dur", dur(old, "v"), dur(new, "v"))
    print("S3 audio stream md5 equal:", amd5(old) == amd5(new))
    print("S3 v5e black/freeze:", bf(new) or "none")

wa = A.parents[0] / "audio/S2"
import soundfile as sf
a, _ = sf.read(wa / "S2-FINAL-v12.wav", dtype="float32", always_2d=True)
b, _ = sf.read(wa / "S2-FINAL-v14.wav", dtype="float32", always_2d=True)
n = min(len(a), len(b))
w = np.ones(n, bool)
w[int(6.80 * SR):int(7.80 * SR)] = False
print(f"S2 wav v14 vs v12 (PCM): lengths {len(a)} {len(b)}; outside 6.80-7.80 {db(b[:n][w] - a[:n][w], a[:n][w]):.1f} dB")
