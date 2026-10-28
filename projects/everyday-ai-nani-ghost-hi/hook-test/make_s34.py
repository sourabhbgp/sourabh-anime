"""S3 / S4 working sounds (SOUND-s34.md): CC0 extracts at 48 kHz 24-bit from media/sfx/s34/src (SOURCES.md), each with
handles, 20 ms fades (the phone buzz is the hook's own phone: ../hook-v11/ring/vibrate_pulse.wav); the earbud leak and the buzz through the blanket are filtered here, the rest is raw (the mix
sets levels, pan and room).
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_s34.py
"""
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
D = Path(__file__).resolve().parent.parent / "media/sfx/s34"
V11 = D.parent / "hook-v11"

# name: (source, start s, end s, filter or None)
CUTS = {
    "s3_colony_afternoon.wav": (D / "src/fs-398860_7631926.ogg", 8.0, 12.5, None),
    "s3_kids_far.wav": (D / "src/fs-634978_7891112.ogg", 20.0, 24.5, None),
    "s3_cracker_far.wav": (V11 / "crackers_diwali.wav", 191.9, 193.4, ("lowpass", 3000)),
    "s3_earbud_leak.wav": (D / "src/fs-655615_13228046.ogg", 30.0, 34.5, ("bandpass", (1500, 6000))),
    "s4_crickets_far.wav": (D / "src/fs-130412_2373374.ogg", 20.0, 25.0, None),
    "s4_cricket_close.wav": (D / "src/fs-467099_1661766.ogg", 95.0, 100.0, ("highpass", 2000)),
    "s4_neem_breeze.wav": (D / "src/fs-864398_15375955.ogg", 26.0, 31.0, None),
    "s4_dog_far.wav": (D / "src/fs-698258_1661766.ogg", 102.7, 104.4, ("lowpass", 2500)),
    "s4_wick_catch.wav": (D / "src/fs-464099_8644110.ogg", 3.30, 4.70, None),  # alternate (weak match)
    "s4_wick_catch_alt.wav": (D / "src/fs-398448_3438463.ogg", 0.0, 0.8, None),  # pick: a flame catching, no strike
}


def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


for name, (src, a, b, flt) in CUTS.items():
    x = load(src)[int(a * SR):int(b * SR)].copy()
    if flt:
        kind, f = flt
        x = sosfilt(butter(4, f, kind, fs=SR, output="sos"), x)
    n = int(0.02 * SR)
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    wavfile.write(D / name, SR, (x / max(1.0, np.abs(x).max() / 0.89) * 2 ** 31).astype(np.int32))
    print(f"wrote {name} {len(x) / SR:.2f} s, peak {20 * np.log10(np.abs(x).max() + 1e-12):.1f} dBFS")
