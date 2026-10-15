# Room-sound TRIAL (Sourabh 2026-10-07: a varied, NEVER-looping room sound, 25 to 35 dB under speech; anything that could
# read as a machine hum stays out). Everything is synthesized here from seeded noise: no loops, no steady tone, no file.
#   her room (S1 until the crash): a ceiling fan that drifts (broadband swish, blade rate wandering 2.6 to 3.3 Hz,
#       depth and level drifting) + far crickets through the open window (irregular, varied pitch)
#   his room (S2, S3 search, S4 except the daytime memory, S5, S6 first shot): still night air (dark pink noise, slow
#       level drift) + far crickets through the window over his bed (rarer) + two far vehicles passing on the road
#   the hall (S3 almirah, S6 from the walk, S7, S8, S9): darker, quieter air, no window, one far vehicle in the S3 search
# The clock ticks are already in the scene foley (S1 to S5, S7), so no clock here.
# build(N, offsets, D, ref) -> (stereo array in pre-G1 stem scale, info). ref = close-dialogue loudness in the same scale.
import numpy as np
from scipy.signal import butter, sosfilt, welch
from lib import SR, gated_lufs, lufs
import subprocess

def smooth(n, rate_hz, seed, ctrl=50):
    """A smooth random curve, zero mean, unit std, with energy below rate_hz (never periodic)."""
    rng = np.random.default_rng(seed); m = int(n / SR * ctrl) + 8
    c = sosfilt(butter(2, rate_hz, fs=ctrl, output="sos"), rng.standard_normal(m + 200))[200:]
    c = (c - c.mean()) / (c.std() + 1e-12); return np.interp(np.arange(n) / SR * ctrl, np.arange(m), c)

def pink(n, seed, ch=2):
    rng = np.random.default_rng(seed); out = []
    for c in range(ch):
        X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); f[0] = f[1]
        y = np.fft.irfft(X / np.sqrt(f), n); out.append(y / y.std())
    return np.stack(out, 1)

def band(x, lo, hi, order=2):
    sos = []
    if lo: sos.append(butter(order, lo, "highpass", fs=SR, output="sos"))
    if hi: sos.append(butter(order, hi, "lowpass", fs=SR, output="sos"))
    return sosfilt(np.vstack(sos), x, axis=0)

def fan(n, seed):
    x = band(pink(n, seed), 220, 2600)
    rate = 2.95 + 0.18 * smooth(n, 0.05, seed + 1)                 # blade pass wanders 2.6 to 3.3 Hz
    ph = 2 * np.pi * np.cumsum(rate) / SR
    depth = 0.32 + 0.08 * smooth(n, 0.04, seed + 2)                 # swish depth about 2 to 3 dB
    am = 1 + depth * ((0.5 + 0.5 * np.cos(ph)) ** 2 - 0.375)
    lvl = 10 ** (1.2 * smooth(n, 0.06, seed + 3) / 20)              # +-1.2 dB slow drift
    return x * (am * lvl)[:, None]

def air(n, seed, lo, hi):
    return band(pink(n, seed), lo, hi) * (10 ** (1.0 * smooth(n, 0.05, seed + 5) / 20))[:, None]

def crickets(n, seed, mean_gap, t_from=0.0):
    """Sparse far crickets: groups of 2 to 5 three-pulse chirps, 4.1 to 4.9 kHz, random gaps, random pan."""
    rng = np.random.default_rng(seed); y = np.zeros((n, 2)); t = t_from + rng.exponential(mean_gap)
    while t < n / SR - 1:
        f0 = rng.uniform(4100, 4900); pan = rng.uniform(0.3, 0.7); lvl = 10 ** (rng.uniform(-4, 0) / 20)
        for k in range(rng.integers(2, 6)):
            for p in range(3):
                a = int((t + k * rng.uniform(0.32, 0.42) + p * 0.035) * SR); m = int(0.018 * SR)
                if a + m >= n: break
                tt = np.arange(m) / SR; s = np.sin(2 * np.pi * f0 * (1 + 0.004 * rng.standard_normal()) * tt) * np.hanning(m) * lvl
                y[a:a + m, 0] += s * (1 - pan); y[a:a + m, 1] += s * pan
        t += 1.6 + rng.exponential(mean_gap)
    return band(y, 2500, 6500)

