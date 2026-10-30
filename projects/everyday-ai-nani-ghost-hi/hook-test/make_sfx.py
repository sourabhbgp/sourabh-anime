"""Synthesized horror sounds for the hook test (no downloads, no licence needed).
Run from the repo root with the voice venv: .venv-voice/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/make_sfx.py
Writes media/sfx/hook/*.wav at 48 kHz mono.
"""
import wave
from pathlib import Path

import numpy as np

SR = 48000
out = Path(__file__).parent.parent / "media/sfx/hook"
out.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)


def t(d):
    return np.arange(int(SR * d)) / SR


def env(n, a=0.005, r=0.1):
    e = np.ones(n)
    na, nr = int(SR * a), int(SR * r)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def lp(x, cut):
    """one-pole lowpass"""
    k = np.exp(-2 * np.pi * cut / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - k) * v + k * acc
        y[i] = acc
    return y


def save(name, x, peak=0.9):
    x = x / (np.abs(x).max() + 1e-9) * peak
    with wave.open(str(out / f"{name}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    print("wrote", name, f"{len(x) / SR:.2f}s")


# room: very quiet dark room, a slow-moving filtered noise (never a looped hum)
d = 6.0
n = rng.standard_normal(int(SR * d))
room = lp(n, 300) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t(d) + 1.3))
save("room", room * env(len(room), 0.8, 0.8), 0.12)

# clock tick: a short wooden click
x = t(0.05)
tick = (np.sin(2 * np.pi * 2600 * x) * 0.6 + rng.standard_normal(len(x)) * 0.4) * np.exp(-x * 140)
save("tick", tick, 0.35)

# jump thud: a low hit with a sub drop
x = t(0.9)
f = 70 * np.exp(-x * 2.5) + 32
thud = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 4) + lp(rng.standard_normal(len(x)), 400) * np.exp(-x * 25) * 0.8
save("thud", thud, 0.85)

# static: wideband hiss with crackle, for the reel glitch
d = 1.6
s = rng.standard_normal(int(SR * d)) * 0.5
crackle = (rng.random(len(s)) > 0.997) * rng.standard_normal(len(s)) * 4
gate = np.repeat(rng.random(int(d * 40)) > 0.35, SR // 40)[: len(s)]
s = (s + crackle) * np.pad(gate, (0, len(s) - len(gate)))
save("static", s * env(len(s), 0.02, 0.15), 0.5)

# tear: a digital rip, a falling buzzy sweep with bit-crush
x = t(0.5)
f = 1800 * np.exp(-x * 6) + 60
saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
tear = np.round(saw * 6) / 6 + rng.standard_normal(len(x)) * 0.3
save("tear", tear * np.exp(-x * 5), 0.6)

# creak: slow pitch-wobbling scrape (the head tilt)
x = t(1.1)
f = 95 + 25 * np.sin(2 * np.pi * 3.1 * x) + rng.standard_normal(len(x)).cumsum() * 0.02
creak = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (rng.random(len(x)) > 0.4)
save("creak", lp(creak, 1600) * env(len(x), 0.1, 0.3), 0.4)

# stinger: a dissonant swell that cuts off on the slam
x = t(1.4)
st = sum(np.sin(2 * np.pi * fr * x * (1 + 0.02 * x)) for fr in (220, 233, 311, 466, 659))
st = st * (x / x[-1]) ** 2.5 + lp(rng.standard_normal(len(x)), 2000) * (x / x[-1]) ** 3
save("stinger", st, 0.7)

# slam: a hard impact for the face rush
x = t(1.2)
f = 120 * np.exp(-x * 8) + 40
slam = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 3) + rng.standard_normal(len(x)) * np.exp(-x * 30)
save("slam", slam, 0.95)
