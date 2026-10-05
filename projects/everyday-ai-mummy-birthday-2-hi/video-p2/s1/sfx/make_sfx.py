# Synthesized one-shots for part 2 S1 (our own sounds, no third-party audio). Run:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s1/sfx/make_sfx.py   (from the P2 project root)
# Deterministic: fixed numpy seed.
import numpy as np, wave
from pathlib import Path
SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261005)

def env(n, att, rel):
    e = np.ones(n); a = int(att * SR); r = int(rel * SR)
    e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    e[n - r:] = np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return e

def fft_band(x, lo, hi, order=4):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, len(x))

def peak_to(x, dbfs):
    return x / np.max(np.abs(x)) * 10 ** (dbfs / 20)

def save(name, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype("<i2")
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

# call-end tone: two soft sine notes, 660 Hz 0.10 s, gap 0.05 s, 495 Hz 0.14 s (a falling fourth), 8 ms attack,
# 40 ms release, band-passed 400 to 3000 Hz like a small phone speaker; peak -30 dBFS
def note(f, d):
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.12 * np.sin(2 * np.pi * 2 * f * t)) * env(len(t), 0.008, 0.04)
tone = np.concatenate([note(660, 0.10), np.zeros(int(0.05 * SR)), note(495, 0.14), np.zeros(int(0.12 * SR))])
tone = fft_band(np.concatenate([np.zeros(2400), tone]), 400, 3000, 2)
save("call-end.wav", peak_to(tone, -30))

# pillow thump: 70 ms brown-noise burst low-passed at 250 Hz, plus a 120 ms fabric press (pink noise band-passed
# 1 to 4 kHz) 12 dB under it; peak -32 dBFS
n1 = int(0.07 * SR); n2 = int(0.12 * SR)
brown = np.cumsum(rng.standard_normal(n1 + 9600)); brown -= np.linspace(brown[0], brown[-1], len(brown))
thump = fft_band(brown, 0, 250, 4)[4800:4800 + n1] * env(n1, 0.004, 0.05)
white = rng.standard_normal(n2 + 9600); W = np.fft.rfft(white); fr = np.fft.rfftfreq(len(white), 1 / SR)
pink = np.fft.irfft(W / np.sqrt(np.maximum(fr, 20)), len(white))
press = fft_band(pink, 1000, 4000, 2)[4800:4800 + n2] * env(n2, 0.01, 0.08)
thump = thump / np.max(np.abs(thump)); press = press / np.max(np.abs(press)) * 10 ** (-12 / 20)
mix = np.zeros(n2 + int(0.1 * SR)); mix[:n1] += thump; mix[int(0.01 * SR):int(0.01 * SR) + n2] += press
save("pillow-thump.wav", peak_to(np.concatenate([np.zeros(2400), mix]), -32))
print("call-end.wav, pillow-thump.wav")

# ---- the new opening (Sourabh, 2026-10-05). Each file starts with 0.05 s of silence (cue = sound time - 0.05).
def pad(x, tail=0.1):
    return np.concatenate([np.zeros(2400), x, np.zeros(int(tail * SR))])

# phone vibration (two pulses, 0.34 s on, 0.16 s off): a 168 Hz buzz with a little rattle, band-passed 100 to 2000 Hz;
# soft, a phone on silent-ish vibrate in her hand, not a ringtone; peak -30 dBFS
def pulse(d):
    t = np.arange(int(d * SR)) / SR
    f0 = 168 + 3 * np.sin(2 * np.pi * 9 * t)
    ph = 2 * np.pi * np.cumsum(f0) / SR
    x = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.25 * np.sign(np.sin(ph)) * 0.4
    x += 0.15 * rng.standard_normal(len(t)) * (0.5 + 0.5 * np.sin(ph))
    return x * env(len(t), 0.015, 0.04)
buzz = np.concatenate([pulse(0.34), np.zeros(int(0.16 * SR)), pulse(0.34)])
save("buzz.wav", peak_to(fft_band(pad(buzz), 100, 2000, 2), -30))

