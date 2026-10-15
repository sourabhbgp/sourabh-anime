"""S1 rough sound bed (v5.2 bed, retimed for the v5.3 voice): the shop at the evening Navratri rush, as long as media/voice/s1-voice.wav.
Sources and licences: media/sfx/SOURCES.md. Writes media/sfx/s1-bed.wav and media/voice/s1-mix.wav (voice + bed).
Levels are set against the S1 speech loudness (ref, LUFS over the speech spans): beds 29 and 31 LU under, events
during speech 26 to 31 LU under, the hook sounds (no speech there) and the pause horn louder. No loop, no steady tone, no music.
Usage: .venv-voice/bin/python projects/everyday-ai-navratri-kurta-hi/media/sfx/make/bed.py"""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

M = Path(__file__).resolve().parent; SFX = M.parent; VOICE = SFX.parent / "voice"; SRC = SFX / "src"
SR = 48000

# ---------- helpers (smooth / pink / band / LUFS adapted from mummy-birthday-2 sound-v3 room.py + lib.py) ----------
def rd(f, ch=2):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).astype(np.float64)
def wr(f, x):
    x = x if x.ndim == 2 else x[:, None]
    with wave.open(str(f), "wb") as o:
        o.setnchannels(x.shape[1]); o.setframerate(SR); o.setsampwidth(2)
        o.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
def smooth(n, rate_hz, seed, ctrl=50):
    rng = np.random.default_rng(seed); m = int(n / SR * ctrl) + 8
    c = sosfilt(butter(2, rate_hz, fs=ctrl, output="sos"), rng.standard_normal(m + 200))[200:]
    c = (c - c.mean()) / (c.std() + 1e-12); return np.interp(np.arange(n) / SR * ctrl, np.arange(m), c)
def pink(n, seed, ch=2):
    rng = np.random.default_rng(seed); out = []
    for _ in range(ch):
        X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); f[0] = f[1]
        y = np.fft.irfft(X / np.sqrt(f), n); out.append(y / y.std())
    return np.stack(out, 1)
def band(x, lo, hi, order=2):
    sos = []
    if lo: sos.append(butter(order, lo, "highpass", fs=SR, output="sos"))
    if hi: sos.append(butter(order, hi, "lowpass", fs=SR, output="sos"))
    return sosfilt(np.vstack(sos), x, axis=0)
_B1, _A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
_B2, _A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
from scipy.signal import lfilter
def lufs(x):
    x = x if x.ndim == 2 else x[:, None]; k = lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
    return -0.691 + 10 * np.log10((k ** 2).mean(axis=0).sum() + 1e-20)
def at(x, target):           # scale so the stretch's (ungated) loudness is target
    return x * 10 ** ((target - lufs(x)) / 20)
def place(dst, x, t, pan=0.5):
    a = int(t * SR); x = x if x.ndim == 2 else np.stack([x * np.sqrt(1 - pan), x * np.sqrt(pan)], 1)
    b = min(len(dst), a + len(x)); dst[a:b] += x[:b - a]
def room(x, rt=0.35, wet=0.25, seed=9):  # small shop-ish space: exponential noise tail
    n = int(rt * SR); ir = np.random.default_rng(seed).standard_normal((n, 2)) * np.exp(-6.9 * np.arange(n) / n)[:, None]
    ir = band(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum(0))
    x = x if x.ndim == 2 else np.stack([x, x], 1)
    return (1 - wet) * x + wet * np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], 1)

# ---------- the voice, its speech spans, and the reference loudness ----------
voice = rd(VOICE / "s1-voice.wav", 1)[:, 0]; N = len(voice); T = N / SR
tim = json.loads((VOICE / "s1-timing.json").read_text())
spans = [(b["words"][0]["s"] - 0.05, b["words"][-1]["e"] + 0.1) for b in tim["beats"]]
speech = np.concatenate([voice[int(a * SR):int(b * SR)] for a, b in spans])
ref = lufs(speech)
beta_end = tim["beats"][-1]["words"][-1]["e"]

# ---------- 1. curtain rings, SRRRK at 0 s (synthesized) ----------
def curtain(seed=11):
    rng = np.random.default_rng(seed); L = int(0.75 * SR); y = np.zeros(L)
    t = 0.01; k = 0
    while t < 0.42:                                     # rings scraping along the rod, fast then slowing
        m = int(0.06 * SR); tt = np.arange(m) / SR; a = int(t * SR)
        click = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * rng.uniform(55, 90)) * rng.uniform(.4, 1)
                    for f in rng.uniform(2400, 6800, 4))
        click += rng.standard_normal(m) * np.exp(-tt * 400) * 0.8
        y[a:a + m] += click * rng.uniform(0.5, 1.0); k += 1
        t += 0.018 + 0.05 * (t / 0.42) ** 2 + rng.uniform(0, 0.008)
    u = np.arange(L) / SR
    cloth = band(pink(L, seed + 1, 1)[:, 0], 900, 6000) * np.clip(u / 0.05, 0, 1) * np.exp(-np.maximum(u - 0.08, 0) * 7)
    y = band(y, 1500, 9000) + 0.5 * cloth
    return room(np.stack([y * 0.8, y], 1), 0.3, 0.2)

