"""Hook v11: our own phone ringtones (synthesized; a ringtone is an electronic sound, so this is allowed for the ring
only). No commercial melody is used or imitated (not Nokia, not iPhone Opening/Marimba, not Samsung Over the Horizon).

ring_marimba.wav: an original 6-note marimba-like phrase (modal synthesis, 1:3.9:9.2 bar partials, mallet click),
  the "modern smartphone" sound; one cycle = 1.6 s phrase + 0.4 s gap, 6 cycles.
ring_trill.wav: a generic electronic phone trill (two tones 1.2/1.5 kHz alternating at 16 Hz), 1 s on, 1 s off.
Both: 48 kHz mono 24-bit, attack under 5 ms, energy in 0.5 to 4 kHz (phone-speaker band), peak normalised to -1 dBFS.
Run from the repo root: .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_ring_v11.py
"""
from pathlib import Path

import numpy as np
from scipy.io import wavfile

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "media/sfx/hook-v11"
rng = np.random.default_rng(11)


def note(f, dur=0.6, vel=1.0):
    t = np.arange(int(dur * SR)) / SR
    x = np.zeros_like(t)
    for ratio, amp, tau in [(1.0, 1.0, 0.35), (3.93, 0.45, 0.09), (9.2, 0.18, 0.03)]:
        if f * ratio < SR / 2.2:
            x += amp * np.sin(2 * np.pi * f * ratio * t) * np.exp(-t / tau)
    click = rng.standard_normal(len(t)) * np.exp(-t / 0.002) * 0.25  # mallet contact, ~2 ms
    x += click
    x *= np.clip(t / 0.002, 0, 1)  # 2 ms attack: sharp, no click from a hard step
    return x * vel


def midi(n):
    return 440 * 2 ** ((n - 69) / 12)


def marimba():
    # original phrase (E-flat major-ish, our own): 6 hits over 1.6 s, then 0.4 s gap
    seq = [(0.00, 75, 1.0), (0.18, 82, 0.8), (0.36, 79, 0.85), (0.54, 87, 0.9),
           (0.90, 84, 0.8), (1.08, 82, 0.85)]
    cyc = np.zeros(int(2.0 * SR))
    for t0, n, v in seq:
        x = note(midi(n), 0.7, v)
        i = int(t0 * SR)
        cyc[i:i + len(x)] += x[: len(cyc) - i]
    return np.tile(cyc, 6)


def trill():
    t = np.arange(int(1.0 * SR)) / SR
    sel = (np.floor(t * 32) % 2).astype(bool)  # alternate every 1/32 s = 16 Hz pair rate
    ph = np.cumsum(np.where(sel, 1500.0, 1200.0)) / SR
    on = np.sign(np.sin(2 * np.pi * ph)) * 0.5 + np.sin(2 * np.pi * ph) * 0.5  # bright, square-ish
    env = np.clip(t / 0.003, 0, 1) * np.clip((1.0 - t) / 0.005, 0, 1)
    cyc = np.concatenate([on * env, np.zeros(SR)])
    return np.tile(cyc, 6)


def save(name, x):
    x = x / np.abs(x).max() * 10 ** (-1 / 20)
    wavfile.write(OUT / name, SR, (x * 2 ** 31).astype(np.int32))
    print("wrote", OUT / name, f"{len(x) / SR:.1f} s")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    save("ring_marimba.wav", marimba())
    save("ring_trill.wav", trill())
