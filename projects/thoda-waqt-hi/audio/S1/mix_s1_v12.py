"""Thoda Waqt S1 audio for motion v12 (worker qa1, 2026-11-17; anim/JOIN/QA-S1-S5.md items A2 and A5).

extend_cut_s1.py's mix (S1-FINAL-space-cut3642, kept) with exactly two changes, everything else the same stems and the
same master chain (+11.42 dB, 4x-oversampled limiter at -1.9 dBFS):
  A2  the girl's first line (0.35 to 2.40) +3 dB on the voice stem, 40 ms ramps on each side; the limiter re-limits.
  A5  the rain bed (both rain stems: the space rain and the main rain) -2 dB high shelf above 8 kHz (ffmpeg highshelf,
      f 8000, Q 0.707), so the phone hiss is softer.
Writes the v12 stem set (the join's scene1_nomusic reads it):
  stems-S1-FINAL-space-v12/{voice,rain,fx,music}.wav   (fx and music copied unchanged)
  stems/rain-v12.wav                                   (the main rain with the shelf)
and S1-FINAL-space-cut3642-v12.wav (the scene mix muxed onto S1-motion-v12).
Null test (--null): the v12 chain with A2 and A5 switched off rebuilds S1-FINAL-space-cut3642.wav sample-exact, and
the v12 mix with only A5 switched off differs from it only around 0.35 to 2.4 (residual reported per second).
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S1/mix_s1_v12.py [--null]
"""
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 48000
GAIN_DB = 11.42
OLD, NEW, G, X = 34.67, 36.42, 0.80, 0.3
RIDE = (0.35, 2.40, 3.0, 0.04)          # A2: start, end, dB, ramp
SHELF = "highshelf=f=8000:g=-2:t=q:w=0.707"   # A5
SPACE = HERE / "stems-S1-FINAL-space"
OUT_STEMS = HERE / "stems-S1-FINAL-space-v12"


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f",
                                         "f32le", "-"], capture_output=True, check=True).stdout,
                         np.float32).reshape(-1, 2).copy()


def write(p, x, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", codec, str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def shelf(x):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                                         "-af", SHELF, "-f", "f32le", "-"], input=np.ascontiguousarray(x).tobytes(),
                                        capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def ride(v):
    a, b, db, r = RIDE
    t = np.arange(len(v)) / SR
    up = np.clip((t - (a - r)) / r, 0, 1) * np.clip(((b + r) - t) / r, 0, 1)
    g = 10 ** (db * up / 20)
    return (v * g[:, None]).astype(np.float32)


def mix(a2=True, a5=True):
    S = {k: load(SPACE / f"{k}.wav") for k in ["voice", "rain", "fx", "music"]}
    N = len(S["music"])
    main = np.zeros((N, 2), np.float32)
    m = load(HERE / "stems" / "rain.wav")[:N]
    if a5:
        S["rain"] = shelf(S["rain"])
        m = shelf(m)
    if a2:
        S["voice"] = ride(S["voice"])
    main[:len(m)] = m * G
    tail = np.zeros((N, 2), np.float32)
    d = int(round((NEW - OLD) * SR))
    tail[d:] = S["rain"][:N - d]
    t = np.arange(N) / SR

    def ramp(lo, hi):
        return np.clip((t - lo) / (hi - lo), 0, 1) ** 0.5

    w_in, w_out = ramp(OLD - X - 0.1, OLD - 0.1), ramp(NEW - 0.1, NEW - 0.1 + X)
    rain = S["rain"] * (1 - w_in)[:, None] + main * (w_in * (1 - w_out))[:, None] + tail * (w_in * w_out)[:, None]
    x = S["voice"] + rain + S["fx"] + S["music"]
    x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
    x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    pre = HERE / "_premix_v12.wav"
    out = HERE / "_mix_v12.wav"
    write(pre, x)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={GAIN_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:"
                    "level=0,aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
    pre.unlink()
    y = load(out)
    return y, out, S, m


def main():
    ref = load(HERE / "S1-FINAL-space-cut3642.wav")
    if "--null" in sys.argv:
        y0, p0, *_ = mix(False, False)
        print("A2/A5 off vs cut3642: max abs diff", float(np.abs(y0[:len(ref)] - ref[:len(y0)]).max()))
        y1, p1, *_ = mix(True, False)
        n = min(len(y1), len(ref))
        for s in range(int(n / SR) + 1):
            a, b = s * SR, min(n, (s + 1) * SR)
            dd = y1[a:b] - ref[a:b]
            r = 20 * np.log10(np.sqrt(np.mean(dd ** 2)) / (np.sqrt(np.mean(ref[a:b] ** 2)) + 1e-12) + 1e-12)
            print(f"  A2 only, second {s}: residual {r:.1f} dB")
        p0.unlink(missing_ok=True)
        p1.unlink(missing_ok=True)
        return
    y, p, S, m = mix(True, True)
    final = HERE / "S1-FINAL-space-cut3642-v12.wav"
    p.rename(final)
    OUT_STEMS.mkdir(exist_ok=True)
    write(OUT_STEMS / "voice.wav", S["voice"])
    write(OUT_STEMS / "rain.wav", S["rain"])
    for k in ("fx", "music"):
        shutil.copyfile(SPACE / f"{k}.wav", OUT_STEMS / f"{k}.wav")
    write(HERE / "stems" / "rain-v12.wav", m)
    print("wrote", final, OUT_STEMS, HERE / "stems" / "rain-v12.wav")


if __name__ == "__main__":
    main()