# ---------- 2. street through the open shop front (Commons PD, cori) ----------
def street():
    a = rd(SRC / "Sunday_in_the_city_street_noise1.ogg")[int(19.0 * SR):int(19.0 * SR) + N]       # a vehicle swells at 24 s
    b = rd(SRC / "Sunday_in_the_city_street_noise2.ogg")[int(145.0 * SR):int(145.0 * SR) + N]     # another stretch, other side
    x = band(a, 90, 4000) + band(b, 90, 4000)[:, ::-1] * 0.7
    return x * (10 ** (1.5 * smooth(N, 0.25, 21) / 20))[:, None]

# ---------- 3. shop crowd chatter, indistinct (Commons CC0, SBssa) ----------
def crowd():
    x = rd(SRC / "442697-SBssa-Crowd_Talking_003.wav")
    s = rd(SRC / "442697-SBssa-Crowd_Talking_003.wav")
    y = band(x[int(41 * SR):int(41 * SR) + N], 180, 5000) + 0.6 * band(s[int(77 * SR):int(77 * SR) + N], 180, 5000)[:, ::-1]
    return room(y * (10 ** (2.0 * smooth(N, 0.3, 31) / 20))[:, None], 0.4, 0.2)

# ---------- 4. engine: a scooter revving past outside (synthesized two-stroke putter) ----------
def engine(t0, dur, seed=41):
    m = int(dur * SR); u = np.linspace(0, 1, m); rng = np.random.default_rng(seed)
    rate = 28 + 22 * np.clip((u - 0.2) / 0.35, 0, 1) ** 1.5 - 10 * np.clip((u - 0.7) / 0.3, 0, 1)   # rev up, ease off
    rate *= 1 + 0.03 * smooth(m, 6, seed)
    ph = np.cumsum(rate) / SR; pulse = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
    k = int(0.012 * SR); kern = np.exp(-np.arange(k) / (0.003 * SR)) * rng.standard_normal(k)
    y = fftconvolve(pulse, kern)[:m] + 0.15 * band(pink(m, seed, 1)[:, 0], 100, 1500)
    y = band(y, 60, 2200) * (np.sin(np.pi * u) ** 1.5)
    pan = np.linspace(0.3, 0.75, m)
    out = np.zeros((N, 2)); place(out, np.stack([y * np.sqrt(1 - pan), y * np.sqrt(pan)], 1), t0); return out

# ---------- 5. horns (Commons CC0 car horn, pitched up to a scooter's) and rickshaw bell (Commons CC0) ----------
horn_src = rd(SRC / "Car_Horn.wav", 1)[:, 0]
def horn(which, pitch, beeps):
    a, b = (0.48, 0.84) if which == 0 else (1.88, 2.26)
    h = horn_src[int(a * SR):int(b * SR)]
    h = np.interp(np.arange(0, len(h), pitch), np.arange(len(h)), h)       # resample = pitch up, shorter
    out = []
    for dur in beeps:                                                      # cut into short scooter beeps
        m = min(int(dur * SR), len(h)); e = np.ones(m); f = int(0.012 * SR); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f)
        out.append(h[:m] * e); out.append(np.zeros(int(0.06 * SR)))
    return band(np.concatenate(out), 250, 3500)
def bell():
    x = rd(SRC / "Bicycle-bell-1.wav", 1)[:, 0]
    return band(x, 600, 5000)

# ---------- 6. plastic packets rustling (synthesized crinkle) ----------
def packet(dur, seed):
    rng = np.random.default_rng(seed); m = int(dur * SR); y = np.zeros(m)
    for _ in range(int(dur * rng.uniform(90, 140))):
        a = rng.integers(0, m - 300); L = rng.integers(40, 260)
        y[a:a + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 3)) * rng.uniform(0.2, 1)
    u = np.linspace(0, 1, m); y = band(y, 2000, 9000) * np.sin(np.pi * u) ** 0.6
    return room(y, 0.3, 0.25, seed)

