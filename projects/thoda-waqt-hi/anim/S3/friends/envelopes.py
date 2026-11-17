"""The friends' voices on the S3 clock, DRY, per speaker: the murmur take (audio/S3/takes/murmur-1.mp3) cut and placed
exactly as audio/S3/mix_s3.py places it (murmur(a, b, ..., at, fi, fo)), split by speaker turns of the take
(B tells, A laughs; turn edges from the take's loudness gaps). Returns per 24 fps scene frame the level in dB.
The mix adds an outdoor reverb tail; the mouths follow the dry voice (no flapping on the tail)."""
import subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
MUR = PROJ / "audio/S3/takes/murmur-1.mp3"
SR, FPS, TOTAL = 16000, 24, 45.6
# the take's turns (s in the take): B1 0.04-4.9, A1 5.25-8.29, B2 8.62-11.80, A2 11.80-14.08, B3 14.5-17.71, ...
TURNS = {"B": [(0.0, 5.1), (8.45, 11.80), (14.3, 17.9), (19.8, 23.3)],
         "A": [(5.1, 8.45), (11.80, 14.3), (17.9, 19.8), (23.3, 27.44)]}
# mix_s3.py's murmur() calls: (a, b, at, fade in, fade out); at in the S3 clock (SH included)
PLACED = [(0.04, 2.30, 19.90, 0.3, 0.5), (6.00, 7.20, 21.70, 0.05, 0.4), (9.90, 12.25, 29.12, 0.3, 0.5),
          (12.25, 14.10, 31.47, 0.02, 0.9), (14.49, 18.00, 42.00, 0.6, 0.8)]


def _take():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(MUR), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def tracks():
    x = _take()
    out = {w: np.zeros(int(TOTAL * SR) + SR, np.float32) for w in TURNS}
    for a, b, at, fi, fo in PLACED:
        seg = x[int(a * SR):int(b * SR)].copy()
        n = len(seg)
        g = np.ones(n, np.float32)
        ni, no = int(fi * SR), int(fo * SR)
        if ni:
            g[:ni] = np.linspace(0, 1, ni)
        if no:
            g[-no:] *= np.linspace(1, 0, no)
        seg *= g
        t_src = a + np.arange(n) / SR
        for w, turns in TURNS.items():
            m = np.zeros(n, bool)
            for t0, t1 in turns:
                m |= (t_src >= t0) & (t_src < t1)
            i0 = int(at * SR)
            out[w][i0:i0 + n] += seg * m
    return out


def levels():
    """{who: dB per 24 fps scene frame}"""
    hop = SR // FPS
    res = {}
    for w, y in tracks().items():
        n = int(TOTAL * FPS)
        res[w] = np.array([20 * np.log10(np.sqrt(np.mean(y[i * hop:(i + 1) * hop] ** 2)) + 1e-9) for i in range(n)])
    return res


if __name__ == "__main__":
    L = levels()
    for lo, hi in [(19.6, 22.8), (29.0, 34.2), (41.8, 45.6)]:
        for w in "BA":
            row = " ".join(f"{max(v, -60):4.0f}" for v in L[w][round(lo * 24):round(hi * 24)])
            print(f"{w} {lo:5.2f}: {row}")