# "Part 2" whoosh into a soft low hit: 0.34 s rising noise sweep (bands 300 Hz to 4 kHz weighted later-higher), then at
# 0.34 s a low hit (sine falling 82 to 48 Hz, 0.5 s exp decay) with a 40 ms brown thump under 300 Hz; peak -22 dBFS
nw = int(0.34 * SR); tw = np.arange(nw) / nw
wn = rng.standard_normal(nw + 9600)
bands = [(300, 800), (700, 1600), (1400, 2800), (2500, 4500)]
sweep = np.zeros(nw)
for k, (lo, hi) in enumerate(bands):
    b = fft_band(wn, lo, hi, 2)[4800:4800 + nw]; b /= np.max(np.abs(b))
    c = (k + 0.5) / len(bands); sweep += b * np.exp(-((tw - c) / 0.28) ** 2)
sweep *= (tw ** 1.6) * env(nw, 0.02, 0.03)
nh = int(0.6 * SR); th = np.arange(nh) / SR
fh = 48 + 34 * np.exp(-th / 0.06); hit = np.sin(2 * np.pi * np.cumsum(fh) / SR) * np.exp(-th / 0.16) * env(nh, 0.004, 0.08)
br = np.cumsum(rng.standard_normal(nh + 9600)); br -= np.linspace(br[0], br[-1], len(br))
th2 = fft_band(br, 0, 300, 4)[4800:4800 + nh]; th2 = th2 / np.max(np.abs(th2)) * np.exp(-th / 0.02)
wh = np.zeros(nw + nh); wh[:nw] += sweep / np.max(np.abs(sweep)) * 0.55; wh[nw:] += hit + 0.5 * th2
save("whoosh-hit.wav", peak_to(pad(wh), -22))

# thumb tap on the answer button: an 8 ms glassy tick (noise 2 to 6 kHz) and a 15 ms 1.2 kHz blip; peak -36 dBFS
nt = int(0.03 * SR); tt = np.arange(nt) / SR
tick = fft_band(rng.standard_normal(nt + 9600), 2000, 6000, 2)[4800:4800 + nt] * np.exp(-tt / 0.003)
tick = tick / np.max(np.abs(tick)) + 0.5 * np.sin(2 * np.pi * 1200 * tt) * np.exp(-tt / 0.006)
save("tap.wav", peak_to(pad(tick), -36))

# ceiling fan, the opening only (0 to about 4.3 s, Sourabh's "fan and clock"): NOT a loop and no hum. Pink noise
# band-passed 150 to 900 Hz with a slow blade swish (1.6 Hz, 30 percent), 0.4 s fade in, fading out 3.4 to 4.4 s under
# the answered call; peak -44 dBFS
nf = int(4.4 * SR); tf = np.arange(nf) / SR
wf = rng.standard_normal(nf + 9600); Wf = np.fft.rfft(wf); ff = np.fft.rfftfreq(len(wf), 1 / SR)
pf = np.fft.irfft(Wf / np.sqrt(np.maximum(ff, 20)), len(wf))
fan = fft_band(pf, 150, 900, 2)[4800:4800 + nf] * (0.7 + 0.3 * np.sin(2 * np.pi * 1.6 * tf) ** 2)
fe = np.ones(nf); fe[:int(0.4 * SR)] = np.sin(np.linspace(0, np.pi / 2, int(0.4 * SR))) ** 2
i0 = int(3.4 * SR); fe[i0:] = np.cos(np.linspace(0, np.pi / 2, nf - i0)) ** 2
save("fan-open.wav", peak_to(pad(fan * fe, 0.0), -44))
print("buzz.wav, whoosh-hit.wav, tap.wav, fan-open.wav")