def vehicle(n, t0, dur, seed, lr=True):
    """A far vehicle passing on the road: low band noise swelling and fading, its band opening a little at the
    closest point, panning across. One-shot, never repeated."""
    rng = np.random.default_rng(seed); y = np.zeros((n, 2)); a, m = int(t0 * SR), int(dur * SR)
    if a >= n: return y
    m = min(m, n - a); u = np.linspace(0, 1, m)
    e = np.where(u < 0.55, np.sin(np.pi / 2 * u / 0.55) ** 3, np.cos(np.pi / 2 * (u - 0.55) / 0.45) ** 2)
    x = pink(m, seed, 1)[:, 0]; lo = band(x, 60, 380, 2); hi = band(x, 380, 1100, 2)
    s = (lo + hi * 0.35 * e) * e * (1 + 0.15 * smooth(m, 1.5, seed + 9))
    pan = np.linspace(0.25, 0.75, m) if lr else np.linspace(0.75, 0.25, m)
    y[a:a + m, 0] = s * np.sqrt(1 - pan); y[a:a + m, 1] = s * np.sqrt(pan); return y

def set_lufs(x, target):
    return x * 10 ** ((target - gated_lufs(x)) / 20)

def presence(n, spans):
    """spans: (start, end, fade_in, fade_out) in reel seconds -> equal-power weight curve."""
    w = np.zeros(n)
    for a, b, fi, fo in spans:
        A, B = int(a * SR), min(int(b * SR), n); w[A:B] = 1
        if fi: k = min(int(fi * SR), B - A); w[A:A + k] = np.sin(np.linspace(0, np.pi / 2, k)) ** 2
        if fo: k = int(fo * SR); w[max(0, B - k):B] = np.cos(np.linspace(0, np.pi / 2, B - max(0, B - k))) ** 2
    return w

