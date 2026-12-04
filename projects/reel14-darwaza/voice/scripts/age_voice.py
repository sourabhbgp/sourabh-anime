"""Age a Kahani take in post (option c): the same woman, older. Tasteful, never robotic.

Usage: <aenv python> age_voice.py <in.wav> <out.wav> [--semis -1.5] [--tempo 0.93] [--trem 5.2] [--depth 0.012]
       [--breath -30]
1. Rubber Band R3 engine, formant-preserved pitch drop (an older woman's voice sits lower; her vocal tract does not
   shrink, so the formants stay) and a slightly slower tempo.
2. Tremor: a slow, uneven pitch wobble (4.5 to 6 Hz, depth about +-1.2 %) on voiced frames only, done with a
   time-varying resample (sample-exact, no chorus), plus a matching small loudness wobble. Uneven rate so it never
   sounds like an LFO.
3. Breath: soft aspiration noise (band 1.2 to 7 kHz) that follows the voice's own loudness, at --breath dB under it.
"""
import argparse, subprocess, tempfile
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000


def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f64le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float64).copy()


def save(y, p):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=y.astype(np.float64).tobytes(), check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--semis", type=float, default=-1.5)
    ap.add_argument("--tempo", type=float, default=0.93)
    ap.add_argument("--trem", type=float, default=5.2)
    ap.add_argument("--depth", type=float, default=0.012)
    ap.add_argument("--breath", type=float, default=-30.0)
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "in.wav"; rb = Path(td) / "rb.wav"
        save(load(a.inp), src)
        subprocess.run(["rubberband", "-q", "-3", "-F", "-p", str(a.semis), "-T", str(a.tempo), str(src), str(rb)],
                       check=True, capture_output=True)
        y = load(rb)
    n = len(y); t = np.arange(n) / SR
    rng = np.random.default_rng(7)
    # loudness envelope (10 ms) -> voiced-ish mask (smooth), so the tremor and breath live only inside the voice
    h = int(0.01 * SR)
    e = np.sqrt(np.convolve(y ** 2, np.ones(h) / h, mode="same")) + 1e-9
    edb = 20 * np.log10(e)
    m = np.clip((edb - (edb.max() - 30)) / 10, 0, 1)
    m = np.convolve(m, np.ones(int(0.05 * SR)) / int(0.05 * SR), mode="same")
    # uneven tremor: rate wanders 4.5..6 Hz
    rate = a.trem + 0.6 * np.sin(2 * np.pi * 0.37 * t + rng.uniform(0, 6)) + 0.3 * np.sin(2 * np.pi * 0.91 * t)
    ph = 2 * np.pi * np.cumsum(rate) / SR
    wob = np.sin(ph) * m                                    # -1..1, only where she speaks
    # pitch wobble by a time-varying read position: d(pos)/dt = 1 + depth*wob  (frequency scales by the same factor)
    pos = np.cumsum(1 + a.depth * wob) - 1
    pos = np.clip(pos, 0, n - 1)
    yt = np.interp(pos, np.arange(n), y)
    yt *= 1 + 0.06 * wob                                    # a matching small loudness wobble (shimmer)
    # breath: aspiration noise shaped like her loudness
    nz = rng.standard_normal(n)
    nz = sosfilt(butter(4, [1200, 7000], "band", fs=SR, output="sos"), nz)
    env = np.convolve(np.abs(yt), np.ones(int(0.02 * SR)) / int(0.02 * SR), mode="same")
    nz = nz / (np.sqrt(np.mean(nz ** 2)) + 1e-12) * env * 10 ** (a.breath / 20) * 1.4
    out = yt + nz
    out *= 10 ** (-1.0 / 20) / max(1e-9, np.abs(out).max()) if np.abs(out).max() > 0.89 else 1.0
    save(out, a.out)
    print(f"{a.out}: {n / SR:.2f} s, pitch {a.semis:+.1f} st (formants kept), tempo x{a.tempo}, "
          f"tremor {a.trem} Hz +-{a.depth * 100:.1f} %, breath {a.breath} dB")


if __name__ == "__main__":
    main()
