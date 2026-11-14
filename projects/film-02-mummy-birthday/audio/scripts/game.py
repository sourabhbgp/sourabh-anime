#!/usr/bin/env python3
"""Our own game audio (no real game recorded): a battle game for his room and a lighter phone game for the hall.
Synthesized with numpy, seeded, every bar varied (no loop is repeated sample for sample).
Writes src/synth/:
  game-pc-music.wav    90 s  tense electronic bed: pulse bass, dark pad, hats, a sparse lead; bars vary
  game-phone-music.wav 30 s  lighter, brighter mobile-game bed (his phone, the hall), bars vary
  game-shot-{1..6}.wav       gun shots (noise crack + low thump + short tail), each different
  game-hit.wav               hit marker tick
  game-beep.wav              the low-health / respawn beep that pulls him back (S5-11)
  game-elim.wav              a soft falling 'eliminated' tone (S7-05, heard muffled)"""
import os, sys
import numpy as np
from scipy.signal import butter, sosfilt, lfilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SR, AUDIO, write

OUT = os.path.join(AUDIO, "src/synth/")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(20261114)


def lp(x, f, o=2):
    return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)


def hp(x, f, o=2):
    return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)


def env_adsr(n, a, d, s, r):
    a, d, r = int(a * SR), int(d * SR), int(r * SR)
    e = np.full(n, s)
    e[:a] = np.linspace(0, 1, max(a, 1))[:a]
    e[a:a + d] = np.linspace(1, s, max(d, 1))[:len(e[a:a + d])]
    if r > 0:
        e[-r:] *= np.linspace(1, 0, r)
    return e


def saw(f, n, phase=0.0):
    t = np.arange(n) / SR
    return 2 * ((f * t + phase) % 1.0) - 1


def note(f, dur, kind="saw", a=0.005, d=0.08, s=0.6, r=0.05, det=0.0):
    n = int(dur * SR)
    if kind == "saw":
        x = saw(f, n) + (saw(f * (1 + det), n, 0.3) if det else 0)
    elif kind == "sq":
        t = np.arange(n) / SR
        x = np.sign(np.sin(2 * np.pi * f * t))
    else:
        t = np.arange(n) / SR
        x = np.sin(2 * np.pi * f * t)
    return x * env_adsr(n, a, d, s, r)


def mtof(m):
    return 440 * 2 ** ((m - 69) / 12)


