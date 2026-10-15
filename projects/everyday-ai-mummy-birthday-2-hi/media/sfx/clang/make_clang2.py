# clang2: steel dome lid falling on tiles, layered from REAL recordings (Kenney Impact Sounds CC0 + Commons "Metal pot and
# lid percu" public domain). Strike, 3 bounces getting smaller, then a lid-spin rattle that speeds up and settles.
# Run: /private/tmp/claude-501/venv/bin/python make_clang2.py
import numpy as np, wave, subprocess, io
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; HERE = Path(__file__).resolve().parent; SRC = HERE / 'src'
rng = np.random.default_rng(20261007)

def load(p, start=0.0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start)] + (['-t', str(dur)] if dur else []) + ['-i', str(p), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, '<f4').astype(float)
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def speed(x, r):  # resample: r>1 = higher pitch, shorter
    n = int(len(x) / r); return np.interp(np.arange(n) * r, np.arange(len(x)), x)
def pk(x): return x / np.max(np.abs(x))
def save(name, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype('<i2')
    with wave.open(str(HERE / name), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

L = int(2.1 * SR); out = np.zeros(L)
def put(x, t0, g):
    i = int(t0 * SR); n = min(len(x), L - i)
    if n > 0: out[i:i + n] += x[:n] * g

def fade(x, ms=3):
    k = int(ms / 1000 * SR); x = x.copy(); x[-k:] *= np.linspace(1, 0, k); return x
k = lambda n: pk(load(SRC / f'impact{n}.ogg'))
heavy, heavy2 = k('Plate_heavy_000'), k('Plate_heavy_002')
med0, med3, light1 = k('Plate_medium_000'), k('Plate_medium_003'), k('Plate_light_001')
tin0, tin3 = k('Tin_medium_000'), k('Tin_medium_003')
ml1, ml3, mm0 = k('Metal_light_001'), k('Metal_light_003'), k('Metal_medium_000')
# real pot-lid hit (loud one near 44.18 s): the ringing steel-lid-on-metal character
lid = pk(load(SRC / 'Metal_pot_and_lid_percu.ogg', 44.08, 0.9))

# 1 STRIKE at 0.00: heavy plate hit + pot-lid ring + a metal hit for the crack
put(heavy, 0.0, 1.0); put(lid, 0.0, 0.55); put(mm0, 0.0, 0.6); put(heavy2[:int(0.25 * SR)], 0.004, 0.5)
# 2 BOUNCES: the lid hops, each landing smaller and a touch higher
put(speed(med0, 1.04), 0.145, 0.55); put(speed(lid[:int(0.5 * SR)], 1.06), 0.145, 0.25)
put(speed(med3, 1.12), 0.255, 0.38)
put(speed(light1, 1.2), 0.335, 0.26); put(speed(ml1, 1.1), 0.335, 0.2)
# 3 SPIN / RATTLE: the rim chatters on the tiles; gap shrinks geometrically so it speeds up, then stops (wah-wah-wah-rrr)
hits = [speed(tin0[:int(0.09 * SR)], 1.0), speed(tin3[:int(0.09 * SR)], 1.15), speed(ml3[:int(0.08 * SR)], 1.0),
        speed(ml1[:int(0.08 * SR)], 1.25), speed(light1[:int(0.08 * SR)], 1.35)]
t, gap, g, i = 0.40, 0.150, 0.34, 0
while gap > 0.0055 and t < 1.75:
    h = hits[i % len(hits)]; i += 1
    put(fade(h * (1 + 0.0 * i)), t, g * (0.85 + 0.3 * rng.random()))
    t += gap * (0.92 + 0.16 * rng.random()); gap *= 0.92; g = 0.34 * np.exp(-(t - 0.4) / 0.55)
# final fast buzz "rrr" as it flattens: dense tiny ticks from the real hits, fading
for j in range(14):
    h = hits[j % len(hits)][:int(0.025 * SR)]; put(fade(h), t + j * 0.0045, g * 0.5 * (1 - j / 15))
# ringing body under the spin: tails of the plate hits with an accelerating wah tremolo
tt = np.arange(L) / SR
body = np.zeros(L); put_b = lambda x, g: body.__setitem__(slice(0, min(len(x), L)), body[:min(len(x), L)] + x[:L] * g)
put_b(lp(lid, 3500)[int(0.1 * SR):], 0.0) if False else None
ring = np.concatenate([heavy[int(0.05 * SR):], lid[int(0.1 * SR):]])
ring = hp(lp(pk(np.concatenate([lid[int(0.08 * SR):], np.zeros(L)])[:L]), 6000), 400)
ph = 2 * np.pi * np.cumsum(5 + 45 * np.clip((tt - 0.35) / 1.3, 0, 1) ** 2) / SR
wah = 0.55 + 0.45 * np.sin(ph)
env = np.exp(-tt / 0.55) * np.clip((tt - 0.3) / 0.2, 0, 1)
out += ring * wah * np.exp(-tt / 0.7) * np.clip((tt - 0.3) / 0.2, 0, 1) * 0.5 + ring * np.exp(-tt / 0.25) * 0.4
out *= np.minimum(1, (L / SR - 0.06 - tt).clip(0) / 0.2) ** 1.2   # settle fade
end = int(1.85 * SR); out = out[:end]
# hard tile room: small bright early reflections
ir = np.zeros(int(0.12 * SR)); ir[0] = 1
for d_, g_ in ((0.008, 0.3), (0.016, 0.2), (0.027, 0.12), (0.041, 0.07)): ir[int(d_ * SR)] += g_
tail_ir = hp(rng.standard_normal(int(0.5 * SR)), 900) * np.exp(-np.arange(int(0.5 * SR)) / (0.14 * SR)); tail_ir[:int(0.012 * SR)] = 0
wet = fftconvolve(out, tail_ir)[:end]; wet *= 0.22 * np.max(np.abs(out)) / np.max(np.abs(wet))
out = out + wet
near = fftconvolve(out, ir)[:end]; near = hp(near, 60)
near = near / np.max(np.abs(near)) * 10 ** (-2.0 / 20)
near = np.concatenate([near, np.zeros(int(0.05 * SR))])
save('clang2-near.wav', near)

# through her shut door (hook): gentle low-pass ~7 kHz, a little room, 4 dB under near
d = lp(near, 7000, 2)
room = np.zeros(int(0.35 * SR)); room[0] = 1
for d_, g_ in ((0.045, 0.22), (0.08, 0.16), (0.125, 0.1), (0.19, 0.06)): room[int(d_ * SR)] += g_
room += lp(rng.standard_normal(len(room)), 3000) * np.exp(-np.arange(len(room)) / (0.08 * SR)) * 0.03
d = fftconvolve(d, room)[:len(near) + int(0.15 * SR)]
d = d / np.max(np.abs(d)) * np.max(np.abs(near)) * 10 ** (-4 / 20)
save('clang2-through-door.wav', d)
