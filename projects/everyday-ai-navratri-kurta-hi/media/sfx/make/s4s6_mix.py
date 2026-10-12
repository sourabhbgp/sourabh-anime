import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
M = Path(__file__).resolve().parent; SFX = M.parent; VOICE = SFX.parent / "voice"; SRC = SFX / "src"
R = SFX.parent.parent
SR = 48000
OP = 2.727                                   # 00-call beat length: the cut lands where 01-ekdum-fit starts
S1_END = 12.988                              # 02-papa-dono ends 12.588 + 0.4 s hold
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

"""--- S4 to S6 mix (reel clock 37.622 to 58.581), draft 1, 2026-10-12 ---
Continues S1's shop bed (same sources, same levels: street through the open front 6 kHz top cut + room, panned 62/38;
mono shop murmur; both at ref - 23, thinned -4 dB while people talk) and adds the light playful track the S2 agent
picked (media/music/fluffing-a-duck.mp3, Kevin MacLeod, CC BY 4.0), assumed to run continuously from S2's start
(12.988 s on the reel = track 0 s). Cues (sound sheet in the reel's LEARNINGS / the S4-S6 report):
  - music 17 LU under speech through the boy and the other mother;
  - "Haye..." (44.45) is a soft emotional beat: music glides down 5 dB more just before it and stays down through her
    1 s hold (no rise in that pause), no pops, no new sound;
  - "Haan, Mummy. Dono bechare." and its pause: nothing new, no level change (the glide back up starts on the laugh);
  - the laugh and the narrator's entry as assembled in full-v6.wav;
  - the pull-back (52.65 on): music lifts 3 dB, the bed opens back to full (a wide);
  - end card: music and bed fade out with a cosine from 57.45 (after "follow karo") to 58.45; the last frames are quiet.
No foley: every move on screen is a cut or a whole-panel camera move (no visible cause for a specific).
Usage: .venv-parler/bin/python media/sfx/make/s4s6_mix.py [out_dir]"""
T0, T1 = 37.622, 58.581
OP = 2.727; S2_START = 12.988
MUSIC = SFX.parent / "music/fluffing-a-duck.mp3"
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else R / "video/assets/audio"
full = rd(VOICE / "full-v6.wav", 1)[:, 0]
tv6 = json.loads((VOICE / "timing-v6.json").read_text()); bt = {b["id"]: b for b in tv6["beats"]}
# the same speech reference as S1 (its two shop lines), so the bed sits at the same absolute level
sp1 = [(bt[k]["start"] + bt[k]["words"][0]["s"] - 0.05, bt[k]["start"] + bt[k]["words"][-1]["e"] + 0.1) for k in ("01-ekdum-fit", "02-papa-dono")]
ref = lufs(np.concatenate([full[int(a * SR):int(b * SR)] for a, b in sp1]))
a0, a1 = int(T0 * SR), int(T1 * SR); N = a1 - a0
voice = np.zeros(N); seg = full[a0:a1]; voice[:len(seg)] = seg
sp4 = [(bt[k]["start"] + bt[k]["words"][0]["s"] - 0.05, bt[k]["start"] + bt[k]["words"][-1]["e"] + 0.1)
       for k in ("12-boy", "13-othermom", "14-haye", "15-bechara")]
ref4 = lufs(np.concatenate([full[int(a * SR):int(b * SR)] for a, b in sp4]))
t = T0 + np.arange(N) / SR
def glide(points):                      # cosine-eased dB envelope on the reel clock
    ts, ds = map(np.array, zip(*points)); out = np.empty(N)
    for i in range(len(ts) - 1):
        m = (t >= ts[i]) & (t < ts[i + 1]); u = (t[m] - ts[i]) / (ts[i + 1] - ts[i])
        out[m] = ds[i] + (ds[i + 1] - ds[i]) * (1 - np.cos(np.pi * u)) / 2
    out[t < ts[0]] = ds[0]; out[t >= ts[-1]] = ds[-1]; return 10 ** (out / 20)
def flatten(x, win=0.6):
    m = x.mean(1); k = int(win * SR); e = np.sqrt(np.convolve(m ** 2, np.ones(k) / k, "same") + 1e-12)
    return x / (e / np.median(e))[:, None]