def pc_music(seconds=90.0, bpm=128):
    beat = 60 / bpm
    n = int(seconds * SR)
    bass = np.zeros(n); pad = np.zeros(n); hats = np.zeros(n); lead = np.zeros(n); kick = np.zeros(n)
    roots = [40, 40, 43, 38, 40, 45, 43, 38]          # E2 E2 G2 D2 E2 A2 G2 D2: one bar each
    bar = 4 * beat
    nb = int(seconds / bar) + 1
    for b in range(nb):
        t0 = b * bar
        r = roots[b % len(roots)] + (12 if rng.random() < 0.08 else 0)
        # pulse bass: 8ths, some 16th fills, accents vary by bar
        for k in range(8):
            if rng.random() < 0.07:
                continue
            f = mtof(r + (7 if (k == 6 and rng.random() < 0.4) else 0))
            x = lp(note(f, beat / 2 * 0.9, "saw", d=0.06, s=0.35, det=0.004), 420 + 200 * rng.random())
            i = int((t0 + k * beat / 2) * SR); j = min(n, i + len(x))
            if i < n: bass[i:j] += x[:j - i] * (0.9 if k % 2 == 0 else 0.6)
        # kick on beats 1 and 3 (soft, round)
        for k in (0, 2):
            m = int(0.25 * SR); tt = np.arange(m) / SR
            x = np.sin(2 * np.pi * (45 + 80 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
            i = int((t0 + k * beat) * SR); j = min(n, i + m)
            if i < n: kick[i:j] += x[:j - i]
        # hats: 16ths with random velocity and gaps
        for k in range(16):
            if rng.random() < 0.25:
                continue
            m = int(0.04 * SR)
            x = hp(rng.standard_normal(m), 7000) * np.exp(-np.arange(m) / SR * 90)
            i = int((t0 + k * beat / 4) * SR); j = min(n, i + m)
            if i < n: hats[i:j] += x[:j - i] * (0.3 + 0.4 * rng.random()) * (1.3 if k % 4 == 2 else 1)
        # dark pad: minor triad on the root, one per bar, slowly filtered
        tri = [r + 12, r + 15, r + 19]
        x = sum(note(mtof(m), bar, "saw", a=0.4, d=0.3, s=0.8, r=0.4, det=0.006) for m in tri)
        x = lp(x, 900 + 500 * np.sin(b * 0.7) ** 2)
        i = int(t0 * SR); j = min(n, i + len(x))
        if i < n: pad[i:j] += x[:j - i]
        # sparse lead every other bar: a short minor figure, varied
        if b % 2 == 1 and rng.random() < 0.8:
            fig = rng.choice([[0, 3, 7, 10], [12, 10, 7, 3], [7, 10, 12, 15], [3, 2, 0, -2]])
            for q, iv in enumerate(fig):
                x = lp(note(mtof(r + 24 + iv), beat * 0.45, "sq", d=0.05, s=0.3), 2600)
                i = int((t0 + 2 * beat + q * beat / 2) * SR); j = min(n, i + len(x))
                if i < n: lead[i:j] += x[:j - i]
    mix = 0.30 * bass + 0.55 * kick + 0.10 * hats + 0.07 * pad + 0.05 * lead
    st = np.stack([mix + 0.02 * np.roll(pad, 300), mix + 0.02 * np.roll(pad, -300)], 1)
    return st / np.abs(st).max() * 0.7


def phone_music(seconds=30.0, bpm=112):
    beat = 60 / bpm
    n = int(seconds * SR)
    x = np.zeros(n)
    scale = [0, 2, 4, 7, 9, 12, 14, 16]
    root = 64
    t = 0.0
    while t < seconds - 0.3:
        dur = beat / 2 * rng.choice([1, 1, 1, 2])
        if rng.random() > 0.15:
            m = root + rng.choice(scale)
            y = lp(note(mtof(m), dur * 0.8, "sq", d=0.04, s=0.4, r=0.03), 3200)
            i = int(t * SR); j = min(n, i + len(y)); x[i:j] += 0.25 * y[:j - i]
        t += dur
    # soft bass on beats
    for b in range(int(seconds / beat)):
        m = [40, 40, 45, 43][(b // 4) % 4] + 12
        y = lp(note(mtof(m), beat * 0.8, "saw", d=0.1, s=0.3), 500)
        i = int(b * beat * SR); j = min(n, i + len(y)); x[i:j] += 0.25 * y[:j - i]
    st = np.stack([x, np.roll(x, 120)], 1)
    return st / np.abs(st).max() * 0.6


def shot(seed):
    r = np.random.default_rng(seed)
    m = int(0.45 * SR); t = np.arange(m) / SR
    crack = hp(r.standard_normal(m), 1500 + 800 * r.random()) * np.exp(-t * (60 + 30 * r.random()))
    body = lp(r.standard_normal(m), 900) * np.exp(-t * 18)
    thump = np.sin(2 * np.pi * (70 + 40 * np.exp(-t * 40)) * t) * np.exp(-t * 22)
    tail = lp(r.standard_normal(m), 2500) * np.exp(-t * 7) * 0.12
    x = 0.8 * crack + 0.9 * body + 0.9 * thump + tail
    x = np.tanh(x * 1.6)
    st = np.stack([x, np.roll(x, int(r.integers(10, 60)))], 1)
    return st / np.abs(st).max() * 0.9


def simple(kind):
    if kind == "hit":
        m = int(0.08 * SR); t = np.arange(m) / SR
        x = np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 60) + 0.3 * hp(rng.standard_normal(m), 5000) * np.exp(-t * 120)
    elif kind == "beep":
        m = int(0.16 * SR); t = np.arange(m) / SR
        x = np.sign(np.sin(2 * np.pi * 880 * t)) * env_adsr(m, 0.004, 0.02, 0.7, 0.03)
        x = lp(x, 3500)
    else:  # elim: soft falling tone
        m = int(0.9 * SR); t = np.arange(m) / SR
        f = 660 * np.exp(-t * 1.2)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_adsr(m, 0.01, 0.2, 0.6, 0.4)
    st = np.stack([x, x], 1)
    return st / np.abs(st).max() * 0.8


write(OUT + "game-pc-music.wav", pc_music())
write(OUT + "game-phone-music.wav", phone_music())
for i in range(1, 7):
    write(OUT + f"game-shot-{i}.wav", shot(100 + i))
for k in ("hit", "beep", "elim"):
    write(OUT + f"game-{k}.wav", simple(k))
print("game audio written to", OUT)
