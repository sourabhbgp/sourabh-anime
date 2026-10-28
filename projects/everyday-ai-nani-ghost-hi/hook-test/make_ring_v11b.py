"""Hook v11b: three ringtone candidates (Sourabh on v11.0: not the marimba; ring longer, several cycles over his face).
Each is a real CC0 file from media/sfx/hook-v11/ring/src (see SOURCES.md): its first ring burst, trimmed to ON s
(cut at a zero crossing, 8 ms fade-out; the attack untouched), then OFF s of digital silence (the mix's room tone
fills it), repeated N times at the same level. The rise over the cycles is done in the mix (SOUND-v11.md).
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_ring_v11b.py
"""
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile

SR = 48000
R = Path(__file__).resolve().parent.parent / "media/sfx/hook-v11/ring"
ON, OFF, N = 1.0, 0.5, 8
# name -> (source file, burst start s in the source)
C = {"ring_a_synth_trill.wav": ("ring_synth_383439.ogg", 0.0),
     "ring_b_old_digital.wav": ("ring_old_digital_828203.ogg", 0.01),
     "ring_c_cordless_close.wav": ("ring_cordless_close_369846.ogg", 1.39)}


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "src" / f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


for name, (src, t0) in C.items():
    x = load(src)
    i0 = int(t0 * SR)
    # start on the first sample above -40 dB of the burst's peak so the attack is the file's own
    b = x[i0:i0 + int(ON * SR) + SR // 10]
    i0 += int(np.argmax(np.abs(b) > np.abs(b).max() * 0.01))
    end = i0 + int(ON * SR)
    zc = np.where(np.diff(np.signbit(x[end - 480:end + 480])))[0]
    end = end - 480 + (zc[np.argmin(np.abs(zc - 480))] if len(zc) else 480)
    burst = x[i0:end].copy()
    nf = int(0.008 * SR)
    burst[-nf:] *= np.linspace(1, 0, nf)
    cyc = np.concatenate([burst, np.zeros(int(OFF * SR))])
    y = np.tile(cyc, N)
    y = y / np.abs(y).max() * 10 ** (-1 / 20)
    wavfile.write(R / name, SR, (y * 2 ** 31).astype(np.int32))
    print(f"wrote {name}: burst {len(burst) / SR:.2f} s + {OFF} s gap x {N} = {len(y) / SR:.1f} s")
