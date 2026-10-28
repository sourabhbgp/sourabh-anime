"""Hook v11.3: single barefoot steps on tile and a second glass clink, cut from CC0 recordings (SOURCES.md).
steps/step_01..06.wav (pick): one barefoot step each from qdo's barefoot-on-ceramic-tiles take (Freesound 530579):
  a soft skin-and-weight thud, spectral centre 1.2 to 2.5 kHz. steps/alt_slap_01..06.wav: the same cut from
  SpliceSound's slow barefoot-on-tile take (Freesound 197403): a sharper slap, centre 8 to 10 kHz (earshot hears it as
  "high heels", so it is the alternate). Each: 0.03 s before the step's peak to 0.42 s after, 2 ms fade-in, 40 ms
  fade-out, highpass 80 Hz, peak -6 dBFS (the mix sets levels).
ring/bangles_clink_far.wav: one clink from _lourii's glass-bead/crystal bracelets (Freesound 491749) at 3.76 s.
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_steps_v11.py
"""
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
H = Path(__file__).resolve().parent.parent / "media/sfx/hook-v11"
STEPS = {"step": ("steps_ceramic_530579.ogg", [17.62, 18.35, 23.53, 51.14, 57.68, 66.27, 12.62, 13.53, 16.93, 36.45, 57.35, 58.5, 65.68, 66.83]),
         "alt_slap": ("steps_tile_slow_197403.ogg", [0.87, 1.94, 2.49, 4.07, 9.47, 12.63])}  # step peaks (s)


def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def cut(x, t, pre, post, fo):
    y = x[int((t - pre) * SR):int((t + post) * SR)].copy()
    y[:96] *= np.linspace(0, 1, 96)
    n = int(fo * SR)
    y[-n:] *= np.linspace(1, 0, n)
    return y


def save(p, y, peak=-6.0):
    y = y / np.abs(y).max() * 10 ** (peak / 20)
    wavfile.write(p, SR, (y * 2 ** 31).astype(np.int32))
    print("wrote", p.relative_to(H), f"{len(y) / SR:.2f} s")


for prefix, (src, times) in STEPS.items():
    x = sosfilt(butter(2, 80, "highpass", fs=SR, output="sos"), load(H / "steps/src" / src))
    for i, t in enumerate(times, 1):
        save(H / f"steps/{prefix}_{i:02d}.wav", cut(x, t, 0.03, 0.42, 0.04))
b = load(H / "ring/src/bracelets_491749.ogg")
save(H / "ring/bangles_clink_far.wav", cut(b, 3.76, 0.05, 0.45, 0.08))