# ---- bed: S1's sources continued on the shop clock (shop clock = reel - OP) ----
sc = T0 - OP
sa = rd(SRC / "Sunday_in_the_city_street_noise1.ogg")[int((19.0 + sc) * SR):][:N]
sb = rd(SRC / "Sunday_in_the_city_street_noise2.ogg")[int((145.0 + sc) * SR):][:N]
street_in = flatten(band(sa, 80, 6000, 2)) + 0.7 * flatten(band(sb, 80, 6000, 2))[:, ::-1]
street_in = flatten(street_in, 1.0) * (10 ** (1.0 * smooth(N, 0.2, 22) / 20))[:, None]
street_in = room(street_in, 0.4, 0.22, 5)
sm = street_in.mean(1); sd_ = (street_in[:, 0] - street_in[:, 1]) / 2; pl = 0.62
street_in = np.stack([(sm * np.sqrt(pl) * np.sqrt(2) + sd_ * 0.6), (sm * np.sqrt(1 - pl) * np.sqrt(2) - sd_ * 0.6)], 1)
street_in = at(street_in, ref - 23)
crs = rd(SRC / "442697-SBssa-Crowd_Talking_003.wav")
# layer 1 continues S1's 41 s offset; layer 2 (S1's 77 s) would run past the 118 s file, so it takes 10 s onward
c2a = crs[int((77 + sc) * SR):]                                  # S1/S2/S3's second layer, continued to the file's end
xl = int(1.0 * SR); c2b = crs[int(10 * SR):int(10 * SR) + N]       # then an equal-power crossfade into 10 s onward
u = np.linspace(0, np.pi / 2, xl)[:, None]; k2 = len(c2a) - xl
c2 = np.vstack([c2a[:k2], c2a[k2:] * np.cos(u) + c2b[:xl] * np.sin(u), c2b[xl:]])[:N]
cm = band(crs[int((41 + sc) * SR):][:N], 180, 5000).mean(1) + 0.6 * band(c2, 180, 5000).mean(1)
cm = cm * 10 ** (2.0 * smooth(N, 0.3, 32) / 20)
cm = room(cm, 0.4, 0.2).mean(1); cm = at(np.stack([cm, cm], 1) / np.sqrt(2), ref - 23)
bed_env = glide([(T0, -6), (52.3, -6), (53.3, -3), (57.45, -3), (58.45, -40), (T1, -60)])
bed = (street_in + cm) * bed_env[:, None] * 10 ** (-1.3 / 20); bed = band(bed, 40, None)   # -1.3 dB: measured match to the end of s2s3-shop-bed.wav (our stretch normalizes on itself)
# ---- music ----
mus = rd(MUSIC); m0 = int((T0 - S2_START) * SR); mu = mus[m0:m0 + N]
if len(mu) < N: mu = np.vstack([mu, np.zeros((N - len(mu), 2))])
# level exactly as s2s3_mix.py: gain = (S2/S3 speech loudness) - (track's first 8 s), then -17 dB under words,
# plus its 2.5 dB dip at 1 to 4 kHz under words
ids23 = ["03-bada-lag", "04-phail", "05-phailo", "08-price-check", "09-half-price", "10-sold-out", "11-dekha"]
def clusters(ids):
    ws = sorted((w["s"] + bt[i]["start"], w["e"] + bt[i]["start"]) for i in ids for w in bt[i]["words"]); sp = []
    for a, b in ws:
        if sp and a - sp[-1][1] < 0.35: sp[-1][1] = b
        else: sp.append([a, b])
    return sp
vref23 = lufs(np.concatenate([full[int(a * SR):int(b * SR)] for a, b in clusters(ids23)]))
speech = np.zeros(N)
for a, b in clusters(["12-boy", "13-othermom", "14-haye", "15-bechara"]) + [[52.7, 57.35]]:
    speech[max(0, int((a - 0.2 - T0) * SR)):int((b + 0.25 - T0) * SR)] = 1
speech = np.convolve(speech, np.ones(int(0.12 * SR)) / int(0.12 * SR), "same")
m_lo = band(mu, None, 1000, 2) + band(mu, 4000, None, 2); m_mid = mu - m_lo
mu = (m_lo + m_mid * (10 ** (-2.5 * speech / 20))[:, None]) * 10 ** ((vref23 - 17 - lufs(mus[:int(8 * SR)])) / 20)
mus_env = glide([(T0, 0), (44.05, 0), (44.40, -5), (51.70, -5), (52.65, 0), (53.4, 3), (57.45, 3), (58.45, -50), (T1, -80)])
mu = mu * mus_env[:, None]
out = bed + mu; out[:, 0] += voice; out[:, 1] += voice
pk = np.abs(out).max()
if pk > 0.89: out *= 0.89 / pk
outdir.mkdir(parents=True, exist_ok=True)
wr(outdir / "s4s6-mix.wav", out); wr(outdir / "s4s6-music.wav", mu); wr(outdir / "s4s6-bed.wav", bed)
cut = int((51.802 - T0) * SR)
wr(outdir / "s4-mix.wav", out[:cut]); wr(outdir / "s5s6-mix.wav", out[cut:])
print(f"ref S1 {ref:.1f} LUFS, S4 speech {ref4:.1f} LUFS, peak {20*np.log10(pk):.1f} dBFS, whole {lufs(out):.1f} LUFS (ungated)")
for name, (a, b) in {"boy+othermom": (37.8, 44.3), "haye": (44.5, 47.9), "haye hold": (47.95, 48.95), "dono": (49.1, 51.65),
                     "laugh": (51.8, 52.6), "narrator": (52.7, 57.35), "end": (57.5, 58.5)}.items():
    i, j = int((a - T0) * SR), int((b - T0) * SR)
    print(f"{name:14s} total {lufs(out[i:j]):6.1f}  music {lufs(mu[i:j]):6.1f}  bed {lufs(bed[i:j]):6.1f}")
print(outdir)