# ---- opening v4 (2026-10-05): the phone RINGS suddenly at 3.50 and keeps ringing until her tap at 7.20 (3.70 s).
# Our own ring: a soft two-note bell figure (1047 then 784 Hz, 0.13 s apart) every 1.0 s, with the vibration buzz under it
# (0.40 s on, 0.60 off). Clear for the first 1.0 s (her face), MUFFLED 1.0 to 3.30 s (under the title card: low-passed
# 700 Hz and 7 dB down, 0.15 s ramps), clear again for the last 0.4 s before the tap (back on the phone); 20 ms end fade.
# Peak -22 dBFS (a little louder than the first buzz, -30).
RL = 3.70; nr = int(RL * SR); tr = np.arange(nr) / SR
def bell(f, d=0.55):
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.01 * f * t) + 0.12 * np.sin(2 * np.pi * 3.0 * f * t)) * np.exp(-t / 0.16) * env(len(t), 0.004, 0.05)
ring = np.zeros(nr + SR)
for k in range(4):
    for f, dt in ((1047, 0.0), (784, 0.13)):
        i0 = int((k * 1.0 + dt) * SR); b = bell(f); ring[i0:i0 + len(b)] += b
ring = ring[:nr]
vib = np.zeros(nr)
for k in range(4):
    p = pulse(0.40); i0 = int(k * 1.0 * SR); vib[i0:i0 + len(p)] += p[: max(0, min(len(p), nr - i0))]
vib = fft_band(vib, 100, 2000, 2)
rr = ring / np.max(np.abs(ring)) + 0.55 * vib / np.max(np.abs(vib))
muf = fft_band(rr, 0, 700, 2) * 10 ** (-7 / 20)
m = np.clip((tr - 1.0) / 0.15, 0, 1) * np.clip((3.30 - tr) / 0.15, 0, 1)
out = rr * (1 - m) + muf * m
out *= env(nr, 0.003, 0.02)
save("ring.wav", peak_to(pad(out, 0.05), -22))
print("ring.wav")

# ---- opening v5 (2026-10-05, OPENING-PLAN.md, no narrator): the REAL ring and the impact.
# Bell: "WWS AutomatictelephoneIskraATA28211ringing", Work With Sounds / Technical Museum of Slovenia, CC BY 4.0
# (media/sfx/iskra-ata2-ringing.ogg). Strike = file 0.43 to 0.83 (real hammering); strike A = strike + 0.20 s of the
# file's decay (from 1.43, 15 ms crossfade); strike B = strike + the full decay (1.43 to 3.40). Light speaker colour:
# high-pass 250 Hz, -3 dB above 9 kHz, mono, 6 percent small-room reverb; never low-passed.
import subprocess
RAW = OUT.parents[2] / "media/sfx/iskra-ata2-ringing.ogg"
bellsrc = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(RAW), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                       capture_output=True, check=True).stdout, "<f4").astype(np.float64)
seg = lambda a, b: bellsrc[int(a * SR):int(b * SR)].copy()
def join(a, b, xf=0.015):
    n = int(xf * SR); w = np.linspace(0, 1, n)
    return np.concatenate([a[:-n], a[-n:] * (1 - w) + b[:n] * w, b[n:]])
strike = seg(0.43, 0.83)
sA = join(strike, seg(1.43, 1.63)); sA[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))
sB = join(strike, seg(1.43, 3.40)); sB[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
def colour(x):
    x = fft_band(x, 250, 0, 2)
    x = x - (1 - 10 ** (-3 / 20)) * fft_band(x, 9000, 0, 2)
    ir_n = int(0.25 * SR); ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR / 0.06); ir /= np.sqrt((ir ** 2).sum())
    wet = np.convolve(x, ir)[:len(x)]
    return x + 0.06 * wet / (np.max(np.abs(wet)) + 1e-9) * np.max(np.abs(x))
def place(parts, length):
    y = np.zeros(int(length * SR))
    for t, s in parts:
        i0 = int(t * SR); y[i0:i0 + len(s)] += s[: max(0, len(y) - i0)]
    return y
def cut(y, at, f=0.015):
    i = int(at * SR); n = int(f * SR); y = y[:i].copy(); y[-n:] *= np.linspace(1, 0, n); return y
