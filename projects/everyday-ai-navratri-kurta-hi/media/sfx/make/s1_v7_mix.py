"""S1 audio, draft 7 (script v6.5, 2026-10-12): festival street opener (0 to OP = 2.727 s) with Mummy's off-screen
call "Sourabh, ho gaya? Bahar niklo!" heard from just outside the trial room, then the shop: reveal, Mummy's
"Ekdum fit", Beta's new line "Haan Mummy, ab toh main aur Papa dono yahi pehnenge", and the punchline pause.
Voice: media/voice/full-v6.wav 0 to 12.988 s (the v6 assembly: 00-call, 01-ekdum-fit, 02-papa-dono + 0.4 s hold).
Rules kept: no curtain sound (never seen moving), no street hits inside, nothing new in the punchline pause, beds hand
over on the cut with a 2-frame crossfade, the whoosh only on the seen whip. Sources: media/sfx/SOURCES.md.
Writes video/assets/audio/mix.wav and media/sfx/s1-shop-bed-v7.wav.
Usage: .venv-parler/bin/python media/sfx/make/s1_v7_mix.py"""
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


# ---------- approved S1 parts, shifted ----------
full = rd(VOICE / "full-v6.wav", 1)[:, 0]
call = full[:int(OP * SR)]; voice = full[int(OP * SR):int(S1_END * SR)]; NV = len(voice)
tv6 = json.loads((VOICE / "timing-v6.json").read_text()); bt = {b["id"]: b for b in tv6["beats"]}
# words on the shop clock (0 = the cut); v6 word times are relative to each beat's start
tim = {"beats": [{"words": [dict(w, s=w["s"] + bt[k]["start"] - OP, e=w["e"] + bt[k]["start"] - OP) for w in bt[k]["words"]]}
                 for k in ("01-ekdum-fit", "02-papa-dono")]}
call_words = [(w["s"], w["e"]) for w in bt["00-call"]["words"]]
spans = [(b["words"][0]["s"] - 0.05, b["words"][-1]["e"] + 0.1) for b in tim["beats"]]
ref = lufs(np.concatenate([voice[int(a * SR):int(b * SR)] for a, b in spans]))
o = int(OP * SR); N = o + NV

# ---------- inside the shop (draft 3, Sourabh: no street hits once we are inside) ----------
# Only: the street as a distant, muffled, continuous bed through the open front
# (low-pass 1.7 kHz, swells flattened, about 30 LU under speech); the shop crowd murmur; packet rustles away from
# the lines. No horn, engine, bell, dhol hits or passing vehicle. The pause after Beta's line: murmur + one soft rustle.
def flatten(x, win=0.6):          # level out swells (a passing vehicle) so the bed stays continuous
    m = x.mean(1); k = int(win * SR); e = np.sqrt(np.convolve(m ** 2, np.ones(k) / k, "same") + 1e-12)
    return x / (e / np.median(e))[:, None]
# draft 4 (sound-ambience / sound-mix skills): open front = light top cut (6 kHz) + the shop's own short room;
# street stereo, panned off centre toward the open front; shop murmur a MONO centre room layer; the bed thins while
# they talk with gliding (never stepped) gain; nothing new in the punchline pause (no rustle, no hit);
# a 2-frame equal-power crossfade centred on the opener-to-shop cut.
P = int(SR / 30)                                  # one frame: the shop bed starts one frame before the cut
NB = NV + P
def glide(points):                                 # smooth gain in dB, cosine-eased between points (times = voice clock)
    t = np.arange(NB) / SR - P / SR; ts, ds = map(np.array, zip(*points)); out = np.empty(NB)
    for i in range(len(ts) - 1):
        m = (t >= ts[i]) & (t < ts[i + 1]); u = (t[m] - ts[i]) / (ts[i + 1] - ts[i])
        out[m] = ds[i] + (ds[i + 1] - ds[i]) * (1 - np.cos(np.pi * u)) / 2
    out[t < ts[0]] = ds[0]; out[t >= ts[-1]] = ds[-1]; return 10 ** (out / 20)
