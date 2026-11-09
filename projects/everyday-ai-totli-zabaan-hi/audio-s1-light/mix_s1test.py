#!/usr/bin/env python3
"""S1 TEST COPY (2026-11-03, audio-s1-test/): one change, the street calibration window may end at 0.9 s when the glass sweep is moved before frame 0 (the room from frame 0). Original: Reel 8, Scenes 1 to 3: the complete audio, one mix (Scene 1 = the locked hook v3f, unchanged; Scenes 2 and 3 new).

This is hook-test/audio-v3/mix_v3.py (the v3f mix) extended, not rewritten: every helper and every Scene 1 step is the
same code, so cues-A/B.json (built from cues-v3f.json by build_cues.py) reproduce Scene 1 sample for sample (null test:
null_test.py). Added: optional rides on the window wash (the time cut), foley hits with their own filters, room, fade
knots and bus (outside layers after the glass: night bed, far dog, the bike), and a MUSIC bus (one track, drawn envelope,
ducked under every line). Writes, in audio-s1-s3/: mix-<V>.wav (48 kHz 24-bit stereo), stems-<V>/{voices,outside,inside,
foley,music,pre-limiter}.wav and layer-<id>.wav, events-<V>.json, check-phone-<V>.wav, check-mono-<V>.wav, qa-<V>.json.
No loudnorm, no loops. Run: .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s1-s3/mix_s1s3.py cues-A.json [--no-whisper]
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
CUE_PATH = args[0] if os.path.isabs(args[0]) or os.path.exists(args[0]) else os.path.join(HERE, args[0]); CUES = json.load(open(CUE_PATH))
V = CUES["version"]; DUR = CUES["dur"]; N = int(round(DUR * SR)); A = CUES["A_lufs"]
# outputs are named by the cue version, so a new version never overwrites an earlier one; the builder's first mix
# (cues.json, internally "v3d") keeps its original names. Keyed on the cue file, since the later Beta re-voice is also "v3d".
LEG = False
OUT = HERE; STEMS = os.path.join(OUT, f"stems-{V}"); os.makedirs(STEMS, exist_ok=True)
NAME = dict(final=f"mix-{V}.wav", events=f"events-{V}.json", phone=f"check-phone-{V}.wav", mono=f"check-mono-{V}.wav", qa=f"qa-{V}.json")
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

def speech_onset(m, rel=-30):   # first 10 ms frame within rel dB of the clip's loudest frame (seconds)
    w = int(0.01 * SR); nb = len(m) // w
    e = 20 * np.log10(np.sqrt((m[:nb * w].reshape(nb, w) ** 2).mean(1)) + 1e-12)
    return int(np.nonzero(e > e.max() + rel)[0][0]) * 0.01

def vphrases(raw, t0, thr=-45, min_gap=0.15):   # speech phrases of a voice clip in mix time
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

# ---------------------------------------------------------------- voices
vbus = np.zeros((N, 2)); vlines = {}; spans = {}; beta_spans = []
for v in CUES["voices"]:
    raw = rd(v["file"])[:, 0]
    if v.get("eq"): raw = ff(raw, v["eq"])   # v3b: presence EQ (Mummy's very dark voice loses 7 dB on a phone speaker)
    if v.get("comp"): raw = ff(raw, v["comp"])
    x = edge_fade(raw); t0 = v["onset"] - speech_onset(raw)
    full = place(x, t0)
    ph = vphrases(raw, t0); a, b = ph[0][0], ph[-1][1]; spans[v["id"]] = (a, b)
    if v["id"].startswith("b"): beta_spans.append((a, b))
    if "out" in v:   # line crosses the glass: through-the-window chain crossfaded (equal gain, coherent) into close
        o, i = v["out"], v["in"]
        yo = room(vchain(full, o["hp"], o["lp"]), v["pan"], o["room"], o["wet_under"])
        yi = room(vchain(full, i["hp"], i["lp"]), v["pan"], i["room"], i["wet_under"])
        yi = at_level(yi, v["level"], "int", v["xfade"][1], b)        # close part sets A
        yo = at_level(yo, o["level"], "int", a, b)
        xa, xb = v["xfade"]; u = np.clip((T - xa) / (xb - xa), 0, 1); gi = (1 - np.cos(np.pi * u)) / 2
        y = yo * (1 - gi)[:, None] + yi * gi[:, None]
        add_event(xa, "voices", "Beta's line 1 opens from through-the-window to close as the camera passes the glass", until=xb)
    else:
        y = room(vchain(full, v["hp"], v["lp"]), v["pan"], v["room"], v["wet_under"])
        y = at_level(y, v["level"], "int", a, b)
    if "ride" in v: y = y * db2(env([tuple(k) for k in v["ride"]]))[:, None]   # a small level ride inside a line (dB knots, mix time)
    add_event(a, "voices", v["what"], file=v["file"], emotion=v["emotion"], phrases=ph, until=b)
    vlines[v["id"]] = y; vbus += y

def under_beta(depth, ramp_in=0.12, ramp_out=0.35):   # dB curve: `depth` under each Beta line, smooth, recovers after
    k = [(0.0, 0.0)]
    for a, b in beta_spans: k += [(a - ramp_in, 0.0), (a, depth), (b, depth), (b + ramp_out, 0.0)]
    return env(sorted(k))

# ---------------------------------------------------------------- outside bus + the glass
O = CUES["outside"]; sw = O["sweep"]; obus = np.zeros((N, 2)); olay = {}
def sweep_lp(x):   # time-varying lowpass via STFT magnitude mask per channel (zero-phase, no zipper), from v1
    nper, hop = 2048, 256; out = np.zeros((N, x.shape[1]))
    for c in range(x.shape[1]):
        f, tt, Z = signal.stft(x[:, c], SR, nperseg=nper, noverlap=nper - hop)
        u = np.clip((tt - sw["t0"]) / (sw["t1"] - sw["t0"]), 0, 1); u = (1 - np.cos(np.pi * u)) / 2
        fc = sw["f0"] * (sw["f1"] / sw["f0"]) ** u
        H = 1 / np.sqrt(1 + (f[:, None] / fc[None, :]) ** (2 * sw["order"]))
        _, y = signal.istft(Z * H, SR, nperseg=nper, noverlap=nper - hop)
        out[:, c] = y[:N] if len(y) >= N else np.pad(y, (0, N - len(y)))
    return out

drop = env([(sw["t0"], 0), (sw["t1"], -sw["drop_db"])])
gone = env([(sw["t1"], 0), (O["gone_by"], -80)])
street = np.zeros((N, 2))
for L in O["layers"]:
    raw = rd(L["file"])
    if raw.shape[1] == 2:
        st = place(width(raw, L.get("width", 1.0)), L["t"])
        if "lp" in L: st = butter(st, L["lp"][0], "low", L["lp"][1])
    else:
        m = place(raw[:, 0], L["t"])
        if "lp" in L: m = butter(m, L["lp"][0], "low", L["lp"][1])
        p = np.interp(T, [k[0] for k in L["pan_ramp"]], [k[1] for k in L["pan_ramp"]]) if "pan_ramp" in L else L.get("pan", 0.0)
        st = pan(m, p)
    mode = L.get("measure", "int")
    st = at_level(st, L["level"], mode, 0.0, max(sw["t0"], 0.9)) if mode == "int" else at_level(st, L["level"], "max", 0.0, sw["t1"])
    g = np.zeros(N)
    if "fade_in" in L: g += env([(L["fade_in"][0], -60), (L["fade_in"][1], 0)])
    g += drop
    if not L.get("wash"): g += gone
    st = st * db2(g)[:, None]
    if L.get("wash"): street = st
    else: olay[L["id"]] = st
    obus += st
    add_event(max(L["t"], 0), "outside", L["what"], file=L["file"])
obus = sweep_lp(obus); street_f = sweep_lp(street)
# after the glass the street is a dull wash: calibrate the post-glass gain on the filtered street alone
W = O["wash"]; lw = lufs_int(street_f, 2.5, 9.5)
g_wash = A + W["level"] - lw
wk = [(sw["t1"], 0.0), (sw["t1"] + W["glide"], g_wash), (W["late_from"][0], g_wash), (W["late_from"][1], g_wash + W["level_late"] - W["level"])]
gpost = env(wk) + under_beta(O["duck_under_beta"])
if W.get("ride"): gpost = gpost + env(W["ride"])   # S1-S3: the street thins at the time cut (knots in dB, flat before the first)
gpost = np.where(T < sw["t1"], 0.0, gpost)
obus = obus * db2(gpost)[:, None]
wet = np.stack([signal.fftconvolve(obus.mean(1), IRS[W["room"]][:, c])[:N] for c in (0, 1)], 1)
wet = wet * db2(lufs_int(obus, 2.5, 9.5) - W["wet_under"] - lufs_int(wet, 2.5, 9.5)) * db2(env([(sw["t0"], -60), (sw["t1"], 0)]))[:, None]
obus = obus + wet
add_event(sw["t0"], "outside", f"glass: outside lowpass {sw['f0']} Hz to {sw['f1']} Hz and -{sw['drop_db']} dB (eased), no glass sound, no whoosh", until=sw["t1"])
add_event(sw["t1"], "outside", f"street continues only as the window wash (700 Hz, bedroom IR), A{W['level']}; crows, road, scooter gone by {O['gone_by']}")

# ---------------------------------------------------------------- inside (fan)
ibus = np.zeros((N, 2)); ilay = {}
for L in CUES["inside"]:
    m = place(rd(L["file"])[:, 0], L["t"])
    if "lp" in L: m = butter(m, L["lp"][0], "low", L["lp"][1])
    st = at_level(pan(m, L["pan"]), L["level"], "int", 2.0, 9.0)
    g = env(L["fade"]) + under_beta(L.get("duck_under_beta", 0))
    if "hold_lift" in L: g += env(L["hold_lift"])
    if "wobble_db" in L:   # slow drawn wobble, knots at irregular 2.5 to 4 s spacing (never a regular cycle)
        rng = np.random.default_rng(L["seed"]); t = L["t"]; k = []
        while t < DUR + 4: k.append((t, float(rng.uniform(-1, 1) * L["wobble_db"]))); t += rng.uniform(*L["wobble_gap"])
        g += env(k)
    st = st * db2(g)[:, None]; ilay[L["id"]] = st; ibus += st
    add_event(L["t"], "inside", L["what"], file=L["file"])
D = CUES["dip"]; dip = db2(env([(D[0], 0), (D[1], -5), (D[2], -5), (D[3], 0)]))[:, None]
ibus *= dip; obus *= dip
add_event(D[0], "inside", f"before the hit: fan and wash dip 5 dB, back by {D[3]:.2f}", until=D[2])

# ---------------------------------------------------------------- foley
F = CUES["foley"]; fbus = np.zeros((N, 2)); hitlog = []
for h in F["hits"]:
    m = rd(h["file"])[:, 0]
    if h.get("pitch"): m = signal.resample(m, int(len(m) / h["pitch"]))
    if h.get("hp"): m = butter(m, h["hp"], "high")   # S1-S3 additions: per-hit filters (perspective: hall, outside)
    if h.get("lp"): m = butter(m, h["lp"], "low")
    m = edge_fade(m)
    off = onset(m) / SR if h.get("align") == "onset" else 0.0
    start = h["t"] - off
    mmode = h.get("measure", "max")
    y = room(place(m, start), h.get("pan", F["pan"]), h.get("room", F["room"]), h.get("room_under", F["wet_under"]), mmode)
    y = at_level(y, h["level"], mmode, *(h["measure_win"] if "measure_win" in h else (None, None)))
    if "fade" in h: y = y * db2(env(h["fade"]))[:, None]
    if "tail_out" in h:   # fade the dry and reverberant tail out by a fixed mix time (keeps the next word clear)
        y = y * db2(env([(h["tail_out"][0], 0), (h["tail_out"][1], -90)]))[:, None]
    if "peak_cap_dbfs" in h:   # tame the hit's spike on its own stem, never with the bus limiter
        c = db2(h["peak_cap_dbfs"]); pk0 = 20 * np.log10(np.abs(y).max())
        for _ in range(2): y = stem_limit(y, c); y = at_level(y, h["level"], "max")
        y = stem_limit(y, c); h["_lim"] = (round(pk0, 1), round(20 * np.log10(np.abs(y).max()), 1))
        print(f"  {h['id']}: stem peak {pk0:+.1f} dBFS limited to {h['_lim'][1]:+.1f} dBFS on its own stem")
    if h.get("bus") == "outside": obus += y; olay[h["id"]] = y
    else: fbus += y
    hitlog.append((h, y))
    add_event(h["t"], "foley", h["what"], file=h["file"], sync="transient" if h.get("align") == "onset" else "start")

# ---------------------------------------------------------------- music (S1-S3 addition): one track, drawn envelope, ducked under lines
mbus = np.zeros((N, 2)); MU = CUES.get("music")
if MU:
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(MU["file_offset"]), "-i", os.path.join(PROJ, MU["file"]), "-ac", "2", "-ar", str(SR),
                        "-c:a", "pcm_f32le", f"{d}/m.wav"], check=True)
        mraw, _ = sf.read(f"{d}/m.wav", dtype="float64", always_2d=True)
    mx = place(width(mraw, MU.get("width", 1.0)), MU["t"])   # M/S width < 1: the piano is recorded wide (mono fold)
    if MU.get("lp"): mx = butter(mx, MU["lp"], "low")
    if "cal_src" in MU:   # calibrate on the file itself (seconds after file_offset) when that window is past the end of this mix
        src_ = width(mraw, MU.get("width", 1.0))[int(MU["cal_src"][0] * SR):int(MU["cal_src"][1] * SR)]
        mx = mx * db2(A + MU["cal_level"] - lufs_int(src_))
    else:
        cal_a, cal_b = MU["cal_win"]
        mx = mx * db2(A + MU["cal_level"] - lufs_int(mx, cal_a, cal_b))   # env 0 dB = the music reads A+cal_level over cal_win
    g = env(MU["env"]); g = np.where(g <= -99.0, -400.0, g)   # -100 knots mean true silence (no -60 dB residue)
    duck = np.zeros(N)   # per line: down `depth` from ramp_in before the line's first word to its last, back over `recover`
    for v in CUES["voices"]:
        dd = MU["duck"].get(v["id"], MU["duck"].get(v["id"][0], 0))
        if not dd: continue
        a, b = spans[v["id"]]
        duck = np.minimum(duck, env([(a - MU["duck_in"], 0.0), (a, dd), (b, dd), (b + MU["duck_out"], 0.0)]))
    mbus = mx * db2(g + duck)[:, None]
    add_event(MU["t"], "music", MU["what"], file=MU["file"], file_offset=MU["file_offset"])
    for k_ in MU.get("marks", []): add_event(k_[0], "music", k_[1])

endf = db2(env([tuple(k) for k in CUES["end_knots"]] if "end_knots" in CUES else [(CUES["end_fade"][0], 0), (CUES["end_fade"][1], -80)]))[:, None]   # end_knots: a fade heard over its whole length (0 to -80 dB in 1 s is gone in 0.4 s)
for bus in (vbus, obus, ibus, fbus, mbus): bus *= endf
pre = vbus + obus + ibus + fbus + mbus
for name, bus in [("voices", vbus), ("outside", obus), ("inside", ibus), ("foley", fbus), ("music", mbus), ("pre-limiter", pre)]:
    sf.write(os.path.join(STEMS, f"{name}.wav"), bus.astype(np.float32), SR, subtype="PCM_24")
for k, y in list(olay.items()) + list(ilay.items()):
    sf.write(os.path.join(STEMS, f"layer-{k}.wav"), (y * endf).astype(np.float32), SR, subtype="PCM_24")
for h, y in hitlog: sf.write(os.path.join(STEMS, f"layer-{h['id']}.wav"), (y * endf).astype(np.float32), SR, subtype="PCM_24")
sf.write(os.path.join(STEMS, "nomusic.wav"), (pre - mbus).astype(np.float32), SR, subtype="PCM_24")   # for music alternates

# ---------------------------------------------------------------- bus: 4x oversampled limiter
B = CUES["bus"]; lim = 10 ** (B["limit_dbfs"] / 20)
chain = f"aresample={SR * B['oversample']},alimiter=limit={lim:.4f}:attack={B['attack_ms']}:release={B['release_ms']}:asc=1:level=0,aresample={SR}"
pad = np.pad(pre, ((0, SR // 10), (0, 0)))
post = ff(pad, chain)
lag = int(np.argmax(signal.correlate(post[:SR, 0], pad[:SR, 0], "full", "fft")) - (SR - 1))
mix = post[max(lag, 0):max(lag, 0) + N]
final = os.path.join(OUT, NAME["final"])
sf.write(final, mix.astype(np.float32), SR, subtype="PCM_24")
json.dump(dict(version=V, file=os.path.relpath(final, PROJ), sr=SR, dur=DUR, frame0="audio sample 0 = picture frame 0",
               beta_first_word=CUES["voices"][0]["onset"], camera=CUES["camera"], events=sorted(events, key=lambda e: e["t"])),
          open(os.path.join(OUT, NAME["events"]), "w"), indent=1)

# ---------------------------------------------------------------- QA
def ebur(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
    S = [float(s) for s in re.findall(r" S:\s*(-?[\d.]+)", r)]; LRA = float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1])
    return I, tp, max(S) if S else None, LRA
I, tp, smax, lra = ebur(final); pk_pre = 20 * np.log10(np.abs(pre).max())
w = int(0.01 * SR); nb = N // w
pb, mb = pre[:nb * w].reshape(nb, w * 2), mix[:nb * w].reshape(nb, w * 2)
near = 20 * np.log10(np.abs(pb).max(1) + 1e-12) > B["limit_dbfs"] - 6
gr = np.where(near, 10 * np.log10((pb ** 2).mean(1) + 1e-20) - 10 * np.log10((mb ** 2).mean(1) + 1e-20), 0.0)
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", final, "-c:a", "aac", "-b:a", "192k", f"{d}/a.m4a"], check=True)
    Ia, tpa, _, _ = ebur(f"{d}/a.m4a")
print(f"\n=== {final}\nintegrated {I:.1f} LUFS | LRA {lra:.1f} LU | short-term max {smax:.1f} | true peak {tp:.1f} dBTP (after AAC 192k: {tpa:.1f} dBTP, I {Ia:.1f})")
print(f"pre-limiter peak {pk_pre:+.1f} dBFS ({pk_pre - B['limit_dbfs']:+.1f} dB over the ceiling) | worst limiter gain reduction {gr.max():.1f} dB at {np.argmax(gr) * 0.01:.2f} s")
beds = obus + ibus + fbus + mbus; bg = obus + ibus
qa = dict(version=V, I=I, LRA=lra, smax=smax, tp=tp, tp_aac=tpa, I_aac=Ia, pre_peak=pk_pre, worst_gr=float(gr.max()), lines=[], layers={})
print("\nvoice lines: level (LUFS over speech) | background (outside+inside, no foley) | voice over background")
for v in CUES["voices"]:
    a, b = spans[v["id"]]; lv = lufs_int(vlines[v["id"]], a, b); lb = lufs_int(bg, a, b); lm = lufs_int(mbus, a, b) if MU else -99
    print(f"  {v['id']} {a:5.2f}-{b:5.2f}  {lv:6.1f} = A{lv - A:+5.1f} | bg {lb:6.1f} = A{lb - A:+5.1f} | over bg {lv - lb:+5.1f} dB | music under it {lv - lm:+5.1f} dB")
    qa["lines"].append(dict(id=v["id"], span=[a, b], lufs=round(lv, 1), rel_A=round(lv - A, 1), bg=round(lb, 1), over_bg=round(lv - lb, 1), over_music=round(lv - lm, 1)))
print("\nlayers")
def rep(name, y, a, b, mode="int"):
    v = lufs_int(y, a, b) if mode == "int" else lufs_max(y, a, b); qa["layers"][f"{name} {a}-{b} {mode}"] = round(v - A, 1)
    print(f"  {name:26s} {a:5.2f}-{b:5.2f} {mode:3s} A{v - A:+6.1f}  ({v:6.1f} LUFS)")
rep("outside, open street", obus, 0.0, 0.9); rep("outside, before first word", obus, 0.0, 0.5)
for k, y in olay.items(): rep(f"  {k} (momentary max)", y, 0.0, 1.5, "max")
HOLD = (18.0, 19.7) if LEG or V == "v3b" else (round(CUES["end_fade"][0] - 1.75, 2), round(CUES["end_fade"][0] - 0.05, 2))   # v3c+: the last 1.7 s before the end fade
rep("window wash", obus, 2.5, 9.5); rep("window wash, final hold", obus, *HOLD)
rep("fan bus, gaps", ibus, 2.95, 3.55); rep("fan bus under Beta 2", ibus, *spans["b2"]); rep("fan bus, final hold", ibus, *HOLD)
rep("background under Beta 2", bg, *spans["b2"]); rep("all non-voice, final hold", beds, *HOLD)
if "hold_after_hit" in CUES: rep("everything, the hold after the hit", mix, *CUES["hold_after_hit"])
for nm, a, b in CUES.get("qa_windows", []):   # S1-S3: per scene and per beat
    rep(f"MIX {nm}", mix, a, b); qa[f"I {nm}"] = round(lufs_int(mix, a, b), 1); qa[f"Smax {nm}"] = round(lufs_max(mix, a, b, 3.0), 1)
    print(f"      short-term max {lufs_max(mix, a, b, 3.0):6.1f} LUFS")
    if MU: rep(f"  music {nm}", mbus, a, b)
for h, y in hitlog: rep(f"foley {h['id']}", y, max(h["t"] - 0.1, 0), h["t"] + 0.9, "max")
print("\nmono fold (loudness change per stem):")
mono = mix.mean(1, keepdims=True).repeat(2, 1); corr = float(np.corrcoef(mix[:, 0], mix[:, 1])[0, 1])
for name, bus in [("mix", mix), ("voices", vbus), ("outside", obus), ("inside", ibus), ("foley", fbus)] + ([("music", mbus)] if MU else []):
    m2 = bus.mean(1, keepdims=True).repeat(2, 1); a, b = span(bus)
    print(f"  {name:8s} {lufs_int(m2, a, b) - lufs_int(bus, a, b):+.2f} dB"); qa[f"mono_{name}"] = round(lufs_int(m2, a, b) - lufs_int(bus, a, b), 2)
print(f"  L/R correlation {corr:.2f}"); qa["mono_corr"] = corr
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
phone = ff(mix, PH); sf.write(os.path.join(OUT, NAME["phone"]), phone.astype(np.float32), SR, subtype="FLOAT")
sf.write(os.path.join(OUT, NAME["mono"]), mono[:, 0].astype(np.float32), SR, subtype="FLOAT")
pv, pb2 = ff(vbus, PH), ff(beds, PH)
print("phone sim (EVIDENCE C chain), voice over everything else:")
for v in CUES["voices"]:
    a, b = spans[v["id"]]; d_ = lufs_int(pv, a, b) - lufs_int(pb2, a, b)
    print(f"  {v['id']} over rest {d_:+5.1f} dB"); qa[f"phone_over_{v['id']}"] = round(d_, 1)
for h, y in hitlog:
    if h["id"] in ("clatter", "clang", "clack", "knock", "skitter", "splash", "scrape", "button", "door") or h.get("phone_check"):
        yp = ff(y, PH); print(f"  phone foley {h['id']:8s} momentary max A{lufs_max(yp) - A:+.1f}")
if "--no-whisper" not in sys.argv:
    import mlx_whisper
    from indic_transliteration import sanscript
    print("\nwords heard (whisper large-v3-turbo, hi, romanized): dry voices | mix | mono | phone")
    with tempfile.TemporaryDirectory() as d:
        for name, a, b in CUES["whisper_segments"]:
            row = []
            for lab, sig in [("dry", vbus.mean(1)), ("mix", mix.mean(1)), ("mono", mono[:, 0]), ("phone", phone[:, 0] if phone.ndim > 1 else phone)]:
                p = f"{d}/{lab}.wav"; sf.write(p, sig[int(a * SR):int(b * SR)].astype(np.float32), SR)
                txt = mlx_whisper.transcribe(p, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="hi", verbose=None, condition_on_previous_text=False, temperature=0.0)["text"].strip()
                row.append(sanscript.transliterate(txt, sanscript.DEVANAGARI, sanscript.ITRANS).encode("ascii", "replace").decode())
            print(f"  {name}: " + " | ".join(row)); qa[f"heard_{name}"] = row
json.dump(qa, open(os.path.join(OUT, NAME["qa"]), "w"), indent=1)
print("\ndone")