palm = lambda: fft_band(pulse(0.40), 100, 2000, 2)
def palm_under(y, times, bellpk):
    for t in times:
        p = palm(); p = p / np.max(np.abs(p)) * bellpk * 10 ** (-14 / 20); i0 = int(t * SR); y[i0:i0 + len(p)] += p[: max(0, len(y) - i0)]
    return y
pk = np.max(np.abs(strike))
# ring 1 (scene 3.00): A at 0, B at 0.60 + its full decay, plus a 2.5 s dark reverb tail of B; palm buzz on both strikes; cut at the tap (scene 6.50 = 3.50)
r1 = place([(0, sA), (0.60, sB)], 3.50)
irn = int(2.5 * SR); dark = fft_band(rng.standard_normal(irn), 0, 2500, 2) * np.exp(-np.arange(irn) / SR / 0.7); dark /= np.sqrt((dark ** 2).sum())
bt = place([(0.60, sB)], 3.50); tail = np.convolve(bt, dark)[:len(bt)]; tail = tail / np.max(np.abs(tail)) * pk * 10 ** (-12 / 20)
r1 = colour(r1) + tail; r1 = palm_under(r1, [0.0, 0.60], pk); r1 = cut(r1, 3.50)
# ring 2 (scene 4.80, inside the freeze, full presence): A at 0, B at 0.60, cut at the tap (scene 6.50 = 1.70)
r2 = colour(place([(0, sA), (0.60, sB)], 2.90)); r2[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))   # v6: rings out naturally
# ring 3 (scene 6.00, the unfreeze): strike A only, cut dead by the tap at 6.50 (0.50); palm buzz
r3 = colour(place([(0, sA), (0.60, sB)], 2.90)); r3 = palm_under(r3, [0.0, 0.60], pk); r3[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))   # v7: in her hand, rings out
# ring 4 (v7, 10.80): A + B in her hand, cut dead by the tap (11.90 = 1.10)
r4 = colour(place([(0, sA), (0.60, sB)], 1.30)); r4 = palm_under(r4, [0.0, 0.60], pk); r4 = cut(r4, 1.10)
for nm, y in (("ring1.wav", r1), ("ring2.wav", r2), ("ring3.wav", r3), ("ring4.wav", r4)):
    save(nm, peak_to(pad(y, 0.0), -6))
# impact (scene 3.00, with strike A): 3 ms click (noise 1.5 to 5 kHz, -14 dB re the body), body thud (sine 120 to 70 Hz
# + 2nd and 3rd harmonics, tau 0.12), sub drop 60 to 38 Hz (tau 0.20, 0.7 s), 50 ms brown burst under 180 Hz
ni = int(0.8 * SR); ti = np.arange(ni) / SR
fb = 70 + 50 * np.exp(-ti / 0.05); pb = 2 * np.pi * np.cumsum(fb) / SR
body = (np.sin(pb) + 0.5 * np.sin(2 * pb) + 0.3 * np.sin(3 * pb)) * np.exp(-ti / 0.12)
fs_ = 38 + 22 * np.exp(-ti / 0.15); sub = np.sin(2 * np.pi * np.cumsum(fs_) / SR) * np.exp(-ti / 0.20) * (ti < 0.7)
clk = np.zeros(ni); nc = int(0.003 * SR); clk[:nc] = fft_band(rng.standard_normal(nc + 9600), 1500, 5000, 2)[4800:4800 + nc]
clk = clk / (np.max(np.abs(clk)) + 1e-9) * 10 ** (-14 / 20)
bb = np.cumsum(rng.standard_normal(ni + 9600)); bb -= np.linspace(bb[0], bb[-1], len(bb)); bb = fft_band(bb, 0, 180, 4)[4800:4800 + ni]
bb = bb / np.max(np.abs(bb)) * (ti < 0.05) * np.exp(-ti / 0.03) * 0.6
imp = body / np.max(np.abs(body)) + 0.8 * sub + clk + bb
imp *= env(ni, 0.001, 0.05)
save("impact.wav", peak_to(pad(imp, 0.0), -6))
print("ring1-3.wav, impact.wav")
