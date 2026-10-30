"""Hook v11.2 ring set (taste review v11.0 section 2.3): a RECORDED classic telephone bell, in the double-ring
cadence "trrring trrring" (0.4 s ring, 0.2 s gap, 0.4 s ring, 0.8 s gap = 1.8 s cycle, so the cut 2.0 s after the light lands 0.2 s into ring 3), plus the phone's vibration
buzz and the optional glass-bangle clink. Sources: media/sfx/hook-v11/ring/src (Freesound CC0, see SOURCES.md).

Each double ring takes two DIFFERENT 0.4 s pieces of one continuous bell burst (so no ring is a copy of the one
before), each starting on a bell strike (the file's own attack), ending with a 25 ms damp (a bell's clapper
stopping). 4 cycles = 7.2 s, peak -1 dBFS. The level rise over the rings is done in the mix (SOUND-v11.md).
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_ring_v11c.py
"""
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile

SR = 48000
R = Path(__file__).resolve().parent.parent / "media/sfx/hook-v11/ring"
RING, GAP1, GAP2, CYCLES = 0.4, 0.2, 0.8, 4
# name -> (source, start of a continuous bell burst in the source, s)
BELLS = {"bell_a_room.wav": ("bell_room_483331.ogg", 0.32),
         "bell_b_oma.wav": ("bell_oma_509743.ogg", 0.0),
         "bell_c_we500.wav": ("bell_we500_456433.ogg", 7.27)}


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "src" / f), "-ac", "1", "-ar", str(SR), "-f", "f32le",
                          "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def strike_start(x, t):
    """first sample at or after t where the bell is at 30% of its local peak (a strike), so the attack is the file's"""
    i = int(t * SR)
    w = np.abs(x[i:i + SR // 4])
    return i + int(np.argmax(w > w.max() * 0.3))


def piece(x, i):
    p = x[i:i + int(RING * SR)].copy()
    n = int(0.025 * SR)
    p[-n:] *= np.linspace(1, 0, n)
    p[:48] *= np.linspace(0, 1, 48)  # 1 ms: no click, the strike stays sharp
    return p


def save(name, y, peak_db=-1.0):
    y = y / np.abs(y).max() * 10 ** (peak_db / 20)
    wavfile.write(R / name, SR, (y * 2 ** 31).astype(np.int32))
    print(f"wrote {name}: {len(y) / SR:.2f} s")


for name, (src, t0) in BELLS.items():
    x = load(src)
    a = strike_start(x, t0)
    b = strike_start(x, t0 + 0.9)  # a second, different piece of the same burst
    cyc = np.concatenate([piece(x, a), np.zeros(int(GAP1 * SR)), piece(x, b), np.zeros(int(GAP2 * SR))])
    save(name, np.tile(cyc, CYCLES))

# vibration buzz on a soft surface: one pulse (0.55 s) and a run of pulses for under the bell
v = load("vibrate_soft_69585.ogg")
from scipy.signal import butter, sosfilt  # noqa: E402
v = sosfilt(butter(4, 120, "highpass", fs=SR, output="sos"), v)  # lows below 120 Hz cut (review 2.3)
save("vibrate_pulse.wav", v[int(0.03 * SR):int(0.62 * SR)] * np.r_[np.ones(int(0.56 * SR)), np.linspace(1, 0, int(0.03 * SR))][:int(0.59 * SR)])
save("vibrate_run.wav", v[int(0.03 * SR):int(9.0 * SR)])

# glass bangles (churaa), one clink, trimmed and dry
g = load("bangles_churaa_646777.ogg")
save("bangles_clink.wav", g[int(0.05 * SR):int(0.80 * SR)] * np.r_[np.ones(int(0.70 * SR)), np.linspace(1, 0, int(0.05 * SR))][:int(0.75 * SR)])