# ---------- 7. dhol far away at the pandal (synthesized; no song) ----------
def dhol(pattern, seed=71):
    rng = np.random.default_rng(seed); L = int((pattern[-1][0] + 0.6) * SR); y = np.zeros(L)
    for t, kind in pattern:
        m = int(0.45 * SR); tt = np.arange(m) / SR; a = int(t * SR)
        if kind == "B":   # bass head: pitch-dropping thump
            f = 95 * (1 + 0.5 * np.exp(-tt * 30)); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
        else:             # treble stick: tight slap
            s = (np.sin(2 * np.pi * 420 * tt) * 0.6 + rng.standard_normal(m) * np.exp(-tt * 60) * 0.7) * np.exp(-tt * 28)
        y[a:a + m] += s[:max(0, min(m, L - a))] * rng.uniform(0.7, 1.0)
    y = band(y, 50, 1100)
    return room(y, 0.9, 0.45, seed)          # far and open-air: mostly tail

# ---------- assemble ----------
bed = np.zeros((N, 2)); lv = {}
st = street(); st_lvl = ref - 29; bed += at(st, st_lvl); lv["street (bed)"] = 29
cr = crowd(); bed += at(cr, ref - 31); lv["crowd chatter (bed)"] = 31
eg = engine(2.4, 3.6); seg = eg[int(3.2 * SR):int(4.8 * SR)]; bed += eg * 10 ** ((ref - 26 - lufs(seg)) / 20); lv["scooter engine rev, loudest 1.6 s"] = 26
hook_horn = horn(1, 1.35, [0.16]); place(bed, at(hook_horn, ref - 20), 0.55, 0.7); lv["far scooter horn 0.55 s (no speech)"] = 20
bl = bell(); place(bed, at(bl[: int(0.9 * SR)], ref - 19), 1.0, 0.35); lv["rickshaw bell 1.0 s (no speech)"] = 19
# v5.3 timing (Mummy 1.69 to 5.43, Beta 5.81 to 8.68): packets in the hook, under Mummy (low), and in the hand-off gap
for t, d, s, lu in [(1.15, 0.9, 61, 24), (3.5, 0.7, 62, 30), (5.3, 0.6, 63, 28)]:
    place(bed, at(packet(d, s), ref - lu), t, 0.5 + 0.15 * (s % 2 * 2 - 1)); lv[f"packets {t} s"] = lu
dh = dhol([(0, "B"), (0.21, "T"), (0.43, "B"), (0.54, "T"), (0.86, "B"), (1.07, "T"), (1.29, "B")]); place(bed, at(dh, ref - 27), 2.9, 0.8)
dh2 = dhol([(0, "B"), (0.22, "T"), (0.33, "T"), (0.44, "B"), (0.66, "T")], 72); place(bed, at(dh2, ref - 28), 7.12, 0.8); lv["far dhol 2.9 s and 7.12 s (Beta's mid-line gap)"] = "27 / 28"
ph = horn(0, 1.3, [0.13, 0.2]); horn_t = round(beta_end + 0.06, 2)
place(bed, at(ph, ref - 12), horn_t, 0.65); lv[f"pause horn at {horn_t} s (two beeps, no speech)"] = 12
cu = curtain(); place(bed, at(cu, ref - 6), 0.0, 0.5); lv["curtain SRRRK 0 s (no speech)"] = 6

# hook lift: before the first word the bed sits 3 dB higher (nobody speaks), then settles under Mummy
first = spans[0][0]; g = np.ones(N); r = int(0.5 * SR); a = int(first * SR)
g[:a] = 10 ** (3 / 20); g[a - r:a] = 10 ** (3 / 20 * np.cos(np.linspace(0, np.pi / 2, r)) ** 2)
bed *= g[:, None]
bed[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
bed = band(bed, 40, None)

wr(SFX / "s1-bed.wav", bed)
mix = bed + np.stack([voice, voice], 1)
pk = np.abs(mix).max()
if pk > 0.89: mix *= 0.89 / pk
wr(VOICE / "s1-mix.wav", mix)

# ---------- measured report ----------
bed_speech = np.concatenate([bed[int(a * SR):int(b * SR)] for a, b in spans])
amb = np.concatenate([(at(st, st_lvl) + at(cr, ref - 31))[int(a * SR):int(b * SR)] for a, b in spans])
print(f"length {T:.2f} s  speech ref {ref:.1f} LUFS")
print(f"whole bed under speech: {ref - lufs(bed_speech):.1f} LU below speech (all layers, incl. events)")
print(f"ambience beds (street + crowd) under speech: {ref - lufs(amb):.1f} LU below")
win = int(0.5 * SR); print("bed loudness per 0.5 s:", " ".join(f"{lufs(bed[i:i + win]):.0f}" for i in range(0, N - win, win)))
print("layer targets (LU under speech):", json.dumps(lv))
print(f"pause horn at {horn_t} s; Beta's last word ends {beta_end:.2f} s; voice ends {T:.2f} s; mix peak {20*np.log10(pk):.1f} dBFS")
