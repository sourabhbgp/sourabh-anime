#!/usr/bin/env python3
"""Scene 4 LIGHT mix (reel eight), mix_s4l3.py = mix_s4l.py plus one option: C["music_early"], an earlier stretch of the same track
(own position, own drawn envelope, the same duck under her voice) that leads into the main music line (S4-L3: "Wounded" from the bed
struggle, creator 2026-11-09). Without "music_early" the output is the same as mix_s4l.py.
Was: Scene 4 LIGHT mix (reel eight). The repo's mixer pattern (audio-s1-light/mix_s1test.py, audio-s4-s5/mix_s4s5.py): helpers
copied, A = -13.4, the voice chain of Scenes 4/5 (treble shelf +2 dB at 1.2 kHz, HP 100), bedroom IR, voices capped on their own
stem, foley hits with room, a room bus (fan, night crickets, the day street under the time pass), ONE music line ("Wounded",
ridden toward a drawn level and ducked under her syllables), the 4x oversampled bus limiter at -2.4 dBFS, then one makeup gain to
the scene target (-15 LUFS) into a 4x oversampled true-peak limiter. No loudnorm, no loops.
Writes here: mix-<V>.wav (48 kHz 24-bit stereo), stems-<V>/, events-<V>.json, qa-<V>.json, check-phone/mono-<V>.wav,
timing-<V>.json (every anchor + her voice syllables in scene time, for the picture).
Run: .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s4-light/mix_s4l.py cues-S4L1.json [--no-whisper]"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
C = json.load(open(os.path.join(HERE, args[0]))); V = C["version"]; A = C["A_lufs"]; DUR = C["dur"]
N = int(round(DUR * SR)); T = np.arange(N) / SR
STEMS = os.path.join(HERE, f"stems-{V}"); os.makedirs(STEMS, exist_ok=True)
events = []; qa = dict(version=V, note="Measured only. Nobody has heard this mix.")

def rd(path):
    x, sr = sf.read(os.path.join(PROJ, path), dtype="float64", always_2d=True)
    if sr != SR: g_ = np.gcd(SR, sr); x = signal.resample_poly(x, SR // g_, sr // g_, axis=0)[:int(round(len(x) * SR / sr))]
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
def pan(m, p): th = (np.asarray(p) + 1) * np.pi / 4; return np.stack([m * np.cos(th), m * np.sin(th)], 1)
def width(st, w): m = (st[:, 0] + st[:, 1]) / 2; s = (st[:, 0] - st[:, 1]) / 2 * w; return np.stack([m + s, m - s], 1)
def place(x, t):
    i = int(round(t * SR)); y = np.zeros((N,) + x.shape[1:]); a, b = max(i, 0), min(i + len(x), N)
    if b > a: y[a:b] = x[a - i:b - i]
    return y
def edge(x, f=0.005):
    x = x.copy(); a = int(f * SR); r = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x[:a] *= r; x[-a:] *= r[::-1]; return x
def env(knots):
    k = sorted(map(tuple, knots)); y = np.full(N, float(k[0][1]))
    for (t0, d0), (t1, d1) in zip(k, k[1:]):
        m = (T >= t0) & (T < t1)
        if m.any(): y[m] = d0 + (d1 - d0) * (1 - np.cos(np.pi * (T[m] - t0) / (t1 - t0))) / 2
    y[T >= k[-1][0]] = k[-1][1]; return y
def db2(g): return 10 ** (np.asarray(g) / 20)
def dbp(x): return float(20 * np.log10(np.abs(x).max() + 1e-12)) if x.size else -240.0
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
def wet(m, ir): return np.stack([signal.fftconvolve(m, IRS[ir][:, c])[:len(m)] for c in (0, 1)], 1)
def span(x):
    e = np.abs(x).max(1); i = np.nonzero(e > db2(-60) * e.max())[0]; return i[0] / SR, (i[-1] + 1) / SR
def room(m, p, ir, under, mode="int"):
    d = pan(m, p); w = wet(m, ir); a, b = span(d); a2, b2 = span(w)
    f = lufs_i if mode == "int" and b - a >= 0.45 else lufs_m
    return d + w * db2(f(d, a, b) - under - f(w, a2, b2))
def ev(t, layer, what, **k): events.append(dict(t=round(float(t), 3), layer=layer, what=what, **k))
def mchain(m): return butter(ff(m, "treble=g=2:f=1200:t=s:w=0.7"), 100, "high")
def onset(m, rel=-20): e = np.abs(m); return int(np.nonzero(e > db2(rel) * e.max())[0][0])

# ---------------------------------------------------------------- voices: lines + her breaths, sobs, swallows
vbus = np.zeros((N, 2)); spans = {}; vlines = {}; vdry = np.zeros(N)
for L in C["lines"]:
    raw = rd(L["file"])[:, 0]; m = mchain(edge(raw, 0.01))
    y = room(place(m, L["start"]), L.get("pan", -0.1), "bedroom", L["wet_under"])
    t0, t1 = L["start"], L["start"] + len(m) / SR
    ca, cb = (t0 + L["cal"][0], t0 + L["cal"][1]) if "cal" in L else (t0, t1)
    y = y * db2(A + L["level"] - lufs_i(y, ca, cb))
    vbus += y; vlines[L["id"]] = y; spans[L["id"]] = (t0, t1); vdry += place(raw, L["start"])
    ev(t0, "voices", L["what"], file=L["file"], until=round(t1, 2))
fbus = np.zeros((N, 2)); hitlog = []
for h in C["hits"]:
    m = rd(h["file"])[:, 0]
    if h.get("pitch"): m = signal.resample(m, int(len(m) / h["pitch"]))
    if h.get("lp"): m = butter(m, h["lp"], "low")
    v = h.get("voice", False); m = edge(m)
    if v: m = mchain(m)
    start = h["t"] - (onset(m) / SR if h.get("align") == "onset" else 0.0)
    y = room(place(m, start), -0.1 if v else h.get("pan", 0.0), "bedroom", 16 if v else h.get("room_under", 14), "max")
    y = y * db2(A + h["level"] - lufs_m(y))
    if "tail_out" in h: y = y * db2(env([(h["tail_out"][0], 0), (h["tail_out"][1], -90)]))[:, None]
    (vbus if v else fbus)[:] += y; hitlog.append((h, y)); ev(h["t"], "voices" if v else "foley", h["what"], file=h["file"])
    if v: vdry += place(m, start)
def stem_cap(y, dbfs):   # her stop bursts: tamed on the voice stem, never on the bus
    lim = 10 ** (dbfs / 20); ch = f"aresample={SR * 4},alimiter=limit={lim:.4f}:attack=1:release=40:asc=0:level=0,aresample={SR}"
    pad = np.pad(y, ((0, SR // 10), (0, 0))); post = ff(pad, ch); a = int((C["lines"][1]["start"] + 1.0) * SR)
    lag = int(np.argmax(signal.correlate(post[a:a + SR, 0], pad[a:a + SR, 0], "full", "fft")) - (SR - 1))
    qa["voice_cap_lag_samples"] = lag; qa["voice_cap_worst_dB"] = round(dbp(y) - dbp(post[max(lag, 0):max(lag, 0) + N]), 2)
    return post[max(lag, 0):max(lag, 0) + N]
vbus = stem_cap(vbus, C["voice_cap_dbfs"])

# ---------------------------------------------------------------- room: fan, night crickets, the day street under the time pass
R = C["room"]
fan = butter(rd(R["fan_file"])[:, 0], R["fan_lp"], "low"); fan = np.pad(fan, (0, max(0, N - len(fan))))[:N]
fan = np.stack([fan, fan], 1); fan = fan * db2(A + R["fan_target"] - lufs_i(fan, 2.0, 20.0))
ng = rd(R["night_file"])[:N]; ng = np.pad(ng, ((0, max(0, N - len(ng))), (0, 0))); ng = butter(butter(ng, 2500, "low"), 200, "high")
wn = wet(ng.mean(1), "bedroom"); ng = ng + wn * db2(lufs_i(ng, 2, 30) - 12 - lufs_i(wn, 2, 30)); ng = ng * db2(A + R["night_target"] - lufs_i(ng, 2, 30))
ng = ng * db2(env([(R["night_in"][0], -60), (R["night_in"][1], 0)]))[:, None]
dy = rd(R["day_file"])[int(20 * SR):int(20 * SR) + N]; dy = butter(dy, R["day_lp"], "low")
dy = dy * db2(A + R["day_target"] - lufs_i(dy, 0, 2)) * db2(env([(R["day_out"][0], 0), (R["day_out"][1], -80)]))[:, None]; dy[T >= R["day_out"][1]] = 0
rbus = (fan + ng) * db2(env(R["call_hush"]) + env(R["cry_hush"]))[:, None] + dy
rbus = rbus * np.clip(T / R["start_fade"], 0, 1)[:, None] ** 2
ev(0.0, "room", "afternoon: fan, the street dull through the window (fades by %.1f)" % R["day_out"][1])
ev(R["night_in"][0], "room", "night: fan and far crickets (night bed), very low; nothing from the house")
ev(R["call_hush"][1][0], "room", "after her call the room thins 2 dB: silence, only the fan and far crickets")

# ---------------------------------------------------------------- music: "Wounded", ridden toward a drawn level, ducked under her
MU = C["music"]; x = place(width(decode(MU["file"], MU["pos"], DUR - MU["t"] + 1), MU["width"]), MU["t"])
ref = A + MU["seg_ref"]; x = x * db2(ref - lufs_i(x, MU["t"] + 3, min(DUR, MU["t"] + 16)))
w = int(MU["win"] * SR); lev = -0.691 + 10 * np.log10(np.convolve(kpow(x), np.ones(w) / w, "same") + 1e-12)
gain = np.clip(A + env(MU["level"]) - (ref + MU["ride"] * (lev - ref)), -60, MU["gmax"]); step_ = SR // 100; gd_ = gain[::step_]; kk = 60
gd_ = np.minimum.reduce([np.roll(gd_, s_) for s_ in range(-kk, kk + 1, 5)]); hh = np.hanning(120); gd_ = np.convolve(np.pad(gd_, 60, mode="edge"), hh / hh.sum(), "same")[60:-60]
gain = np.interp(np.arange(N), np.arange(len(gd_)) * step_, gd_)
gain = np.where(T < MU["t"], -400, gain + env([(MU["t"], -40), (MU["t"] + 1.5, 0)]))   # enters from nothing
# duck under her voiced syllables (dry voice envelope, 10 ms)
Dk = MU["duck"]; wv = int(0.01 * SR); nb = N // wv
ve = 20 * np.log10(np.sqrt((vdry[:nb * wv].reshape(nb, wv) ** 2).mean(1)) + 1e-9); on = np.repeat(ve > Dk["thr"], wv); on = np.pad(on, (0, N - len(on)))
duck = np.where(on, Dk["depth"], 0.0); ka = int(Dk["ramp_in"] * SR); kb = int(Dk["ramp_out"] * SR)
duck = np.minimum.reduce([np.roll(duck, -ka), duck]); duck = np.convolve(duck, np.hanning(kb) / np.hanning(kb).sum(), "same")
duck[T < MU["t"]] = 0
mbus = x * db2(gain + duck)[:, None]
if "music_early" in C:   # an earlier stretch of the track, calibrated on its own window, drawn envelope, ducked like the main line
    ME = C["music_early"]; xe = place(width(decode(ME["file"], ME["pos"], ME["end"] - ME["t"] + 0.5), ME.get("width", 0.7)), ME["t"])
    xe[T >= ME["end"]] = 0; xe = xe * db2(A + ME["ref"] - lufs_i(xe, *ME["cal"]))
    ge = env(ME["env"]); ge = np.where(ge <= -99.0, -400.0, ge)
    de = np.where(on, Dk["depth"], 0.0); de = np.minimum.reduce([np.roll(de, -ka), de]); de = np.convolve(de, np.hanning(kb) / np.hanning(kb).sum(), "same")
    me = xe * db2(ge + de)[:, None]; me[T < ME["t"]] = 0; mbus = mbus + me
    ev(ME["t"], "music", ME["what"], file=ME["file"], pos=ME["pos"])
ev(MU["t"], "music", MU["what"], file=MU["file"], pos=MU["pos"])

# ---------------------------------------------------------------- stems, bus, makeup, true-peak limiter
pre = vbus + rbus + fbus + mbus
for n_, b_ in [("voices", vbus), ("room", rbus), ("foley", fbus), ("music", mbus), ("pre-limiter", pre), ("nomusic", pre - mbus)]:
    sf.write(f"{STEMS}/{n_}.wav", b_.astype(np.float32), SR, subtype="PCM_24")
sf.write(f"{STEMS}/voice-dry.wav", vdry.astype(np.float32), SR, subtype="PCM_24")
Bs = C["bus"]; lim = 10 ** (Bs["limit_dbfs"] / 20)
def limit(sig, lim_lin, rel=150):
    ch = f"aresample={SR * 4},alimiter=limit={lim_lin:.4f}:attack=1:release={rel}:asc=1:level=0,aresample={SR}"
    pad = np.pad(sig, ((0, SR // 10), (0, 0))); post = ff(pad, ch); a = int((C["lines"][1]["start"] + 1.0) * SR)
    lag = int(np.argmax(signal.correlate(post[a:a + SR, 0], pad[a:a + SR, 0], "full", "fft")) - (SR - 1))
    return post[max(lag, 0):max(lag, 0) + len(sig)], lag
bus, qa["bus_lag"] = limit(pre, lim)
def ebur(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    S = [float(s) for s in re.findall(r" S:\s*(-?[\d.]+)", r)]
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]), max(S), float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1])
final = os.path.join(HERE, f"mix-{V}.wav")
mk = C["target_I"] - lufs_i(bus); tpl = 10 ** ((C["tp_ceiling"] - 0.3) / 20)
if "makeup_dB" in C: mk = C["makeup_dB"]   # fixed makeup (FINAL3's final chain): her voice at the shipped level, the limiter nearly idle
for it in range(4):   # makeup into the true-peak limiter, re-measured (the limiter takes a little off the top)
    mix, _ = limit(bus * db2(mk), tpl, 100); sf.write(final, mix.astype(np.float32), SR, subtype="PCM_24")
    I, tp, smax, lra = ebur(final)
    if ("makeup_dB" in C or abs(I - C["target_I"]) < 0.15) and tp < C["tp_ceiling"]: break
    if "makeup_dB" not in C: mk += C["target_I"] - I
    if tp >= C["tp_ceiling"]: tpl *= 10 ** (-0.3 / 20)
pk_ = bus * db2(mk); w_ = int(0.05 * SR); nb_ = N // w_
grs = 20 * np.log10(np.abs(pk_[:nb_ * w_]).reshape(nb_, -1).max(1) + 1e-12) - 20 * np.log10(np.abs(mix[:nb_ * w_]).reshape(nb_, -1).max(1) + 1e-12)
qa["final_limiter_worst_gr_dB"] = round(float(grs.max()), 2); qa["final_limiter_worst_at"] = round(float(np.argmax(grs)) * 0.05, 2)
qa["final_limiter_gr_over_1dB_s"] = round(float((grs > 1.0).sum()) * 0.05, 2)
qa.update(makeup_dB=round(mk, 2), I=I, tp=tp, smax=smax, LRA=lra, pre_peak=round(dbp(pre), 2), I_before_makeup=round(lufs_i(bus), 1))
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", final, "-c:a", "aac", "-b:a", "320k", f"{d}/a.m4a"], check=True); Ia, tpa, _, _ = ebur(f"{d}/a.m4a")
qa.update(I_aac320=Ia, tp_aac320=tpa)
G = db2(mk)   # stems in final level for the measures below
vF, rF, fF, mF = vbus * G, rbus * G, fbus * G, mbus * G
qa["windows"] = {nm: dict(I=round(lufs_i(mix, a, b), 1), Smax=round(lufs_m(mix, a, b, 3.0), 1), Mmax=round(lufs_m(mix, a, b), 1)) for nm, a, b in C["qa"]["windows"]}
qa["lines"] = [dict(id=k, span=[round(a, 2), round(b, 2)], over_room=round(lufs_i(vlines[k], a, b) - lufs_i(rbus, a, b), 1),
                    over_music=round(lufs_i(vlines[k], a, b) - lufs_i(mbus, a, b), 1)) for k, (a, b) in spans.items()]
qa["music_vs_final"] = {nm: round(lufs_i(mF, a, b), 1) for nm, a, b in C["qa"]["windows"] if b > MU["t"]}
qa["music_max_momentary_LUFS"] = round(lufs_m(mF, MU["t"], DUR), 1); qa["music_before_entry_dBFS"] = round(dbp(mF[T < MU["t"]]), 1)
qa["room_LUFS"] = {nm: round(lufs_i(rF, a, b), 1) for nm, a, b in C["qa"]["windows"]}
qa["foley_momentary_LUFS"] = {h["id"]: round(lufs_m(y * G), 1) for h, y in hitlog}
qa["mono"] = {}
for n_, b_ in [("mix", mix), ("voices", vbus), ("room", rbus), ("foley", fbus), ("music", mbus)]:
    m2 = b_.mean(1, keepdims=True).repeat(2, 1); a_, c_ = span(b_); qa["mono"][n_] = round(lufs_i(m2, a_, c_) - lufs_i(b_, a_, c_), 2)
qa["mono_corr"] = round(float(np.corrcoef(mix[:, 0], mix[:, 1])[0, 1]), 2)
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
phone = ff(mix, PH); mono = mix.mean(1)
sf.write(os.path.join(HERE, f"check-phone-{V}.wav"), phone.astype(np.float32), SR, subtype="FLOAT"); sf.write(os.path.join(HERE, f"check-mono-{V}.wav"), mono.astype(np.float32), SR, subtype="FLOAT")
pv, pr = ff(vbus, PH), ff(pre - vbus, PH); qa["phone_voice_over_rest"] = {k: round(lufs_i(pv, a, b) - lufs_i(pr, a, b), 1) for k, (a, b) in spans.items()}
qa["phone_foley"] = {h["id"]: round(lufs_m(ff(y, PH) * G), 1) for h, y in hitlog if h.get("phone_check")}
# picture timing: anchors + her voice envelope per video frame (30 fps) + syllable runs
FPS = 30; hop = SR // FPS; nf = int(np.ceil(N / hop))
fe = [round(float(20 * np.log10(np.sqrt((vdry[max(i * hop - 400, 0):i * hop + hop + 400] ** 2).mean()) + 1e-9)), 1) for i in range(nf)]
runs = []; thr = -40; w10 = int(0.01 * SR); nb = N // w10
e10 = 20 * np.log10(np.sqrt((vdry[:nb * w10].reshape(nb, w10) ** 2).mean(1)) + 1e-9); i = 0
while i < nb:
    if e10[i] > thr:
        j = i
        while j < nb and e10[j] > thr: j += 1
        if j - i >= 4: runs.append([round(i * 0.01, 2), round(j * 0.01, 2), round(float(e10[i:j].max()), 1)])
        i = j
    else: i += 1
json.dump(dict(version=V, file=os.path.relpath(final, PROJ), sr=SR, dur=DUR, fps=FPS, frame0="audio sample 0 = picture frame 0 of Scene 4",
               anchors=C["anchors"], lines={L["id"]: dict(start=L["start"], file=L["file"]) for L in C["lines"]},
               hits={h["id"]: dict(t=h["t"], what=h["what"]) for h in C["hits"]}, voice_runs_dry=runs, voice_frame_dB=fe),
          open(os.path.join(HERE, f"timing-{V}.json"), "w"))
json.dump(dict(version=V, frame0="sample 0 = Scene 4 frame 0", events=sorted(events, key=lambda e_: e_["t"])), open(os.path.join(HERE, f"events-{V}.json"), "w"), indent=1)
if "--no-whisper" not in sys.argv:
    import mlx_whisper
    from indic_transliteration import sanscript
    with tempfile.TemporaryDirectory() as d:
        for nm, a_, b_ in C["qa"]["whisper"]:
            row = []
            for lab, sig in [("dry", vbus.mean(1)), ("mix", mono), ("phone", phone if phone.ndim == 1 else phone[:, 0])]:
                p = f"{d}/{lab}.wav"; sf.write(p, sig[int(a_ * SR):int(b_ * SR)].astype(np.float32), SR)
                tx = mlx_whisper.transcribe(p, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", verbose=None, condition_on_previous_text=False, temperature=0.0)["text"].strip()
                row.append(sanscript.transliterate(tx, sanscript.DEVANAGARI, sanscript.ITRANS).encode("ascii", "replace").decode())
            qa[f"heard_{nm}"] = row
json.dump(qa, open(os.path.join(HERE, f"qa-{V}.json"), "w"), indent=1); print(json.dumps(qa, indent=0)[:5000])