first = spans[0][0]; m_end = tim["beats"][0]["words"][-1]["e"]; b_start = tim["beats"][1]["words"][0]["s"]
beta_end = tim["beats"][-1]["words"][-1]["e"]
thin = glide([(0, 0), (first - 0.7, 0), (first - 0.05, -4), (NV / SR, -4)])   # thins into Mummy's first word, then holds
st0 = int(19.0 * SR) - P; sb0 = int(145.0 * SR) - P
sa = rd(SRC / "Sunday_in_the_city_street_noise1.ogg")[st0:st0 + NB]
sb = rd(SRC / "Sunday_in_the_city_street_noise2.ogg")[sb0:sb0 + NB]
street_in = flatten(band(sa, 80, 6000, 2)) + 0.7 * flatten(band(sb, 80, 6000, 2))[:, ::-1]
street_in = flatten(street_in, 1.0) * (10 ** (1.0 * smooth(NB, 0.2, 21) / 20))[:, None]
street_in = room(street_in, 0.4, 0.22, 5)                         # the shop's own short room on what comes in
sm = street_in.mean(1); sd_ = (street_in[:, 0] - street_in[:, 1]) / 2
pl = 0.62                                                          # toward the open front (frame left), not hard
street_in = np.stack([(sm * np.sqrt(pl) * np.sqrt(2) + sd_ * 0.6), (sm * np.sqrt(1 - pl) * np.sqrt(2) - sd_ * 0.6)], 1)
street_in = at(street_in, ref - 23)
crs = rd(SRC / "442697-SBssa-Crowd_Talking_003.wav")
c0 = int(41 * SR) - P; c1 = int(77 * SR) - P
cm = band(crs[c0:c0 + NB], 180, 5000).mean(1) + 0.6 * band(crs[c1:c1 + NB], 180, 5000).mean(1)
cm = cm * 10 ** (2.0 * smooth(NB, 0.3, 31) / 20)
cm = room(cm, 0.4, 0.2).mean(1)                                    # mono centre room layer
cm = at(np.stack([cm, cm], 1) / np.sqrt(2), ref - 23)
shop = (street_in + cm) * thin[:, None]
xf = np.ones(NB); xf[:2 * P] = np.sin(np.linspace(0, np.pi / 2, 2 * P))   # equal-power fade-in centred on the cut
shop[:, :] *= xf[:, None]
shop = band(shop, 40, None); shop[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
wr(SFX / "s1-shop-bed-v7.wav", shop)
out = np.zeros((N, 2)); out[o - P:o - P + NB] += shop; out[o:, 0] += voice; out[o:, 1] += voice
lv_shop = {"street through the open front (6 kHz top cut, room, panned 62/38)": "23 hook / 27 talking",
           "shop murmur, mono centre": "23 hook / 27 talking", "thin": "-4 dB glide 0.65 s into Mummy's first word"}
op = np.zeros((N, 2)); lv = {}
T1, T2 = 1.35, 2.25                    # street full until the glide reaches the shop front, -6 dB once the push is inside
def env(points):                       # piecewise-linear gain in dB over the whole file
    t = np.arange(N) / SR; ts, ds = zip(*points); return 10 ** (np.interp(t, ts, ds) / 20)

# 1. street, close: the same Commons PD recordings the shop bed uses, from earlier offsets so at OP they reach the
#    bed's own start (19.0 s / 145.0 s): one continuous street that steps back behind the shop front
L = o + int(0.8 * SR)
a = rd(SRC / "Sunday_in_the_city_street_noise1.ogg")[int((19.0 - OP) * SR):int((19.0 - OP) * SR) + L]
b = rd(SRC / "Sunday_in_the_city_street_noise2.ogg")[int((145.0 - OP) * SR):int((145.0 - OP) * SR) + L]
st = band(a, 70, 7000) + band(b, 70, 7000)[:, ::-1] * 0.7
st = st * 10 ** ((ref - 15 - lufs(st[:o])) / 20)
g = env([(0, 0), (T1, 0), (T2, -6), (OP - 1 / 30, -8), (OP + 1 / 30, -60), (N / SR, -60)])[:L]
op[:L] += st * g[:, None]; lv["street close (0 to 0.9), then -6 dB entering, out over the 2-frame crossfade on the cut"] = 15

# 2. outdoor crowd (Commons CC0 crowd, another stretch than the shop's), open air, a little brighter
cr = rd(SRC / "442697-SBssa-Crowd_Talking_003.wav")
oc = band(cr[int(12 * SR):int(12 * SR) + L], 150, 6500)
oc = oc * 10 ** ((ref - 19 - lufs(oc[:o])) / 20)
op[:L] += oc * env([(0, 0), (T1, 0), (T2, -6), (OP - 1 / 30, -9), (OP + 1 / 30, -60), (N / SR, -60)])[:L, None]; lv["outdoor crowd"] = 19

# 3. shop crowd pre-lap: the shop bed's crowd (offset 41 s / 77 s) continued backwards, so at OP it meets itself
pre = int(1.2 * SR) - int(SR / 30); post = 2 * int(SR / 30); s0 = int(41 * SR) - pre - int(SR / 30); s1 = int(77 * SR) - pre - int(SR / 30)
sc = band(cr[s0:s0 + pre + post], 180, 5000) + 0.6 * band(cr[s1:s1 + pre + post], 180, 5000)[:, ::-1]
sc = room(sc, 0.4, 0.2)
u = np.linspace(0, 1, pre); gpre = np.concatenate([np.sin(u * np.pi / 2) ** 2, np.cos(np.linspace(0, np.pi / 2, post)) ** 2])
sc = sc * gpre[:, None]                     # rises into the cut, then hands over to the bed's own (same, aligned) crowd
place(op, sc * 10 ** ((ref - 23 - lufs(sc[pre - int(0.3 * SR):pre])) / 20), OP - 1.2); lv["shop crowd pre-lap OP-1.2 to the cut (2-frame crossfade)"] = 23

# 4. the pandal. Draft 5: a REAL dhol (Freesound 172446 "Dhol outside", makbulchowdhury, CC0; AST on 4 to 8 s: Music 0.76, Drum 0.64,
# Percussion 0.48, Bass drum 0.22). Replaces the synthesized garba() (its dandiya/manjira clicks). No dandiya: no clean
# CC0 dandiya rhythm found. Far down the road at the pandal: top cut 4 kHz, open-air room, panned left.
dsrc = rd(SRC / "freesound/fs-172446_166333.mp3")
gb = dsrc[int(4.0 * SR):int(4.0 * SR) + o + int(0.3 * SR)]
gb = room(band(gb, 50, 4000), 0.8, 0.35, 81)
fi = int(0.03 * SR); gb[:fi] *= np.linspace(0, 1, fi)[:, None]
gm = gb.mean(1); gp = np.linspace(0.32, 0.14, len(gb))                       # pandal slides left as the camera glides right
gb = np.stack([gm * np.sqrt(1 - gp) * np.sqrt(2), gm * np.sqrt(gp) * np.sqrt(2)], 1)
gb = gb * 10 ** ((ref - 19 - lufs(gb[:o])) / 20)
op[:len(gb)] += gb * env([(0, 0), (T1, 0), (T2, -6), (OP - 1 / 30, -9), (OP + 1 / 30, -60), (N / SR, -60)])[:len(gb), None]
lv["pandal dhol, real (Freesound 172446 CC0), far"] = 19

# 5. scooter passing close, left of frame (synthesized two-stroke, as in the bed)
sc2 = engine(0.0, 1.5, seed=43)                     # rides past 0 to 1.5 s
pk_seg = sc2[int(0.5 * SR):int(1.0 * SR)]
op += sc2 * 10 ** ((ref - 15 - lufs(pk_seg)) / 20) * env([(0, 0), (1.0, 0), (1.5, -6), (N / SR, -6)])[:, None]
lv["scooter passing 0 to 1.5 s"] = 15

# 6. rickshaw bell, pitched up a touch so it is not the bed's bell
bl = band(rd(SRC / "Bicycle-bell-1.wav", 1)[:, 0], 600, 5000)[: int(0.8 * SR)]
bl = np.interp(np.arange(0, len(bl), 1.06), np.arange(len(bl)), bl)[: int(0.34 * SR)]
fb = int(0.12 * SR); bl[-fb:] *= np.cos(np.linspace(0, np.pi / 2, fb)) ** 2
place(op, at(bl, ref - 17), 0.53, 0.55); lv["rickshaw bell 0.53 s, in the call's first gap (rickshaw on screen)"] = 17

op[:int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))[:, None]
# the street thins under Mummy's call (glides, never steps): -4 dB from just before her first word
c0_, c1_ = call_words[0][0], call_words[-1][1]
t_ = np.arange(N) / SR
duck = np.interp(t_, [0, c0_ - 0.3, c0_ - 0.02, c1_ + 0.05, OP], [0, 0, -4, -4, -4])
op *= (10 ** (duck / 20))[:, None]
out += op

