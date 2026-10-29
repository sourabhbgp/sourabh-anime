"""full-audio-v4 (no music): full-audio-v3 + this session's approved audio.
  - S8 "Kaun...? ...Kaun...?" (out/kaun/full-audio-v3-kaun-c.wav: s8-audio-v5-kaun-c spliced at 97.1343 x0.888)
  - S4 -> S5 sound bridge: S4's hollow far crickets (s4-audio-v2 3.8 to 5.0 s) 1.2 s under S5's start (45.1667), fading
  - S11 = out/bachcho/s11-audio-g1.wav ("Bachcho...", shorter pause before "aur follow karo", the fading second laugh)
    from 139.68 (old S11 13.05 s -> 13.39 s; the reel ends 153.07)
  - item 6: the 0.55 s digital zero inside S11 (before Nani's swell) filled with a very low dark room tone
  - any digital-zero run over 0.1 s inside the reel (not the hook's or S7's intended silences) reported
Writes out/full-audio-v4.wav (int32, 48 kHz).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/audio_full_v4.py
"""
from pathlib import Path

import numpy as np
from scipy.io import wavfile

P = Path(__file__).resolve().parents[2]
SR, S4S5, S11 = 48000, 45.1667, 140.68  # S10 +1.0 s (the sit hold)


def rd(f):
    _, x = wavfile.read(P / f)
    k = x.dtype.kind
    x = x.astype(np.float64) / (2.0 ** 31 if k == "i" else 1.0)
    return x if x.ndim == 2 else np.stack([x, x], 1)


a = rd("out/kaun/full-audio-v3-kaun-c.wav")
s4 = rd("out/s4-audio-v2.wav")
# sound review #5: S4's crickets came in 10 dB hot on the dissolve and shrill (3-6 kHz): S4 rebuilt from its stem with a
# 0.8 s rise (from 30%), -4 dB up to the wick moment (back to 0 dB by 3.4 s), a 3 dB cut at 4.5 kHz
from scipy.signal import iirpeak, lfilter  # noqa: E402
_b, _a = iirpeak(4500, 1.2, fs=SR)
s4eq = s4 - 0.29 * lfilter(_b, _a, s4, axis=0)  # -3 dB at 4.5 kHz
t4 = np.arange(len(s4eq)) / SR
g4 = np.interp(t4, [0, 0.8, 3.2, 3.4, 99], [0.3, 10 ** (-4 / 20), 10 ** (-4 / 20), 1.0, 1.0])
k4 = 1927824  # S4 stem position in the base (sample-exact: 40.163 s, measured by correlation 1.0)
a[k4:k4 + len(s4eq)] = s4eq * g4[:, None]
# Sourabh 2026-10-30: he is not using his phone in S5: Mummy's "Phone rakho," (56.38-57.62) is replaced by the room
# tone just before her line (54.95-56.35, its last 1.24 s), 40 ms crossfades; her line is now "So jao. Kal Diwali hai."
c0, c1, xf = int(56.38 * SR), int(57.62 * SR), int(0.04 * SR)
fill = a[c0 - (c1 - c0) - int(0.03 * SR):c0 - int(0.03 * SR)].copy()
w = np.ones(c1 - c0)
w[:xf], w[-xf:] = np.linspace(0, 1, xf), np.linspace(1, 0, xf)
a[c0:c1] = a[c0:c1] * (1 - w)[:, None] + fill * w[:, None]
# sound review #7: the S6 phone bell was louder than the hit: -2.5 dB over the rings (70.15 to 73.55, 0.1 s ramps)
k0, k1, r = int(70.15 * SR), int(73.55 * SR), int(0.1 * SR)
gb = np.full(k1 - k0, 10 ** (-2.5 / 20))
gb[:r], gb[-r:] = np.linspace(1, gb[0], r), np.linspace(gb[0], 1, r)
a[k0:k1] *= gb[:, None]
tail = s4[int(3.8 * SR):int(5.0 * SR)]
i = int(round(S4S5 * SR))
# QA full-v4 B#1: the tail came in 12 dB over S4's dying end in one sample (a tick): matched to the level of S4's last
# 0.2 s, a 60 ms fade in, then the fade out
_rms = lambda y: np.sqrt((y ** 2).mean()) + 1e-12  # noqa: E731
tail = tail * min(1.0, _rms(a[i - int(0.2 * SR):i]) / _rms(tail[:int(0.2 * SR)]))
env = np.linspace(1, 0, len(tail)) ** 1.5
env[:int(0.06 * SR)] *= np.linspace(0, 1, int(0.06 * SR))
a[i:i + len(tail)] += tail * env[:, None]
# QA full-v4 B#3: the slams and the hit are meant to be the loudest moments; Mummy's tired "Phone rakho, so jao. Kal
# Diwali hai." (S5) peaked as loud as the hit: her line 3 dB down (0.12 s ramps)
k0, k1, r = int(56.28 * SR), int(59.95 * SR), int(0.12 * SR)
g = np.full(k1 - k0, 10 ** (-3 / 20))
g[:r], g[-r:] = np.linspace(1, g[0], r), np.linspace(g[0], 1, r)
a[k0:k1] *= g[:, None]
# Sourabh on full-v4: S9 has ONE stammered "Nani...?" (nani3-b) and the zip 6 dB down (media/voice/s910/mix_s910_v3.py)
s910 = rd("out/s910-audio-v3-nani3-b.wav")
j9 = int(round(113.244333 * SR))
a[j9:j9 + len(s910)] = s910[:len(a) - j9]
s11 = rd("out/bachcho/s11-audio-g1.wav")
j = int(round(S11 * SR))
a = np.concatenate([a[:j], s11])
# item 6: S11 has 0.55 s of digital zero between the narrator and Nani's swell (144.58 to 145.13): a very low dark
# room tone (filtered noise, about -66 dBFS RMS, 80 ms fades) from 144.48 to 145.23 so the reel never drops to zero there
from scipy.signal import butter, sosfilt  # noqa: E402
rng = np.random.default_rng(7)
_bp = butter(2, [60, 400], "bandpass", fs=SR, output="sos")
# QA full-v4 C#7: also the black beat before S9 (S8's black, about -110 dBFS) gets the same floor
for t0, t1 in ((S11 + 4.80, S11 + 5.55), (112.83, 113.30)):  # (S11-relative: before Nani's swell)
    n0, n1 = int(t0 * SR), int(t1 * SR)
    nz = sosfilt(_bp, rng.normal(0, 1, (n1 - n0, 2)), axis=0)
    nz *= 10 ** (-66 / 20) / np.sqrt((nz ** 2).mean())
    f = int(0.08 * SR)
    env = np.ones(n1 - n0)
    env[:f], env[-f:] = np.linspace(0, 1, f), np.linspace(1, 0, f)
    a[n0:n1] += nz * env[:, None]
print(f"length {len(a) / SR:.3f} s")
z = np.abs(a).max(1) == 0
runs, k = [], 0
while k < len(z):
    if z[k]:
        e = k
        while e < len(z) and z[e]:
            e += 1
        if (e - k) / SR > 0.1:
            runs.append((round(k / SR, 2), round(e / SR, 2)))
        k = e
    else:
        k += 1
print("digital-zero runs > 0.1 s:", runs)
wavfile.write(P / "out/full-audio-v4.wav", SR, np.clip(a * 2.0 ** 31, -2 ** 31, 2 ** 31 - 1).astype(np.int32))
