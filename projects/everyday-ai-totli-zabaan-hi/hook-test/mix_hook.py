#!/usr/bin/env python3
"""Reel 8 hook (S1, 13.2 s) audio mix, v1.

Reads every placement from a cue file (default hook-test/cues-v1.json, never edited in place) and writes
render/hook-audio-<v>.wav (48 kHz stereo, mono-safe), render/stems/{voices,outside,inside,foley}.wav (pre-limiter,
they sum to the pre-limiter mix), render/hook-audio-<v>-cues.json (every event for the picture builder) and a QA
printout (loudness, true peak, limiter, per-line level vs bed, phone and mono checks).

Path follows part 2 (`video-p2/sound-v3/build.py`: make_ir, ff); not scripts/build_mix.py. No loudnorm, no loops.
Run: .venv-voice/bin/python hook-test/mix_hook.py [cues.json] [--no-whisper]
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
CUES = json.load(open(args[0] if args else os.path.join(HERE, "cues-v1.json")))
V = CUES["version"]; DUR = CUES["dur"]; N = int(round(DUR * SR)); A = CUES["A_lufs"]
OUT = os.path.join(HERE, "render"); STEMS = os.path.join(OUT, "stems"); os.makedirs(STEMS, exist_ok=True)
T = np.arange(N) / SR
events = []

# ---------------------------------------------------------------- io and dsp helpers
def rd(path):
    x, sr = sf.read(os.path.join(PROJ, path), dtype="float64", always_2d=True)
    assert sr == SR, path
    return x

def ff(x, chain):   # run a mono or stereo float array through an ffmpeg filter chain (same length back)
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        y, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
    y = y[:len(x)] if len(y) >= len(x) else np.pad(y, ((0, len(x) - len(y)), (0, 0)))
    return y[:, 0] if x.ndim == 1 else y

def butter(x, f, kind, order=2):
    sos = signal.butter(order, f, kind, fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=0)

def make_ir(rt, pre_ms, seed):   # from part 2 sound-v3/build.py
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for dd, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(dd * SR)] += g
    return ir / np.abs(ir).max() * 0.9
IRS = {k: np.stack([make_ir(v, 6 if k != "openair" else 25, 7), make_ir(v, 6 if k != "openair" else 25, 11)], 1)
       for k, v in CUES["ir"].items()}   # decorrelated L/R tails

def pan(m, p):   # constant power; p in -1..1 (scalar or per-sample array)
    th = (np.asarray(p) + 1) * np.pi / 4
    return np.stack([m * np.cos(th), m * np.sin(th)], 1)

def width(st, w):   # M/S width on a true stereo layer (mono fold unchanged)
    m = (st[:, 0] + st[:, 1]) / 2; s = (st[:, 0] - st[:, 1]) / 2 * w
    return np.stack([m + s, m - s], 1)

def place(x, t, n=N):   # put a mono or stereo clip in a full-length buffer at time t
    i = int(round(t * SR)); y = np.zeros((n,) + x.shape[1:])
    a, b = max(i, 0), min(i + len(x), n)
    if b > a: y[a:b] = x[a - i:b - i]
    return y

def edge_fade(x, fin=0.005, fout=0.005):   # no pops: at least 5 ms on every edge
    x = x.copy(); a, b = int(fin * SR), int(fout * SR)
    if a: x[:a] *= (np.sin(np.linspace(0, np.pi / 2, a)) ** 2)[:, None] if x.ndim > 1 else np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= (np.cos(np.linspace(0, np.pi / 2, b)) ** 2)[:, None] if x.ndim > 1 else np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x

def env(knots, n=N):   # gain curve in dB through (t, dB) knots, raised-cosine between knots, flat outside
    knots = sorted(knots); y = np.full(n, float(knots[0][1]))
    for (t0, d0), (t1, d1) in zip(knots, knots[1:]):
        a, b = int(t0 * SR), int(t1 * SR)
        if b > a:
            seg = d0 + (d1 - d0) * (1 - np.cos(np.pi * np.linspace(0, 1, b - a, endpoint=False))) / 2
            a2, b2 = max(a, 0), min(b, n)
            if b2 > a2: y[a2:b2] = seg[a2 - a:b2 - a]
    if int(knots[-1][0] * SR) < n: y[max(int(knots[-1][0] * SR), 0):] = knots[-1][1]
    return y

def db2(g): return 10 ** (np.asarray(g) / 20)

# ---------------------------------------------------------------- loudness (BS.1770, 48 kHz K-weighting)
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kpow(x):   # per-sample K-weighted power summed over channels
    x = x if x.ndim > 1 else x[:, None]
    z = signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x, axis=0), axis=0)
    return (z ** 2).sum(1)

def blocks(x, a=0.0, b=None, win=0.4, hop=0.1):
    p = kpow(x); b = len(p) / SR if b is None else b
    c = np.concatenate([[0], np.cumsum(p)]); w = int(win * SR); h = int(hop * SR)
    st = np.arange(int(a * SR), max(int(b * SR) - w, int(a * SR)) + 1, h)
    st = st[st + w <= len(p)]
    return (c[st + w] - c[st]) / w, st / SR

def lufs_int(x, a=0.0, b=None):   # gated integrated loudness over [a, b]
    pw, _ = blocks(x, a, b)
    pw = pw[-0.691 + 10 * np.log10(pw + 1e-30) > -70]
    if not len(pw): return -99.0
    rel = -0.691 + 10 * np.log10(pw.mean()) - 10
    pw = pw[-0.691 + 10 * np.log10(pw) > rel]
    return float(-0.691 + 10 * np.log10(pw.mean()))

def lufs_max(x, a=0.0, b=None, win=0.4):   # momentary (or short-term with win=3) max over [a, b]
    pw, _ = blocks(x, a, b, win, 0.01)
    return float(-0.691 + 10 * np.log10(pw.max() + 1e-30)) if len(pw) else -99.0

def span(x, thr=-60):   # active region of a full-length buffer (seconds)
    e = np.abs(x).max(1) if x.ndim > 1 else np.abs(x)
    idx = np.nonzero(e > db2(thr) * e.max())[0]
    return idx[0] / SR, (idx[-1] + 1) / SR

def measure(x, mode, a=None, b=None):
    if a is None: a, b = span(x)
    if mode == "max": return lufs_max(x, a, b)
    return lufs_int(x, a, b) if b - a >= 0.45 else lufs_max(x, a, b)

def room(dry_m, p, ir, under, mode="int"):   # dry mono panned + decorrelated wet, wet measured X dB under the dry
    d = pan(dry_m, p)
    wet = np.stack([signal.fftconvolve(dry_m, IRS[ir][:, c])[:len(dry_m)] for c in (0, 1)], 1)
    a, b = span(d); a2, b2 = span(wet)
    ld, lw = measure(d, mode, a, b), measure(wet, mode, a2, b2)
    return d + wet * db2(ld - under - lw)

def onset(m, rel=-20):   # first sample within rel dB of the clip's peak
    e = np.abs(m); return int(np.nonzero(e > db2(rel) * e.max())[0][0])

def at_level(x, target_rel, mode="int", a=None, b=None):   # scale so the layer reads A + target_rel
    return x * db2(A + target_rel - measure(x, mode, a, b))

def stem_limit(y, c, la=0.0005, rel=0.01):   # gain = c / local peak (centred +-0.5 ms), 10 ms release, no clipping
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    k = int(la * SR); pk = maximum_filter1d(np.abs(y).max(1), 2 * k + 1)
    g = np.minimum(1.0, c / np.maximum(pk, 1e-12)); a = np.exp(-1 / (rel * SR))
    out = g.copy()
    idx = np.nonzero(g < 1)[0]
    if len(idx):   # release only on the region around the hit (fast)
        s0, s1 = idx[0], min(idx[-1] + int(0.3 * SR), len(g))
        for n in range(s0 + 1, s1): out[n] = min(g[n], a * out[n - 1] + (1 - a) * 1.0)
    out = np.minimum(out, uniform_filter1d(out, k + 1))   # round the gain corners, never above the raw gain
    return y * out[:, None]

def add_event(t, layer, what, **kw): events.append(dict(t=round(float(t), 3), layer=layer, what=what, **kw))

# ---------------------------------------------------------------- voices
syl = CUES["syllables"]; vbus = np.zeros((N, 2)); vlines = {}
def vphrases(raw, t0, thr=-45, min_gap=0.15):   # speech phrases of a voice clip in mix time (10 ms frames over -45 dBFS)
    w = int(0.01 * SR); nb = len(raw) // w
    on = 20 * np.log10(np.sqrt((raw[:nb * w].reshape(nb, w) ** 2).mean(1)) + 1e-12) > thr
    ph = []; i = 0
    while i < nb:
        if on[i]:
            j = i
            while j < nb and on[j]: j += 1
            if ph and i * 0.01 - ph[-1][1] < min_gap: ph[-1][1] = j * 0.01
            else: ph.append([i * 0.01, j * 0.01])
            i = j
        else: i += 1
    return [[round(t0 + a, 2), round(t0 + b, 2)] for a, b in ph if b - a >= 0.05]

def vchain(m, hp, lp):
    m = butter(m, hp, "high")
    return butter(m, lp, "low") if lp else m

for v in CUES["voices"]:
    raw = rd(v["file"])[:, 0]
    if v["id"] == "v02":
        x = edge_fade(raw); full = place(x, v["t"])
        outs, ins = v["out"], v["in"]
        o = at_level(room(vchain(full, outs["hp"], outs["lp"]), v["pan"], outs["room"], outs["wet_under"]), outs["level"])
        i = at_level(room(vchain(full, ins["hp"], ins["lp"]), v["pan"], ins["room"], ins["wet_under"]), ins["level"])
        # the two chains are the same take (coherent), so the crossfade is equal-gain (raised cosine); an equal-power
        # law sums coherent signals to +3 dB mid-fade (v1 first run measured line 2 at A-3.4 instead of about A-5)
        a, b = v["xfade"]; u = np.clip((T - a) / (b - a), 0, 1); gi = (1 - np.cos(np.pi * u)) / 2
        y = o * (1 - gi)[:, None] + i * gi[:, None]
        add_event(v["t"], "voices", v["what"], file=v["file"], phrases=vphrases(raw, v["t"]))
        add_event(a, "voices", "her line 2 starts crossing from outside chain to across-the-room", until=b)
    else:
        x = edge_fade(raw)
        if v.get("comp"): x = ff(x, v["comp"])
        full = vchain(place(x, v["t"]), v["hp"], v["lp"])
        y = room(full, v["pan"], v["room"], v["wet_under"])
        if v["id"] == "v04": y = at_level(y, 0, "int", *CUES["A_span"])
        else: y = at_level(y, v["level"])
        add_event(v["t"], "voices", v["what"], file=v["file"], phrases=vphrases(raw, v["t"]))
    if "ride" in v: y = y * db2(env(v["ride"]))[:, None]          # phrase lift in mix time (dB knots)
    if "cut_at" in v:                                               # tail breaks off (her voice stops at the catch)
        a, b = v["cut_at"]; y = y * db2(env([(a, 0), (b, -90)]))[:, None]
        add_event(a, "voices", v["cut_what"], until=b)
    vlines[v["id"]] = y; vbus += y

# ---------------------------------------------------------------- outside bus (street, road, crows, scooter, dog) + glass sweep
O = CUES["outside"]; sw = O["sweep"]; obus = np.zeros((N, 2)); olay = {}
def syll_curve(under, gaps, ramp):   # 0 dB under her syllables, `gaps` dB in the gaps (smooth ramps)
    k = [(0.0, gaps)]
    for _, s, e in syl:
        k += [(s - ramp, gaps), (s, under), (e, under), (e + ramp, gaps)]
    return env(k)

def sweep_lp(x):   # time-varying lowpass via STFT magnitude mask per channel (zero-phase, no zipper)
    nper, hop = 2048, 256; out = np.zeros((N, x.shape[1]))
    for c in range(x.shape[1]):
        f, tt, Z = signal.stft(x[:, c], SR, nperseg=nper, noverlap=nper - hop)
        u = np.clip((tt - sw["t0"]) / (sw["t1"] - sw["t0"]), 0, 1); u = (1 - np.cos(np.pi * u)) / 2   # sine ease in/out
        fc = sw["f0"] * (sw["f1"] / sw["f0"]) ** u                                                      # exponential in frequency
        H = 1 / np.sqrt(1 + (f[:, None] / fc[None, :]) ** (2 * sw["order"]))
        _, y = signal.istft(Z * H, SR, nperseg=nper, noverlap=nper - hop)
        out[:, c] = y[:N] if len(y) >= N else np.pad(y, (0, N - len(y)))
    return out

drop = env([(sw["t0"], 0), (sw["t1"], -sw["drop_db"])])          # the -12 dB move on the whole outside bus
gone = env([(sw["t1"], 0), (3.30, -80)])                          # specifics fade to silence by 3.3
for L in O["layers"]:
    raw = rd(L["file"])
    if raw.shape[1] == 2: st = place(width(raw, L.get("width", 1.0)), L["t"])
    else:
        m = place(raw[:, 0], L["t"])
        if "lp" in L: m = butter(m, L["lp"][0], "low", L["lp"][1])
        if "hp" in L: m = butter(m, L["hp"][0], "high", L["hp"][1])
        if "pan_ramp" in L: p = np.interp(T, [k[0] for k in L["pan_ramp"]], [k[1] for k in L["pan_ramp"]])
        else: p = L.get("pan", 0.0)
        st = room(m, p, L["room"], L["wet_under"], "max") if "room" in L else pan(m, p)
    if raw.shape[1] == 2 and "lp" in L: st = butter(st, L["lp"][0], "low", L["lp"][1])
    mode = L.get("measure", "int")
    a, b = (0.0, sw["t0"]) if mode == "int" else (None, None)
    st = at_level(st, L["level"], mode, a, b)                   # calibrated at the open (pre-glass) level
    g = np.zeros(N)
    if "fade_in" in L: g += env([(L["fade_in"][0], -60), (L["fade_in"][1], 0)])
    if "ride_words" in L: g += syll_curve(L["ride_words"]["under"], L["ride_words"]["gaps"], L["ride_words"]["ramp"])
    if "duck_syll" in L: g += syll_curve(L["duck_syll"], 0, 0.08)
    if "ramp_db" in L: g += env(L["ramp_db"])
    for a0, b0, d in L.get("extra_duck", []): g += env([(a0 - 0.06, 0), (a0, d), (b0, d), (b0 + 0.1, 0)])
    g += drop
    if L.get("wash"):   # street: after the glass it glides to the wash levels (calibrated through the 700 Hz filter)
        wash_raw = sweep_lp(st)
        lw = lufs_int(wash_raw, 2.9, 10.1)
        hold = g[int(sw["t1"] * SR)]                              # level reached at the glass
        target = [(t, A + lv - lw) for t, lv in O["wash"]["levels"]]    # dB gain needed on the unity-filtered street
        gl = O["wash"]["glide"]
        k = [(sw["t1"], hold)]
        k += [(target[0][0], target[0][1])]
        for t, d in target[1:]: k += [(t, k[-1][1]), (t + gl, d)]
        g2 = env(k); g = np.where(T < sw["t1"], g, g2)
    else:
        g += gone
    st = st * db2(g)[:, None]
    olay[L["id"]] = st; obus += st
    for t, w in L.get("events", []): add_event(t, "outside", w)
    add_event(L["t"], "outside", L["what"], file=L["file"])

obus = sweep_lp(obus)
wo = O["wash"]; wet = np.stack([signal.fftconvolve(obus.mean(1), IRS[wo["room"]][:, c])[:N] for c in (0, 1)], 1)
wet = wet * db2(lufs_int(obus, 2.9, 10.1) - wo["wet_under"] - lufs_int(wet, 2.9, 10.1))
wet *= db2(env([(wo["wet_in"][0], -60), (wo["wet_in"][1], 0)]))[:, None]
obus = obus + wet
add_event(sw["t0"], "outside", f"glass: outside lowpass {sw['f0']} Hz to {sw['f1']} Hz and -{sw['drop_db']} dB (eased), no glass sound", until=sw["t1"])
add_event(sw["t1"], "outside", "street continues only as the window wash (700 Hz, bedroom IR); crows, road, scooter, dog gone by 3.3")

# ---------------------------------------------------------------- inside (fan)
ibus = np.zeros((N, 2))
for L in CUES["inside"]:
    m = rd(L["file"])[:, 0]
    if L.get("chain"): m = ff(m, L["chain"])
    m = place(m, L["t"])
    if "lp" in L: m = butter(m, L["lp"][0], "low", L["lp"][1])
    if "hp" in L: m = butter(m, L["hp"], "high")
    st = at_level(pan(m, L["pan"]), L["level"], "int", 3.0, 7.0)
    g = env(L["env"]) + L.get("fallback_db", 0)
    if "wobble_db" in L:   # slow drawn wobble, knots at irregular 2.5 to 4 s spacing (never a regular cycle)
        rng = np.random.default_rng(L["seed"]); t = L["t"]; k = []
        while t < DUR + 4: k.append((t, float(rng.uniform(-1, 1) * L["wobble_db"]))); t += rng.uniform(*L["wobble_gap"])
        g += env(k)
    st = st * db2(g)[:, None]; ibus += st
    add_event(L["t"], "inside", L["what"], file=L["file"])
_fe = CUES["inside"][0]["env"]; add_event(_fe[0][0], "inside", f"fan pre-laps under the glass move, full by {_fe[1][0]:.2f}")
DIP = CUES.get("dip", [6.55, 6.78, 6.80, 7.20])   # pre-click dip knots: start, down, click, recovered (v3 default)
add_event(DIP[0], "inside", f"pre-click dip: fan, tick and wash -4 dB, recover {DIP[2]:.2f} to {DIP[3]:.2f}", until=DIP[1])
add_event(11.10, "inside", "S1-09: fan rises to A-27 by 12.1; nothing else new", until=12.1)

# the pre-click dip also rides the window wash (outside stem)
dip = env([(DIP[0], 0), (DIP[1], -4), (DIP[2], -4), (DIP[3], 0)]); obus *= db2(np.where(T > 6.0, dip, 0))[:, None]

# ---------------------------------------------------------------- foley
F = CUES["foley"]; fbus = np.zeros((N, 2)); hitlog = []
for h in F["hits"]:
    m = rd(h["file"])[:, 0]
    if "hp" in h: m = butter(m, h["hp"][0], "high", h["hp"][1])
    if "lp" in h: m = butter(m, h["lp"][0], "low", h["lp"][1])
    if "trim" in h:
        m = m[:int(h["trim"] * SR)].copy(); fo = int(h["fade_out"] * SR)
        m[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2
    m = edge_fade(m)
    align = h.get("align", F["align"]); off = onset(m) / SR if align == "onset" else 0.0
    start = h["t"] - off
    y = room(place(m, start), F["pan"], F["room"], h.get("room_under", F["wet_under"]), "max")
    y = at_level(y, h["level"], "max")
    if "peak_cap_dbfs" in h:   # tame one spike on its own stem (0.5 ms lookahead peak limiter), never with the bus limiter
        c = db2(h["peak_cap_dbfs"]); pk0 = 20 * np.log10(np.abs(y).max())
        for _ in range(2):   # limit, restore the level target once, limit again
            y = stem_limit(y, c); y = at_level(y, h["level"], "max")
        y = stem_limit(y, c); h["_lim"] = (round(pk0, 1), round(20 * np.log10(np.abs(y).max()), 1))
        print(f"  {h['id']}: stem peak {pk0:+.1f} dBFS limited to {h['_lim'][1]:+.1f} dBFS on its own stem")
    fbus += y; hitlog.append((h, y))
    add_event(h["t"], "foley", h["what"], file=h["file"], file_start=round(start, 4), sync="transient" if align == "onset" else "start")

# end: 0.3 s fade on everything (Scene 2 decides the real transition)
endf = db2(env([(CUES["end_fade"][0], 0), (CUES["end_fade"][1], -80)]))[:, None]
for bus in (vbus, obus, ibus, fbus): bus *= endf
# frame 0: her voice is the first sound; no fade on the mix head (layers carry their own 0.25 s fade-ins)

pre = vbus + obus + ibus + fbus
for name, bus in [("voices", vbus), ("outside", obus), ("inside", ibus), ("foley", fbus)]:
    sf.write(os.path.join(STEMS, f"{name}.wav"), bus.astype(np.float32), SR, subtype="FLOAT")
sf.write(os.path.join(STEMS, "pre-limiter.wav"), pre.astype(np.float32), SR, subtype="FLOAT")

# ---------------------------------------------------------------- bus: 4x oversampled limiter, lookahead trimmed
B = CUES["bus"]; lim = 10 ** (B["limit_dbfs"] / 20)
chain = f"aresample={SR * B['oversample']},alimiter=limit={lim:.4f}:attack={B['attack_ms']}:release={B['release_ms']}:asc=1:level=0,aresample={SR}"
pad = np.pad(pre, ((0, SR // 10), (0, 0)))
post = ff(pad, chain)
lag = int(np.argmax(signal.correlate(post[:SR, 0], pad[:SR, 0], "full", "fft")) - (SR - 1))
mix = post[max(lag, 0):max(lag, 0) + N]
final = os.path.join(OUT, f"hook-audio-{V}.wav")
sf.write(final, mix.astype(np.float32), SR, subtype="PCM_24")

# ---------------------------------------------------------------- cue sheet for the picture builder
cue_out = dict(version=V, file=os.path.relpath(final, PROJ), sr=SR, dur=DUR, frame0="audio sample 0 = picture frame 0 (her voice starts the reel)",
               cuts=CUES["cuts"], tail=f"mix fades {CUES['end_fade'][0]} to {CUES['end_fade'][1]} s; Scene 2 decides the real join",
               silent_beats=CUES["silent_beats"], events=sorted(events, key=lambda e: e["t"]))
json.dump(cue_out, open(os.path.join(OUT, f"hook-audio-{V}-cues.json"), "w"), indent=1)

# ---------------------------------------------------------------- QA
def ebur(path, extra=""):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", f"ebur128=peak=true{extra}", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
    S = [float(s) for s in re.findall(r" S:\s*(-?[\d.]+)", r)]
    return I, tp, max(S) if S else None

print(f"\n=== hook mix {V}: {final}")
I, tp, smax = ebur(final)
pk_pre = 20 * np.log10(np.abs(pre).max())
w = int(0.01 * SR); nb = N // w   # gain reduction = RMS drop per 10 ms block where the pre-limiter block peaks within 6 dB of the ceiling
pb, mb = pre[:nb * w].reshape(nb, w * 2), mix[:nb * w].reshape(nb, w * 2)   # (sample-peak deltas on quiet hissy foley are resampler artefacts)
near = 20 * np.log10(np.abs(pb).max(1) + 1e-12) > B["limit_dbfs"] - 6
gr = np.where(near, 10 * np.log10((pb ** 2).mean(1) + 1e-20) - 10 * np.log10((mb ** 2).mean(1) + 1e-20), 0.0)
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", final, "-c:a", "aac", "-b:a", "192k", f"{d}/a.m4a"], check=True)
    Ia, tpa, _ = ebur(f"{d}/a.m4a")
print(f"integrated {I:.1f} LUFS | short-term max {smax:.1f} LUFS | true peak {tp:.1f} dBTP (after AAC 192k: {tpa:.1f} dBTP, I {Ia:.1f})")
hot = np.nonzero(gr > 0.5)[0]
print("limiter working (>0.5 dB) at: " + (", ".join(sorted({f"{i * 0.01:.2f}" for i in hot})[:20]) or "nowhere"))
print(f"pre-limiter peak {pk_pre:+.1f} dBFS (ceiling {B['limit_dbfs']}: {pk_pre - B['limit_dbfs']:+.1f} dB over) | worst limiter gain reduction {gr.max():.1f} dB at {np.argmax(gr) * 0.01:.2f} s | lookahead trimmed {lag} samples")

beds = obus + ibus + fbus
print("\nvoice lines (LUFS integrated over speech; bed = outside+inside+foley over the same span)")
lines = [tuple(r) for r in CUES.get("qa_lines", [])] or [("01 Mummy Be...ta (far)", "v01", 0.08, 1.69), ("02 Mummy Be...ta (closer)", "v02", 2.38, 3.77), ("03 chuckle", "v03", 3.08, 3.66), ("04 Beta line (A)", "v04", *CUES["A_span"])]
qa = dict(I=I, smax=smax, tp=tp, tp_aac=tpa, pre_peak=pk_pre, worst_gr=float(gr.max()), lines=[])
for name, vid, a, b in lines:
    lv = measure(vlines[vid], "int", a, b); lb = lufs_int(beds, a, b)
    print(f"  {name:28s} {lv:6.1f} LUFS = A{lv - A:+5.1f} | bed {lb:6.1f} = A{lb - A:+5.1f} | voice over bed {lv - lb:+5.1f} dB")
    qa["lines"].append(dict(line=name, lufs=round(lv, 1), rel_A=round(lv - A, 1), bed=round(lb, 1), bed_rel_A=round(lb - A, 1), over_bed=round(lv - lb, 1)))

print("\nlayers vs A (check of the calibration)")
for k, st in olay.items():
    print(f"  outside {k:9s} open (0 to 2.3) int A{lufs_int(st, 0, 2.3) - A:+6.1f} | momentary max A{lufs_max(st, 0, 2.3) - A:+6.1f}")
print(f"  window wash   3.3 to 10.1 A{lufs_int(obus, 3.3, 10.1) - A:+6.1f} | 10.6 to 11.1 A{lufs_int(obus, 10.6, 11.1) - A:+6.1f} | 11.6 to 12.9 A{lufs_int(obus, 11.6, 12.9) - A:+6.1f}")
print(f"  fan bus       3.0 to 7.0 A{lufs_int(ibus, 3.0, 7.0) - A:+6.1f} | under his line A{lufs_int(ibus, 7.3, 9.94) - A:+6.1f} | 12.1 to 12.9 A{lufs_int(ibus, 12.1, 12.9) - A:+6.1f}")
bp = signal.butter(2, [300, 8000], "bandpass", fs=SR, output="sos"); bb = signal.sosfilt(bp, beds.mean(1)); w1 = int(0.1 * SR)
fl = [(k / SR, 20 * np.log10(np.sqrt((bb[k:k + w1] ** 2).mean()) + 1e-12)) for k in range(int(2.25 * SR), int(3.30 * SR) - w1 + 1, int(0.05 * SR))]
tmin, vmin = min(fl, key=lambda r: r[1]); qa_floor = round(vmin, 1)
print(f"  window pass: phone-band (300 Hz to 8 kHz) bed RMS min {vmin:.1f} dBFS at {tmin:.2f} s over 2.25 to 3.30 (review target: not below -52)")
print(f"  room under his line (all non-voice) A{lufs_int(beds, 7.3, 9.94) - A:+6.1f}  (rule: 25 to 35 dB under speech)")
for h, y in hitlog:
    print(f"  foley {h['id']:10s} at {h['t']:5.3f} momentary max A{lufs_max(y) - A:+6.1f} (target {h['level']})")

print("\nspecifics on her syllables (momentary max of each specific inside each syllable window, rel A)")
for k in [k for k in ("scooter", "dog", "crows") if k in olay]:
    print("  " + k + ": " + ", ".join(f"{s} A{lufs_max(olay[k], a, max(b, a + 0.41)) - A:+.0f}" for s, a, b in syl if a < 3.0))

# mono and phone
mono = mix.mean(1, keepdims=True).repeat(2, 1)
corr = float(np.corrcoef(mix[:, 0], mix[:, 1])[0, 1])
print(f"\nmono fold: L/R correlation {corr:.2f}; loudness change on fold per stem (dB):")
for name, bus in [("mix", mix), ("voices", vbus), ("outside", obus), ("inside", ibus), ("foley", fbus)]:
    m2 = bus.mean(1, keepdims=True).repeat(2, 1); a, b = span(bus)
    print(f"  {name:8s} {lufs_int(m2, a, b) - lufs_int(bus, a, b):+.2f}")
phone = ff(mix, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4")
sf.write(os.path.join(OUT, "check-phone.wav"), phone.astype(np.float32), SR, subtype="FLOAT")
sf.write(os.path.join(OUT, "check-mono.wav"), mono[:, 0].astype(np.float32), SR, subtype="FLOAT")
print("phone sim (EVIDENCE C chain), each line over the rest:")
pv = ff(vbus, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4")
pb = ff(beds, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4")
for name, vid, a, b in lines:
    print(f"  {name:28s} voice {lufs_int(pv, a, b):6.1f} | bed {lufs_int(pb, a, b):6.1f} | over bed {lufs_int(pv, a, b) - lufs_int(pb, a, b):+5.1f} dB")
qa["mono_corr"] = corr; qa["window_floor_phone_db"] = qa_floor
for h, y in hitlog:
    if h["id"] in ("catch", "pull", "click"):
        yp = ff(y, "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4")
        print(f"  phone sim foley {h['id']:6s} momentary max A{lufs_max(yp) - A:+.1f}")

if "--no-whisper" not in sys.argv:
    import mlx_whisper
    from indic_transliteration import sanscript
    print("\nwords heard (whisper large-v3-turbo, hi, romanized ITRANS): dry voice file | mix | mono | phone")
    with tempfile.TemporaryDirectory() as d:
        for name, a, b in CUES.get("whisper_segments", [("line 1", 0.0, 2.2), ("line 2", 2.2, 4.0), ("line 4", 7.1, 10.1)]):
            row = []
            for lab, sig in [("dry", vbus.mean(1)), ("mix", mix.mean(1)), ("mono", mono[:, 0]), ("phone", phone[:, 0] if phone.ndim > 1 else phone)]:
                p = f"{d}/{lab}.wav"; sf.write(p, sig[int(a * SR):int(b * SR)].astype(np.float32), SR)
                txt = mlx_whisper.transcribe(p, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", verbose=None)["text"].strip()
                row.append(sanscript.transliterate(txt, sanscript.DEVANAGARI, sanscript.ITRANS).encode("ascii", "replace").decode())
            print(f"  {name}: " + " | ".join(row)); qa[f"heard_{name}"] = row
json.dump(qa, open(os.path.join(OUT, f"hook-audio-{V}-qa.json"), "w"), indent=1)
print("\ndone")