# Mummy's call, off screen, just outside the trial room at the back of the shop, heard from the camera entering the
# shop: off-screen row (about 7 dB under the close lines), a light top cut (6 kHz) and the shop's room around it, centre.
cl = band(call, 90, 6000)
cl = room(np.stack([cl, cl], 1), 0.5, 0.35, 12)
cw = np.concatenate([cl[int(a * SR):int(b * SR)] for a, b in call_words])
cl = cl * 10 ** ((ref - 7 - lufs(cw)) / 20)
fe = int(0.04 * SR); cl[-fe:] *= np.linspace(1, 0, fe)[:, None]
out[:len(cl)] += cl; lv["Mummy's call, off screen through the shop (6 kHz, room 0.5 s wet 0.35)"] = 7

# 7. cloth whoosh on the whip (OP + 0.80, 0.20 s), as in s1_video_mix.py
wt, wd = OP + 0.80, 0.20
rng = np.random.default_rng(7); Lw = int((wd + 0.25) * SR)
w = rng.standard_normal((Lw, 2)); F = np.fft.rfft(w, axis=0); fr = np.fft.rfftfreq(Lw, 1 / SR); F[1:] /= np.sqrt(fr[1:, None]); w = np.fft.irfft(F, Lw, axis=0)
uu = np.arange(Lw) / SR; peak = wd * 0.55
e1 = np.where(uu < peak, (uu / peak) ** 2, np.exp(-(uu - peak) / 0.09)); br = np.exp(-((uu - peak) / (wd * 0.35)) ** 2)
wh = band(w, 250, 1200) * e1[:, None] + 0.7 * band(w, 1200, 3500) * (e1 * br)[:, None]
fo = int(0.06 * SR); wh[-fo:] *= np.linspace(1, 0, fo)[:, None]       # no step at the tail
place(out, wh * 10 ** ((ref - 13 - lufs(wh[int(0.6 * peak * SR):int((peak + 0.08) * SR)])) / 20), wt); lv["whoosh at OP+0.80"] = 13

pk = np.abs(out).max()
if pk > 0.89: out *= 0.89 / pk
dst = R / "video/assets/audio/mix.wav"; wr(dst, out)
win = int(0.3 * SR)
print(f"OP {OP} s, length {N / SR:.3f} s, speech ref {ref:.1f} LUFS, peak {20 * np.log10(pk):.1f} dBFS")
print("opener loudness per 0.3 s:", " ".join(f"{lufs(out[i:i + win]):.0f}" for i in range(0, o + int(0.9 * SR), win)))
print("words (shop clock):", [(round(b["words"][0]["s"], 2), round(b["words"][-1]["e"], 2)) for b in tim["beats"]])
print("layers (LU under speech):", json.dumps(lv)); print("shop:", json.dumps(lv_shop))
print(dst)
