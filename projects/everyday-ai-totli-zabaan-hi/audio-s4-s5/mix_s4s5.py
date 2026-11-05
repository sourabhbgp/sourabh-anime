#!/usr/bin/env python3
"""Scenes 4 and 5 final mix, film 49.90 to the end of Scene 5. Sample 0 of the mix = film 49.90, so it joins C17's mix-S1S2C17M8.wav cut at sample 2395200.
Reads Scene 1 and 2 stems, never writes them. Same world as audio-s1-test/mix_s1test.py: helpers copied, A -13.4, bus limiter -2.4 dBFS, the same QA.

Continuity at 49.90, each proved by a null test against C17 in qa:
 - fan: the same file through the same filter and C17's own wobble (same seed), so it runs on sample for sample
 - street wash: C17's outside stem itself up to 56.0 (only the wash is in it there), faded out
 - music: In This Moment decoded and aligned to the C17 music stem, gain fitted, runs on from the same sample
Writes here: mix-<V>.wav, stems-<V>/, music-reelwide-<V>.wav (C17's music stem up to 49.90, this mix's after, film 0 to the end),
join-check-<V>.wav (C17 cut + this mix), check-phone/mono-<V>.wav, qa-<V>.json, events-<V>.json.
Run: .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s4-s5/mix_s4s5.py cues-S4S5v1.json [--no-whisper]
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
C = json.load(open(os.path.join(HERE, args[0]))); V = C["version"]; A = C["A_lufs"]; T0, T1 = C["t0"], C["t1"]
J = int(round(T0 * SR)); N = int(round((T1 - T0) * SR)); T = np.arange(N) / SR + T0
C17 = os.path.join(PROJ, "audio-s1-test/stems-S1S2C17M8"); C17MIX = os.path.join(PROJ, "audio-s1-test/mix-S1S2C17M8.wav")
STEMS = os.path.join(HERE, f"stems-{V}"); os.makedirs(STEMS, exist_ok=True)
events = []; qa = dict(version=V, note="Measured only. Nobody has heard this mix.", film=[T0, T1])

def rd(path):
    x, sr = sf.read(os.path.join(PROJ, path), dtype="float64", always_2d=True)
    if sr != SR:   # 44.1 kHz takes (word-v2): converted in memory, the file is left alone
        g_ = np.gcd(SR, sr); x = signal.resample_poly(x, SR // g_, sr // g_, axis=0)[:int(round(len(x) * SR / sr))]
    return x
def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        y, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
    y = y[:len(x)] if len(y) >= len(x) else np.pad(y, ((0, len(x) - len(y)), (0, 0)))
    return y[:, 0] if x.ndim == 1 else y
def decode(path, ss=None, dur=None):
    with tempfile.TemporaryDirectory() as d:
        a = ["ffmpeg", "-y", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(dur)] if dur else []) + ["-i", os.path.join(PROJ, path), "-ac", "2", "-ar", str(SR), "-c:a", "pcm_f32le", f"{d}/m.wav"]
        subprocess.run(a, check=True); x, _ = sf.read(f"{d}/m.wav", dtype="float64", always_2d=True)
    return x
def butter(x, f, kind, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0)
def make_ir(rt, pre_ms, seed):
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for dd, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(dd * SR)] += g
    return ir / np.abs(ir).max() * 0.9
IRS = {k: np.stack([make_ir(v, 6, 7), make_ir(v, 6, 11)], 1) for k, v in C["ir"].items()}
def pan(m, p):
    th = (np.asarray(p) + 1) * np.pi / 4; return np.stack([m * np.cos(th), m * np.sin(th)], 1)
def width(st, w):
    m = (st[:, 0] + st[:, 1]) / 2; s = (st[:, 0] - st[:, 1]) / 2 * w; return np.stack([m + s, m - s], 1)
def place(x, t):
    i = int(round((t - T0) * SR)); y = np.zeros((N,) + x.shape[1:]); a, b = max(i, 0), min(i + len(x), N)
    if b > a: y[a:b] = x[a - i:b - i]
    return y
def edge(x, f=0.005):
    x = x.copy(); a = int(f * SR); r = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x[:a] *= r; x[-a:] *= r[::-1]; return x
def envt(knots, tt):   # dB through knots, raised cosine, flat outside
    k = sorted(map(tuple, knots)); y = np.full(len(tt), float(k[0][1]))
    for (t0, d0), (t1, d1) in zip(k, k[1:]):
        m = (tt >= t0) & (tt < t1)
        if m.any(): y[m] = d0 + (d1 - d0) * (1 - np.cos(np.pi * (tt[m] - t0) / (t1 - t0))) / 2
    y[tt >= k[-1][0]] = k[-1][1]; return y
def env(knots): return envt(knots, T)
def db2(g): return 10 ** (np.asarray(g) / 20)
def dbp(x): return float(20 * np.log10(np.abs(x).max() + 1e-12)) if x.size else -240.0
def rms(x): return float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12))
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kpow(x):
    x = x if x.ndim > 1 else x[:, None]
    return (signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x, axis=0), axis=0) ** 2).sum(1)
def blocks(x, a, b, win=0.4, hop=0.1):
    p = kpow(x); c = np.concatenate([[0], np.cumsum(p)]); w = int(win * SR); h = int(hop * SR)
    st = np.arange(int(a * SR), max(int(b * SR) - w, int(a * SR)) + 1, h); st = st[st + w <= len(p)]
    return (c[st + w] - c[st]) / w
def lufs_i(x, a=0.0, b=None):
    b = len(x) / SR if b is None else b; pw = blocks(x, a, b); pw = pw[-0.691 + 10 * np.log10(pw + 1e-30) > -70]
    if not len(pw): return -99.0
    rel = -0.691 + 10 * np.log10(pw.mean()) - 10; pw = pw[-0.691 + 10 * np.log10(pw) > rel]
    return float(-0.691 + 10 * np.log10(pw.mean()))
def lufs_m(x, a=0.0, b=None, win=0.4):
    b = len(x) / SR if b is None else b; pw = blocks(x, a, b, win, 0.01)
    return float(-0.691 + 10 * np.log10(pw.max() + 1e-30)) if len(pw) else -99.0
def F(x, a, b, fn=lufs_i, **k): return fn(x, a - T0, b - T0, **k)
def wet(m, ir): return np.stack([signal.fftconvolve(m, IRS[ir][:, c])[:len(m)] for c in (0, 1)], 1)
def span(x):
    e = np.abs(x).max(1); i = np.nonzero(e > db2(-60) * e.max())[0]; return i[0] / SR, (i[-1] + 1) / SR
def room(m, p, ir, under, mode="int"):
    d = pan(m, p); w = wet(m, ir); a, b = span(d); a2, b2 = span(w)
    f = lufs_i if mode == "int" and b - a >= 0.45 else lufs_m
    return d + w * db2(f(d, a, b) - under - f(w, a2, b2))
def ev(t, layer, what, **k): events.append(dict(t=round(float(t), 3), layer=layer, what=what, **k))
def mchain(m): return butter(ff(m, "treble=g=2:f=1200:t=s:w=0.7"), 100, "high")
def onset(m, rel=-20):
    e = np.abs(m); return int(np.nonzero(e > db2(rel) * e.max())[0][0])

# ---------------------------------------------------------------- voices (file start at the director's time, as the mock)
m1 = mchain(rd("media/voice/hook-v3/picks/mummy-W62c-be-P2d-bai.wav")[:, 0])
G = A - 2.0 - lufs_i(pan(m1, -0.1))          # Scene 1's "Be.. be.. bai.. bai.." at A-2: the picks were levelled to it
vbus = np.zeros((N, 2)); spans = {}; vlines = {}
for L in C["lines"]:
    m = rd(L["file"])[:, 0]
    if "slice" in L: m = m[int(L["slice"][0] * SR):int(L["slice"][1] * SR)]
    m = mchain(edge(m, 0.01))
    if L.get("lp"): m = butter(m, L["lp"], "low")
    y = room(place(m, L["start"]), L.get("pan", -0.1), "bedroom", L["wet_under"])
    t0, t1 = L["start"], L["start"] + len(m) / SR
    ca, cb = (t0 + L["cal"][0], t0 + L["cal"][1]) if "cal" in L else (t0, t1)
    y = y * db2(A + L["level"] - F(y, ca, cb)) if "level" in L else y * db2(G + L.get("lift", 0.0))
    vbus += y; vlines[L["id"]] = y; spans[L["id"]] = (t0, t1); ev(t0, "voices", L["id"], file=L["file"], until=round(t1, 2))

fbus = np.zeros((N, 2)); hitlog = []
for h in C["hits"]:
    m = rd(h["file"])[:, 0]
    if h.get("pitch"): m = signal.resample(m, int(len(m) / h["pitch"]))
    if h.get("lp"): m = butter(m, h["lp"], "low")
    if h.get("sat"):   # low hit: a parallel saturated copy so a phone speaker plays its harmonics (sfx rule, about 25%)
        pk_ = np.abs(m).max(); m = m + h["sat"] * pk_ * butter(np.tanh(m / pk_ * 6), 600, "high")
    if h.get("eq"): m = ff(m, h["eq"])
    v = h.get("voice", False); m = edge(m)
    if v: m = mchain(m)
    start = h["t"] - (onset(m) / SR if h.get("align") == "onset" else 0.0)
    y = room(place(m, start), -0.1 if v else h.get("pan", 0.0), h.get("room", "bedroom"), 16 if v else h.get("room_under", 14), "max")
    y = y * db2(A + h["level"] - lufs_m(y))
    if "tail_out" in h: y = y * db2(env([(h["tail_out"][0], 0), (h["tail_out"][1], -90)]))[:, None]
    (vbus if v else fbus)[:] += y; hitlog.append((h, y)); ev(h["t"], "voices" if v else "foley", h["what"], file=h["file"])

LAGT = C.get("lag_t", 76.0)   # the limiter delay is read here: this window must hold voice
def stem_cap(y, dbfs):   # her stop bursts: tame on the voice stem, never on the bus
    lim = 10 ** (dbfs / 20); ch = f"aresample={SR * 4},alimiter=limit={lim:.4f}:attack=1:release=40:asc=0:level=0,aresample={SR}"
    pad = np.pad(y, ((0, SR // 10), (0, 0))); post = ff(pad, ch); a = int((LAGT - T0) * SR)
    lag = int(np.argmax(signal.correlate(post[a:a + SR, 0], pad[a:a + SR, 0], "full", "fft")) - (SR - 1))
    qa["voice_cap_lag_samples"] = lag; qa["voice_cap_worst_dB"] = round(dbp(y) - dbp(post[max(lag, 0):max(lag, 0) + N]), 2)
    return post[max(lag, 0):max(lag, 0) + N]
vbus = stem_cap(vbus, C["voice_cap_dbfs"])

# ---------------------------------------------------------------- room: fan, wash, birds, bike, night
R = C["room"]; cc = json.load(open(os.path.join(PROJ, "audio-s1-test/cues-S1S2C17M8.json"))); fanc = next(L for L in cc["inside"] if L["id"] == "fan")
srcf = rd("media/sfx/s2-s3/fan-air-s1s3-long.wav")[:, 0]
full = np.concatenate([srcf[:J], rd("media/sfx/s4-s5/fan-air-s4s5.wav")[:, 0]])[:J + N]; lp = butter(full, 5000, "low")
tf = np.arange(len(lp)) / SR
rng = np.random.default_rng(fanc["seed"]); t = fanc["t"]; k = []
while t < T1 + 4: k.append((t, float(rng.uniform(-1, 1) * fanc["wobble_db"]))); t += rng.uniform(*fanc["wobble_gap"])
gf = envt(k, tf) + envt(fanc["hold_lift"], tf)
Lf, _ = sf.read(f"{C17}/layer-fan.wav", dtype="float64", always_2d=True)
a, b = int(45 * SR), J; x = lp[a:b] * db2(gf[a:b]); g = float((x * Lf[a:b, 0]).sum() / (x * x).sum())
qa["null_fan_dB"] = round(rms(Lf[a:b, 0] - g * x) - rms(Lf[a:b, 0]), 1)
fan = (lp * db2(gf) * g)[J:]                  # one channel of the centre-panned layer
fanst = np.stack([fan, fan], 1)
gd = A + R["fan_target"] - F(fanst, 60.0, 90.0)
fanst = fanst * db2(env([(T0, 0), (R["fan_glide_to"], gd)]))[:, None]
out17, _ = sf.read(f"{C17}/outside.wav", start=J, stop=J + N, dtype="float64", always_2d=True); o = np.zeros((N, 2)); o[:len(out17)] = out17
wash = o * db2(env([(T0, 0), (R["wash_out"], -90)]))[:, None]; wash[T >= R["wash_out"]] = 0
birds = np.zeros((N, 2)); bike = np.zeros((N, 2))
if "birds" in R:
    st = rd("media/sfx/s2-s3/amb-street-base-80.wav"); birds = butter(st[J:J + N], R["birds"]["lp"], "low"); birds = np.pad(birds, ((0, N - len(birds)), (0, 0)))
    gb = env(R["birds"]["fade"]); birds = birds * db2(A + R["birds"]["level"] - F(birds, *R["birds"]["cal"])) * db2(gb)[:, None]; birds[T >= R["birds"]["out"]] = 0
if "bike" in R:
  B_ = R["bike"]; bk = place(butter(rd("media/sfx/s4-s5/sp-bike-leaving.wav")[:, 0], 1500, "low"), B_["t"])
  pb = np.interp(T, [q[0] for q in B_["pan"]], [q[1] for q in B_["pan"]]); bike = pan(bk, pb) + wet(bk, "house") * 0.05
  bike = bike * db2(A + B_["level"] - F(bike, B_["t"] + 0.8, B_["t"] + 3.0)) * db2(env([(B_["out"][0], 0), (B_["out"][1], -90)]))[:, None]; bike[T >= B_["out"][1]] = 0
ng = place(rd(R.get("night_file", "media/sfx/s4-s5/amb-night-s4s5.wav")), R["night_t"]); ng = butter(butter(ng, 2500, "low"), 200, "high")
wn = wet(ng.mean(1), "bedroom"); ng = ng + wn * db2(F(ng, 60, 90) - 12 - F(wn, 60, 90)); ng = ng * db2(A + R["night"] - F(ng, 60, 90))
ng = ng * db2(env([(R["night_fade"][0], -60), (R["night_fade"][1], 0)]))[:, None]
# Scene 5: the same bed from the hall, through her open door: darker, in the house IR, equal-power across the dip
H = R["hall"]; xa, xb = H["xf"]; u = np.clip((T - xa) / (xb - xa), 0, 1); gi = np.sin(u * np.pi / 2)[:, None]; go = np.cos(u * np.pi / 2)[:, None]
def hallv(x, target, knots=None):
    y = butter(x, 1800, "low"); w = wet(y.mean(1), "house"); s5 = C["s5"]; y = y + w * db2(F(y, s5 + 3, s5 + 13) - 8 - F(w, s5 + 3, s5 + 13)); y = y * db2(A + target - F(y, s5 + 1, s5 + 3))
    return y * db2(env(knots))[:, None] if knots else y
h0, h1, h2, h3 = H["hold"]; dfan = H["hold_fan"] - H["fan"]; daft = H["after"] - H["fan"]
fanh = hallv(fanst, H["fan"], [(h0, 0), (h1, dfan), (h2, dfan), (h3, daft)])
d0, d1, d2, d3 = H["door"]; ngh = hallv(ng, H["night"], [(d0, 0), (d1, H["door_night"] - H["night"]), (d2, H["door_night"] - H["night"]), (d3, 0)])
late = db2(env([(R["late"]["glide"][0], 0), (R["late"]["glide"][1], R["late"]["db"])]))[:, None] if "late" in R else 1.0   # much later that night: the bedroom only, the hall keeps its own target
rbus = (fanst + ng) * late * go + (fanh + ngh) * gi + wash + birds + bike
for t_, w_ in ((T0, "fan, wash and music run on from C17"), (R["night_fade"][0], "night fades in"), (xa, "room crosses to the hall under the dip")): ev(t_, "room", w_)

# ---------------------------------------------------------------- club, from his phone
K = C["club"]; cm = place(rd(K["file"])[:, 0], K["t"]); pk = np.interp(T, [q[0] for q in K["pan"]], [q[1] for q in K["pan"]])
club = pan(cm, pk) + wet(cm, "house") * 0.04; club = club * db2(A + K["level"] - F(club, K["t"] + 0.5, K["stop"] - 0.1)) * db2(env(K["env"]))[:, None]
club = club * np.clip((K["stop"] - T) / 0.02, 0, 1)[:, None]; club[T >= K["stop"]] = 0
ev(K["t"], "club", "tinny club track from his phone, CC0", file=K["file"], until=K["stop"])

# ---------------------------------------------------------------- music: the bed runs on, then the peak
M17, _ = sf.read(f"{C17}/music.wav", dtype="float64", always_2d=True)
Bd = C["bed"]; tr = width(decode(Bd["file"]), 0.7)
a = int(47.9 * SR); seg = M17[a:J, 0]; guess = int((35.66 - 2.0) * SR)  # coarse: film 49.9 = file 33.66 = track 35.66
guess = int(round((T0 - 16.24 + 2.0 - 2.0 + 2.0) * SR)); ca = guess - (J - a)
c = signal.correlate(tr[ca - SR:ca + len(seg) + SR, 0], seg, "valid", "fft"); lag = int(np.argmax(np.abs(c))) - SR
p0 = ca + lag; x = tr[p0:p0 + len(seg)]; g = float((x * M17[a:J]).sum() / (x * x).sum())
qa["null_music_dB"] = round(rms(M17[a:J] - g * x) - rms(M17[a:J]), 1); qa["bed_track_pos_at_join"] = round((p0 + len(seg)) / SR, 3)
bed = tr[p0 + len(seg):p0 + len(seg) + N] * g; bed = np.pad(bed, ((0, N - len(bed)), (0, 0)))
e = env(Bd["env"]); bed = bed * db2(np.where(e <= -99, -400, e))[:, None]; bed[T >= Bd["out"]] = 0
Pk = C["peak"]; x = place(width(decode(Pk["file"], Pk["start"], T1 - Pk["t"] + 1), 0.7), Pk["t"])
x2 = np.roll(x, -int(Pk.get("ret_skip", 0) * SR), axis=0); cry = x * db2(A + Pk["cry_target"] - F(x, *Pk["cal_cry"])); ret = x2 * db2(A + Pk["ret_target"] - F(x2, *Pk["cal_ret"]))
u = np.clip((T - Pk["split"]) / 0.01, 0, 1)[:, None]; y = cry * (1 - u) + ret * u; e = env(Pk["env"])
w = int(SR); pw = np.convolve(kpow(y * db2(e)[:, None]), np.ones(w) / w, "same"); lev = -0.691 + 10 * np.log10(pw + 1e-20)
ceil = np.where(T < Pk["ceil"][0][0], A + Pk["ceil"][0][1], A + Pk["ceil"][1][1]); ride = np.minimum(0.0, ceil - lev); ride[(T < Pk["ride_from"]) | ((T > Pk["split"]) & (T < Pk["ret_t"]))] = 0
ride[T >= Pk["ret_t"]] = np.minimum(0.0, (A + Pk["ret_ceil"]) - lev[T >= Pk["ret_t"]])
kk = int(1.2 * SR); hh = np.hanning(kk); ride = -np.maximum.reduce([np.roll(-ride, s) for s in range(-kk // 2, kk // 2, kk // 8)]); ride = np.convolve(ride, hh / hh.sum(), "same")
peak = y * db2(np.where(e <= -99, -400, e + ride))[:, None]; peak[(T < Pk["t"]) | ((T >= Pk["split"]) & (T < Pk["ret_t"])) | (T >= Pk["out"])] = 0
mbus = bed + peak
if "score" in C:   # music through all of Scene 4: one line, slow crossfades, ridden to a drawn level, no stops
    Sc = C["score"]; raw = tr[p0 + len(seg):p0 + len(seg) + N] * g; sa = np.pad(raw, ((0, N - len(raw)), (0, 0)))
    i0 = int(Sc["b_track"] * SR); sb = place(tr[i0:i0 + N] * g, Sc["xf1"][0]); sc_ = place(width(decode(Sc["c_file"], Sc["c_track"], T1 - Sc["xf2"][0] + 1), 0.7), Sc["xf2"][0])
    a0, a1 = Sc["xf1"]; b0, b1 = Sc["xf2"]; sc_ = sc_ * db2(F(sb, b0 - 3, b0) - F(sc_, b1, b1 + 3))
    u1 = np.clip((T - a0) / (a1 - a0), 0, 1) * np.pi / 2; u2 = np.clip((T - b0) / (b1 - b0), 0, 1) * np.pi / 2
    y = sa * np.cos(u1)[:, None] + sb * (np.sin(u1) * np.cos(u2))[:, None] + sc_ * np.sin(u2)[:, None]
    w = int(Sc["win"] * SR); lev = -0.691 + 10 * np.log10(np.convolve(kpow(y), np.ones(w) / w, "same") + 1e-12)
    gain = np.clip(A + env(Sc["level"]) - lev, -40, 30); step_ = SR // 100; gd_ = gain[::step_]; kk = int(0.6 * 100)    # hold the lowest gain 0.6 s either side so a loud entry is met early, then smooth
    gd_ = np.minimum.reduce([np.roll(gd_, s_) for s_ in range(-kk, kk + 1, 5)]); hh = np.hanning(120); gd_ = np.convolve(np.pad(gd_, 60, mode="edge"), hh / hh.sum(), "same")[60:-60]
    gain = np.interp(np.arange(N), np.arange(len(gd_)) * step_, gd_) * np.clip((T - T0) / Sc["ride_in"], 0, 1)      # 0 at the join: C17's level, sample for sample
    gain = gain + env([(Sc["fade_from"], 0), (Sc["out"], -70)]); mbus = y * db2(gain)[:, None]; mbus[T >= Sc["out"]] = 0
    Bd = dict(out=T0); Pk = dict(Pk, t=T0, split=Sc["out"], ret_t=Sc["out"], out=Sc["out"])
    ev(a0, "music", "In This Moment crosses to its own 2:30.9"); ev(b0, "music", "crosses into She Moved Mountains 2:38"); ev(Sc["out"], "music", "last of the fade")
if "score_f" in C:   # F versions (music-F brief): In This Moment crosses into new tracks, partly ridden to a drawn level, runs to the end of the film
    Sc = C["score_f"]; raw = tr[p0 + len(seg):p0 + len(seg) + N] * g; y = np.pad(raw, ((0, N - len(raw)), (0, 0))); ref = A + Sc["seg_ref"]; segs = Sc["segments"]
    for i_, s_ in enumerate(segs):
        x0, x1 = s_["xf"]; e_ = segs[i_ + 1]["xf"][0] if i_ + 1 < len(segs) else T1
        x_ = place(width(decode(s_["file"], s_["pos"], T1 - x0 + 1), s_.get("width", 0.7)), x0); x_ = x_ * db2(ref + s_.get("trim", 0) - F(x_, x1, e_))
        u_ = (np.clip((T - x0) / (x1 - x0), 0, 1) * np.pi / 2)[:, None]; y = y * np.cos(u_) + x_ * np.sin(u_)
        ev(x0, "music", "crosses into %s from %d:%04.1f" % (os.path.basename(s_["file"]), *divmod(s_["pos"], 60)))
    w = int(Sc["win"] * SR); lev = -0.691 + 10 * np.log10(np.convolve(kpow(y), np.ones(w) / w, "same") + 1e-12)
    gain = np.clip(A + env(Sc["level"]) - (ref + Sc["ride"] * (lev - ref)), -40, Sc.get("gmax", 12)); step_ = SR // 100; gd_ = gain[::step_]; kk = int(0.6 * 100)
    gd_ = np.minimum.reduce([np.roll(gd_, s_) for s_ in range(-kk, kk + 1, 5)]); hh = np.hanning(120); gd_ = np.convolve(np.pad(gd_, 60, mode="edge"), hh / hh.sum(), "same")[60:-60]
    gain = np.interp(np.arange(N), np.arange(len(gd_)) * step_, gd_) * np.clip((T - T0) / Sc["ride_in"], 0, 1)      # 0 at the join: C17's level, sample for sample
    gain = gain + env([(Sc["fade_from"], 0), (Sc["out"], Sc.get("fade_db", -70))]); mbus = y * db2(gain)[:, None]; mbus[T >= Sc["out"]] = 0
    Bd = dict(out=T0); Pk = dict(Pk, t=T0, split=Sc["out"], ret_t=Sc["out"], out=Sc["out"]); C["score"] = dict(out=Sc["out"])
ev(T0, "music", "In This Moment runs on from C17, gone by %.2f" % Bd["out"]); ev(Pk["t"], "music", "She Moved Mountains from %d:%04.1f, score back" % divmod(Pk["start"], 60)); ev(Pk["split"], "music", "gone before Be...ta"); ev(Pk["ret_t"], "music", "returns on the smile from 2:54.8, falling"); ev(Pk["out"], "music", "out: room tone only from here")

# ---------------------------------------------------------------- stems, bus
pre = vbus + rbus + fbus + club + mbus
for n_, b_ in [("voices", vbus), ("room", rbus), ("foley", fbus), ("club", club), ("music", mbus), ("pre-limiter", pre), ("nomusic", pre - mbus)]:
    sf.write(f"{STEMS}/{n_}.wav", b_.astype(np.float32), SR, subtype="PCM_24")
for h, y in hitlog: sf.write(f"{STEMS}/layer-{h['id']}.wav", y[max(int((h['t'] - T0 - .1) * SR), 0):int((h['t'] - T0 + 3) * SR)].astype(np.float32), SR, subtype="PCM_24")
Bs = C["bus"]; lim = 10 ** (Bs["limit_dbfs"] / 20)
ch = f"aresample={SR * Bs['oversample']},alimiter=limit={lim:.4f}:attack={Bs['attack_ms']}:release={Bs['release_ms']}:asc=1:level=0,aresample={SR}"
pad = np.pad(pre, ((0, SR // 10), (0, 0))); post = ff(pad, ch); a = int((LAGT - T0) * SR)
lag = int(np.argmax(signal.correlate(post[a:a + SR, 0], pad[a:a + SR, 0], "full", "fft")) - (SR - 1)); mix = post[max(lag, 0):max(lag, 0) + N]
qa["limiter_lag_samples"] = lag
final = os.path.join(HERE, f"mix-{V}.wav"); sf.write(final, mix.astype(np.float32), SR, subtype="PCM_24")
json.dump(dict(version=V, frame0="sample 0 = film 49.90", events=sorted(events, key=lambda e_: e_["t"])), open(os.path.join(HERE, f"events-{V}.json"), "w"), indent=1)

# reel-wide music: C17's stem to the sample, then this mix's
music_all = np.concatenate([M17[:J], mbus]); wp = os.path.join(HERE, f"music-reelwide-{V}.wav"); sf.write(wp, music_all.astype(np.float32), SR, subtype="PCM_24")
chk, _ = sf.read(wp, frames=J, dtype="float64", always_2d=True); qa["reelwide_first_part_max_diff_dB"] = round(dbp(chk - M17[:J]), 1)

# ---------------------------------------------------------------- QA, C17's measures
def ebur(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    S = [float(s) for s in re.findall(r" S:\s*(-?[\d.]+)", r)]
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]), max(S), float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1])
I, tp, smax, lra = ebur(final); pk = dbp(pre)
w = int(0.01 * SR); nb = N // w; pb, mb_ = pre[:nb * w].reshape(nb, w * 2), mix[:nb * w].reshape(nb, w * 2)
near = 20 * np.log10(np.abs(pb).max(1) + 1e-12) > Bs["limit_dbfs"] - 6
gr = np.where(near, 10 * np.log10((pb ** 2).mean(1) + 1e-20) - 10 * np.log10((mb_ ** 2).mean(1) + 1e-20), 0.0)
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", final, "-c:a", "aac", "-b:a", "192k", f"{d}/a.m4a"], check=True); Ia, tpa, _, _ = ebur(f"{d}/a.m4a")
qa.update(I=I, LRA=lra, smax=smax, tp=tp, tp_aac=tpa, I_aac=Ia, pre_peak=round(pk, 2), worst_gr=round(float(gr.max()), 2), worst_gr_at=round(T0 + float(np.argmax(gr)) * 0.01, 2))
Q = dict(peak_voice=[75.6, 87.2], smile=[89.0, 92.2], after_call=[70.4, 71.2], stop=[87.8, 88.9], wide=[92.3, 95.5], music_return=[89.6, 91.0], return_steps=[89.8, 90.5, 91.2], parts=[]); Q.update(C.get("qa", {}))
for nm, a_, b_ in [("S4", T0, C["s5"]), ("S5", C["s5"], T1), ("peak voice", *Q["peak_voice"]), ("smile", *Q["smile"]), ("door hold", C["s5"] + 4.33, C["s5"] + 6.85)]:
    qa[f"I {nm}"] = round(F(mix, a_, b_), 1); qa[f"Smax {nm}"] = round(F(mix, a_, b_, lufs_m, win=3.0), 1)
bg = rbus; qa["lines"] = []
for k_, (a_, b_) in spans.items():
    lv = F(vlines[k_], a_, b_); qa["lines"].append(dict(id=k_, span=[round(a_, 2), round(b_, 2)], rel_A=round(lv - A, 1), over_bg=round(lv - F(bg, a_, b_), 1), over_music=round(lv - F(mbus, a_, b_), 1)))
qa["layers"] = {n_: round(F(y_, a_, b_) - A, 1) for n_, y_, a_, b_ in [("room after call", rbus, *Q["after_call"]), ("room at the stop", rbus, *Q["stop"]), ("room wide", rbus, *Q["wide"]), ("room hall N5-02", rbus, C["s5"] + 1.9, C["s5"] + 3.3), ("room door hold", rbus, C["s5"] + 4.9, C["s5"] + 6.8), ("room end", rbus, C["s5"] + 9, T1), ("club near", club, C["s5"] + 1.9, C["s5"] + 3.3), ("music return", mbus, *Q["music_return"]), ("music bed 50 to 52", mbus, 50, 52)]}
qa["music_under_beta_dBFS"] = round(dbp(mbus[(T >= Pk["split"] + .02) & (T < Pk["ret_t"] - .02)]), 1); qa["music_at_clicks_dBFS"] = round(dbp(mbus[(T >= Bd["out"]) & (T < Pk["t"] - .02)]), 1); qa["music_on_wide_dBFS"] = round(dbp(mbus[T >= Pk["out"]]), 1); qa["return_steps_vs_A"] = [round(F(mbus, a_, a_ + 0.7, lufs_m) - A, 1) for a_ in Q["return_steps"]]; qa["club_after_impact_dBFS"] = round(dbp(club[T >= K["stop"]]), 1)
if "score" in C:
    qa["score_vs_A"] = {n_: round(F(mbus, a_, b_) - A, 1) for n_, (a_, b_) in Q["score_windows"].items()}
    w_ = int(.5 * SR); m_ = mbus[:int((C["s5"] - T0) * SR)]; lv = [rms(m_[i:i + w_]) for i in range(0, len(m_) - w_, w_)]; qa["score_rms_lowest_S4_dB"] = round(min(lv), 1); qa["score_rms_biggest_0.5s_step_dB"] = round(float(np.abs(np.diff(lv)[8:]).max()), 1)
    qa["score_after_scene5_door_dBFS"] = round(dbp(mbus[T >= C["score"]["out"]]), 1)
    qa["foley_over_score"] = {h["id"]: round(lufs_m(y) - F(mbus, h["t"] - .2, h["t"] + .4, lufs_m), 1) for h, y in hitlog if h["id"] in ("f1", "f2", "f3", "f4", "f5", "f6", "b0", "b1", "b2", "b3", "b4a", "b4c", "b5a", "b8")}
qa["mono"] = {}
for n_, b_ in [("mix", mix), ("voices", vbus), ("room", rbus), ("foley", fbus), ("music", mbus), ("club", club)]:
    m2 = b_.mean(1, keepdims=True).repeat(2, 1); a_, c_ = span(b_); qa["mono"][n_] = round(lufs_i(m2, a_, c_) - lufs_i(b_, a_, c_), 2)
qa["mono_corr"] = round(float(np.corrcoef(mix[:, 0], mix[:, 1])[0, 1]), 2)
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
phone = ff(mix, PH); mono = mix.mean(1); sf.write(os.path.join(HERE, f"check-phone-{V}.wav"), phone.astype(np.float32), SR, subtype="FLOAT"); sf.write(os.path.join(HERE, f"check-mono-{V}.wav"), mono.astype(np.float32), SR, subtype="FLOAT")
pv, pr = ff(vbus, PH), ff(pre - vbus, PH); qa["phone_over"] = {k_: round(F(pv, a_, b_) - F(pr, a_, b_), 1) for k_, (a_, b_) in spans.items()}
qa["phone_foley"] = {h["id"]: round(lufs_m(ff(y, PH)) - A, 1) for h, y in hitlog if h["id"] in ("f2", "f4", "t2", "t3", "t6")}
pc = ff(club, PH); qa["phone_club_near"] = round(F(pc, C["s5"] + 2.7, C["s5"] + 4.1) - A, 1)
qa["parts"] = [dict(id=n_, span=[a_, b_], rel_A=round(F(vbus, a_, b_) - A, 1), over_room=round(F(vbus, a_, b_) - F(rbus, a_, b_), 1), over_music=round(F(vbus, a_, b_) - F(mbus, a_, b_), 1), phone_over=round(F(pv, a_, b_) - F(pr, a_, b_), 1)) for n_, a_, b_ in Q["parts"]]
for n_, a_, b_ in Q["parts"]:
    if n_ == "word":
        m_ = (T >= a_) & (T < b_); qa["word_nothing_but_room"] = dict(music_dBFS=round(dbp(mbus[m_]), 1), foley_dBFS=round(dbp(fbus[m_]), 1), club_dBFS=round(dbp(club[m_]), 1), hits_inside=[h["id"] for h, y in hitlog if np.abs(y[m_]).max() > db2(-90)])

# the join: C17 cut at 49.90 + this mix
c17, _ = sf.read(C17MIX, dtype="float64", always_2d=True); joined = np.concatenate([c17[:J], mix]); jp = os.path.join(HERE, f"join-check-{V}.wav"); sf.write(jp, joined.astype(np.float32), SR, subtype="PCM_24")
pre17, _ = sf.read(f"{C17}/pre-limiter.wav", start=J - SR, stop=J + 1, dtype="float64", always_2d=True)
step = float(np.abs(joined[J] - joined[J - 1]).max()); nat = float(np.percentile(np.abs(np.diff(joined[J - SR:J], axis=0)).max(1), 99.9))
Ij, tpj, sj, lj = ebur(jp)
qa["join"] = dict(sample_step=round(step, 6), natural_step_p999=round(nat, 6), rms_before_100ms=round(rms(joined[J - 4800:J]), 1), rms_after_100ms=round(rms(joined[J:J + 4800]), 1), lufs_1s_before=round(lufs_i(joined[J - 2 * SR:J]), 1), lufs_1s_after=round(lufs_i(joined[J:J + 2 * SR]), 1),
                  I_whole=Ij, tp_whole=tpj, smax_whole=sj, LRA_whole=lj, c17_S1_S2_I=round(lufs_i(c17[:J]), 1))
if "--no-whisper" not in sys.argv:
    import mlx_whisper
    from indic_transliteration import sanscript
    with tempfile.TemporaryDirectory() as d:
        for nm, a_, b_ in C["whisper"]:
            row = []
            for lab, sig in [("dry", vbus.mean(1)), ("mix", mono), ("phone", phone if phone.ndim == 1 else phone[:, 0])]:
                p = f"{d}/{lab}.wav"; sf.write(p, sig[int((a_ - T0) * SR):int((b_ - T0) * SR)].astype(np.float32), SR)
                tx = mlx_whisper.transcribe(p, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", verbose=None, condition_on_previous_text=False, temperature=0.0)["text"].strip()
                row.append(sanscript.transliterate(tx, sanscript.DEVANAGARI, sanscript.ITRANS).encode("ascii", "replace").decode())
            qa[f"heard_{nm}"] = row
json.dump(qa, open(os.path.join(HERE, f"qa-{V}.json"), "w"), indent=1); print(json.dumps(qa, indent=0)[:3800])