def build(n, o, D, ref, crash_t=5.20, room_from=None):
    end = n / SR; S = lambda k, t: o[k] + t            # scene k (0 = S1) local time t -> reel time
    H3 = float(subprocess.run(["python3", "video-p2/s3/make_s3.py", "--hall"], capture_output=True, text=True, check=True).stdout)   # S3's first hall shot (v7 4.20, v8 3.00)
    _s4 = __import__("json").loads(subprocess.run(["python3", "video-p2/s4/make_s4.py", "--times"], capture_output=True, text=True, check=True).stdout)["start"]
    crash = S(0, crash_t); hall3 = S(2, H3); s4 = S(3, 0); mem_a, mem_b = S(3, _s4["x1"]), S(3, _s4.get("pq", _s4["bk"])); s6walk = S(5, float(subprocess.run(["python3", "video-p2/s6/make_s6.py", "--walk"], capture_output=True, text=True, check=True).stdout))   # draft11 0.90   # the memory (v5 7.60, 12.20)
    info = {}
    # --- her room
    her_bed = set_lufs(fan(n, 101), ref - 28); her_cr = set_lufs(crickets(n, 202, 2.2), ref - 33)
    # room_from (S1 v14c, 2026-10-08, Sourabh): before the clang only the clock; her room comes in AFTER the clang (1.0 s rise
    # under her line) and crosses into his room at the S1/S2 cut. None: the v13/v14 design (her room until the crash, then silence)
    w_her = presence(n, [(0.0, crash, 0.05, 0.03)] if room_from is None else [(S(0, room_from), o[1] + 0.6, 1.0, 0.6)])
    # --- his room
    his_bed = set_lufs(air(n, 303, 70, 900), ref - 31); his_cr = set_lufs(crickets(n, 404, 4.5, 0.5), ref - 35)
    veh = vehicle(n, S(3, 1.2), 6.0, 505, True) + vehicle(n, S(4, 13.8), 6.5, 606, False)
    his_veh = veh * 10 ** ((ref - 26 - max(lufs(veh[int(S(3, 3.8) * SR):int(S(3, 4.6) * SR)]), lufs(veh[int(S(4, 16.6) * SR):int(S(4, 17.4) * SR)]))) / 20)
    w_his = presence(n, [(S(1, 0), hall3 + 0.3, 1.2, 0.6), (s4, mem_a + 0.25, 0.3, 0.5), (mem_b - 0.25, s6walk + 0.4, 0.5, 0.8)])
    # --- the hall
    hall_bed = set_lufs(air(n, 707, 60, 650), ref - 32)
    _vd = min(6.5, round(D[2] - (H3 + 1.8) + 0.3, 2)); _vp = H3 + 1.8 + 0.55 * _vd   # (2026-10-08) the pass ends with the hall; its loudest point
    hv = vehicle(n, S(2, H3 + 1.8), _vd, 808, False)
    hk = hv[int(S(2, _vp - 0.4) * SR):int(S(2, _vp + 0.4) * SR)]   # the level is set on its loudest 0.8 s (v7: 8.6 to 9.4; a fixed window missed a short pass: S3 v10 filler)
    hall_veh = hv * 10 ** ((ref - 27 - lufs(hk)) / 20)
    w_hall = presence(n, [(hall3 - 0.3, s4, 0.6, 0.3), (s6walk - 0.4, end, 0.8, 1.5)])
    her = (her_bed + her_cr) * w_her[:, None]; his = (his_bed + his_cr) * w_his[:, None] + his_veh * w_his[:, None]
    hall = hall_bed * w_hall[:, None] + hall_veh * w_hall[:, None]
    info["levels_LU_under_close_speech"] = {"her room fan": 28, "her room crickets (events)": 33, "his room air": 31,
        "his room crickets (events)": 35, "his room far vehicle (loudest 0.8 s)": 26, "hall air": 32, "hall far vehicle (loudest 0.8 s)": 27}
    info["spans_reel_s"] = {"her room": [0.0, round(crash, 2)] if room_from is None else [round(S(0, room_from), 2), round(o[1], 2)], "his room": [[round(o[1], 2), round(hall3, 2)], [round(s4, 2), round(mem_a, 2)], [round(mem_b, 2), round(s6walk, 2)]],
                            "hall": [[round(hall3, 2), round(s4, 2)], [round(s6walk, 2), round(end, 2)]], "silent (memory)": [round(mem_a, 2), round(mem_b, 2)]}
    info["vehicles_reel_s"] = [round(S(3, 1.2), 2), round(S(4, 13.8), 2), round(S(2, H3 + 1.8), 2)]
    # tonal check: the largest narrow peak in the bed spectra over their 1/3-octave neighbourhood (a hum shows as > 10 dB)
    def peak_over_smooth(x):
        f, P = welch(x[:SR * 40, 0], fs=SR, nperseg=16384)          # 40 s averaged: noise bins settle, a hum stands out
        sel = (f > 40) & (f < 4000); dbs = 10 * np.log10(P + 1e-30); out = 0
        for i in np.nonzero(sel)[0]:
            nb = (f > f[i] / 1.12) & (f < f[i] * 1.12); out = max(out, dbs[i] - np.median(dbs[nb]))
        return round(float(out), 1)
    info["hum_check_peak_over_third_octave_median_dB"] = {"fan": peak_over_smooth(her_bed), "his air": peak_over_smooth(his_bed), "hall air": peak_over_smooth(hall_bed)}
    return her + his + hall, info
