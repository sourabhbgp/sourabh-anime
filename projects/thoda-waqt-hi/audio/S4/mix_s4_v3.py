"""Thoda Waqt, Scene 4 v3: v2's mix unchanged (same length 7.25 s, same music, levels and title time), only the
day/night gates, the rain-off and the leaf wind follow v3's 10-frame days (anim/S4/s4v3_clock.py).

v2 notes:

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S4/mix_s4_v2.py
Plan: board/S4-PLAN.md v2 "Sound"; clock: anim/S4/s4v2_clock.py (the picture's own day phase and season weights).
Out:  S4-v2-FINAL-music.wav/.mp3, stems-v2/ (music, room, outside, swell, s3tail, stall: pre-master), timing.json.

File = S4 t -0.35 to 7.60 (file time = t + 0.35). Join in as v1 (Scene 3's dusk street, kettle and scooter tail rebuilt
sample-exact with mix_s3.py's calls and faded over the in-dissolve; the music M3 continued: source = t + 35.44, -16 vs
speech from 0.35, never cut or re-edited; at 7.25 the source is 42.69 s).
v2 layers: the room air (+ thinner cool air in winter); outside through the window: a day bed (birds, far traffic) and
a night bed (crickets) cross-gated by the picture's day light (80 ms smoothing), so they pulse day and night; the
rain of this room following the monsoon glass (off as the glass dries, 1.6 to 1.8) and one far thunder roll (code) on
the first rain night; a dry wind and leaf rustle (code) as the leaves fall (2.25); one koel at 5.10 on the bloom; the
swell (code: band-passed noise sweeping 300 Hz to 3 kHz + air, -60 to about 8 dB under the music, accelerating, opening
and stopping in 0.25 s at the landing, 4.95); the stall of Scene 5 leading the out-dissolve by 3 frames. No ticks, no
whoosh, no ElevenLabs. Then Scene 1's master gain and limiter (as Scene 3), so Scene 4 sits on Scene 3's scale.
"""
import sys
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
AU = HERE.parent
S3 = AU / "S3"
SRC3 = S3 / "sfx" / "src"
SRC4 = HERE / "sfx" / "src"
TRACK = AU / "music-cands-film" / "p2-simple-duet.mp3"
SR = 48000
SPEECH_LUFS = -18.0
MASTER_DB = json.loads((AU / "S1" / "timing.json").read_text())["master_gain_db"]  # 11.42, as Scene 3
S3_END = 45.6
T0, T1 = -0.35, 7.60            # the file covers S4 t from T0 to T1 (v2: 7.25 + the 0.35 handle)
N = int(round((T1 - T0) * SR))
t = T0 + np.arange(N) / SR      # S4 clock of every sample
DIS = 0.7
OUT_C = 7.25                    # centre of the out-dissolve (v2)


# ================================================================ helpers (mix_s3.py's, on this clock)
def load(p, start=0.0, dur=None, mono=False):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "1" if mono else "2", "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
    return x if mono else x.reshape(-1, 2)


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", str(x.shape[1]), "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def db(x):
    return 10 ** (np.asarray(x) / 20)


def filt(x, kind, f, order=2):
    return signal.sosfiltfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0).astype(np.float32)


def fade(x, a=0.01, b=0.03):
    x = x.copy()
    na, nb = int(a * SR), int(b * SR)
    r = lambda n: np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    if na:
        x[:na] = (x[:na].T * r(na)).T
    if nb:
        x[-nb:] = (x[-nb:].T * r(nb)[::-1]).T
    return x


def pan(m, p):
    a = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1).astype(np.float32)


def lufs_file(p):
    o = subprocess.run(["ffmpeg", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def lufs(x):
    tmp = HERE / "_lvl.wav"
    write(tmp, x if x.ndim == 2 else np.stack([x, x], 1))
    v = lufs_file(tmp)
    tmp.unlink()
    return v


def to_speech(x):
    return (x * db(SPEECH_LUFS - lufs(x))).astype(np.float32)


def active_rms(m):
    a = np.abs(m)
    return np.sqrt(np.mean(m[a > a.max() * 0.05] ** 2)) + 1e-9


def make_ir(rt60, seed, tone, early=((0.009, 0.45), (0.014, 0.3), (0.023, 0.22)), pre=0.006):
    rng = np.random.default_rng(seed)
    n = int(rt60 * SR)
    ir = rng.standard_normal(n) * np.exp(-6.91 * np.arange(n) / n)
    ir = filt(ir, "lowpass", tone)
    ir = np.r_[np.zeros(int(pre * SR)), ir]
    for d, g in early:
        ir[int(d * SR)] += g
    return (ir / np.sqrt(np.sum(ir ** 2))).astype(np.float32)


IR_ROOM = make_ir(0.4, 7, 5000)                                   # his bedroom (Scenes 2 and 3)
IR_OUT = make_ir(0.25, 11, 4500, ((0.012, 0.35), (0.031, 0.2)))   # outside (Scene 3's roadside)


def space(m, ir, wet_db, p, dry_db=0.0, wet_pan=None):
    wet = signal.fftconvolve(m, ir).astype(np.float32) * db(wet_db)
    dry = np.r_[m, np.zeros(len(wet) - len(m), np.float32)] * db(dry_db)
    return pan(dry, p) + pan(wet, -p * 0.4 if wet_pan is None else wet_pan)


def place(buf, x, at, gain_db=0.0, p=None):
    """x placed so that its first sample sounds at S4 time `at`."""
    x = x * db(gain_db)
    if x.ndim == 1:
        x = pan(x, p or 0.0)
    i = int(round((at - T0) * SR))
    a = max(0, -i)
    i = max(i, 0)
    j = min(N, i + len(x) - a)
    if j > i:
        buf[i:j] += x[a: a + j - i]


def env(points, smooth=0.0):
    ts, ds = zip(*points)
    g = db(np.interp(t, ts, ds))
    if smooth:
        k = int(smooth * SR)
        g = np.convolve(np.r_[np.full(k, g[0]), g, np.full(k, g[-1])], np.ones(k) / k, mode="same")[k:-k]
    return g.astype(np.float32)


def qs(a, b):
    """0 before a, 1 after b, equal-power (sin^2 of a quarter) between."""
    x = np.clip((t - a) / max(b - a, 1e-6), 0, 1)
    return (np.sin(x * np.pi / 2) ** 2).astype(np.float32)


def window(a, b, fi, fo):
    up = np.clip((t - (a - fi / 2)) / max(fi, 1e-6), 0, 1)
    dn = np.clip(((b + fo / 2) - t) / max(fo, 1e-6), 0, 1)
    return (np.sin(up * np.pi / 2) * np.sin(dn * np.pi / 2)).astype(np.float32)


def drift(seed, depth_db=1.5, period=6.0):
    rng = np.random.default_rng(seed)
    kt = np.arange(T0 - period, T1 + period, period / 3)
    return db(np.interp(t, kt, rng.uniform(-depth_db, depth_db, len(kt)))).astype(np.float32)


def stretch(path, start, a, b, hp=None, lp=None, w=1.0, pre=0.4):
    """One unlooped stretch of a recording, file time `start` at S4 time a, laid from a - pre to b + pre, levelled to
    speech; the caller shapes it with an envelope."""
    x = load(path, start=max(0.0, start - pre), dur=(b - a) + 2 * pre)
    if hp:
        x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    x = to_speech(x)
    if w != 1.0:
        m = x.mean(1, keepdims=True)
        x = m + (x - m) * w
    out = np.zeros((N, 2), np.float32)
    place(out, x, a - min(pre, start))
    return out


# ================================================================ 0. Scene 3's end, continued (S3 clock = t + 45.6)
# mix_s3.py 3F: dk = bed(689356, 64.0, a=41.6, b=45.95, fi=0.7, fo=0.01, hp=90, w=0.8) * db(-23);
#               kt3 = bed(627045, 104.0, same, hp=200, lp=7000, w=0.3) * [db(-5), 1] * db(-31);
#               the 3F scooter (828204 0 to 4.2 s, fade 0.5/1.0, panned -0.5 to 0.5) at S3 43.0, -27.
# Rebuilt with mix_s3.py's exact loads (same stretch, same levelling) on the S3 clock, then laid here.
def s3_bed(path, start, a, b, fi, fo, hp=None, lp=None, w=1.0):
    pre = fi / 2
    x = load(path, start=max(0.0, start - pre), dur=(b - a) + pre + fo / 2 + 0.1)
    if hp:
        x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    x = to_speech(x)
    if w != 1.0:
        m = x.mean(1, keepdims=True)
        x = m + (x - m) * w
    out = np.zeros((N, 2), np.float32)
    place(out, x, (a - pre) - S3_END)
    t3 = t + S3_END                                       # mix_s3.py's window() on the S3 clock
    up = np.clip((t3 - (a - fi / 2)) / max(fi, 1e-6), 0, 1)
    return (out.T * np.sin(up * np.pi / 2)).T            # (its fo=0.01 end at 45.955 is replaced by our fade below)


s3tail = np.zeros((N, 2), np.float32)
s3tail += s3_bed(SRC3 / "fs-689356_1661766.mp3", 64.0, 41.6, 45.95, 0.7, 0.01, hp=90, w=0.8) * db(-23)
kt3 = s3_bed(SRC3 / "fs-627045_5843132.mp3", 104.0, 41.6, 45.95, 0.7, 0.01, hp=200, lp=7000, w=0.3)
s3tail += (kt3 * np.array([db(-5), 1.0], np.float32)) * db(-31)
sc2 = load(SRC3 / "fs-828204_9616576.mp3", start=0.0, dur=4.2, mono=True)
sc2 = fade(filt(sc2, "highpass", 90), 0.5, 1.0)
# mix_s3.py's 'speech level' for clips: his close line (02-him) high-passed and levelled to SPEECH_LUFS
SPEECH_RMS = active_rms(to_speech(filt(load(S3 / "voice" / "02-him.wav", mono=True), "highpass", 80)))
sc2 = sc2 * (SPEECH_RMS / active_rms(sc2))
pn2 = np.linspace(-0.5, 0.5, len(sc2))
place(s3tail, np.stack([sc2 * np.cos((pn2 + 1) * np.pi / 4), sc2 * np.sin((pn2 + 1) * np.pi / 4)], 1),
      43.0 - S3_END, -27)
# the stall hands to the room and the day over the in-dissolve: unchanged to -0.15 (the join crossfade), gone by 0.35
s3tail = (s3tail.T * (1 - qs(-0.15, 0.35))).T

# ================================================================ 1. the music (M3 continued, no jump)
TRACK_GAIN = SPEECH_LUFS - lufs_file(TRACK)
src = load(TRACK) * db(TRACK_GAIN)
OFFSET = 35.44                                          # source = t + 35.44 (= S3's M3: S3 t - 10.16)
music = np.zeros((N, 2), np.float32)
s0 = int(round((T0 + OFFSET) * SR))
music[:] = src[s0:s0 + N]
m3_at = lambda tt: -19.0 + (tt + S3_END - 44.0) / (S3_END - 44.0) * 1.0   # S3's envelope (44.0, -19) > (45.6, -18)
MUSIC_ENV = [(T0, m3_at(T0)), (-0.15, m3_at(-0.15)), (0.35, -16.0), (T1, -16.0)]
music = (music.T * env(MUSIC_ENV)).T


# ================================================================ the v2 clock (shared with the picture)
sys.path.insert(0, str(AU.parent / "anim" / "S4"))
import s4v3_clock as CK  # noqa: E402

FR = t * CK.FPS                                         # frame of every sample
_fk = np.arange(T0 * 24 - 1, T1 * 24 + 1, 0.25)        # the clock sampled every quarter frame, interpolated
_light = np.array([CK.light(float(CK.phase(f)), CK.night_cap(f)) for f in _fk])
LIGHT = np.interp(FR, _fk, _light).astype(np.float32)
_k = int(0.08 * SR)                                     # smoothed about 80 ms (no clicks, still a pulse)
LIGHT = np.convolve(np.r_[np.full(_k, LIGHT[0]), LIGHT, np.full(_k, LIGHT[-1])], np.ones(_k) / _k, "same")[_k:-_k]
TL = np.interp(FR, _fk, [float(CK.tl(f)) for f in _fk]).astype(np.float32)
GW = {s: np.interp(FR, _fk, [CK.season_w("glass", f).get(s, 0.0) for f in _fk]).astype(np.float32)
      for s in CK.SEASONS}
LAND = 4.95                                              # the landing: the swell opens and stops, the first warm sun
TIME_ON = 0.75                                           # time starts (f 18)

# ================================================================ 2. the room bed (continuous, quiet, never a hum)
rng = np.random.default_rng(41)
air = filt(filt(rng.standard_normal((N, 2)).astype(np.float32), "lowpass", 900), "highpass", 60)
air = to_speech(air)
room = (air.T * (db(-46) * drift(43, 1.5, 3.0) * window(0.0, OUT_C, DIS, DIS))).T
# winter: thinner, cooler air (the low end drops, a little more top), following the winter glass
wair = to_speech(filt(filt(rng.standard_normal((N, 2)).astype(np.float32), "highpass", 900), "lowpass", 5000))
room += (wair.T * (db(-50) * GW["WIN"] * drift(47, 1.5, 2.0))).T

# ================================================================ 3. outside, through the window (centre-left, far)
outside = np.zeros((N, 2), np.float32)
WIN_PAN = np.array([1.0, db(-2.5)], np.float32)
G_DAY = np.sqrt(np.clip(LIGHT, 0, 1)).astype(np.float32)          # equal power, gated by the picture's day phase
G_NIGHT = np.sqrt(np.clip(1 - LIGHT, 0, 1)).astype(np.float32)
fade_in = qs(-0.15, 0.35)
fade_out = 1 - qs(OUT_C - 0.35, OUT_C + 0.35)

# 3a. the day bed: birds (fewer in the monsoon) + far traffic, pulsing with the days
birds = stretch(SRC4 / "fs-690626_15050538.mp3", 44.0, T0, T1, hp=350, lp=6000, w=0.5)
bird_g = db(-25) * G_DAY * (0.35 + 0.65 * (1 - GW["MON"])) * fade_in * (1 - 0.5 * (1 - fade_out))
outside += (birds.T * bird_g).T * WIN_PAN
traffic = stretch(SRC3 / "fs-404900_3288322.mp3", 92.0, T0, T1, hp=90, lp=2400, w=0.6)
outside += (traffic.T * (db(-30) * G_DAY * fade_in * fade_out)).T * WIN_PAN

# 3b. the night bed: crickets (Scene 3's night in this room, high-passed), pulsing against the day
cr = stretch(SRC3 / "fs-482687_6996854.mp3", 16.0, T0, T1, hp=1500, lp=5500, w=0.5)
outside += (cr.T * (db(-35) * G_NIGHT * (0.4 + 0.6 * (1 - GW["MON"])) * fade_in * fade_out)).T * WIN_PAN

# 3c. the monsoon: the rain of this room (Scene 3's 844678, bedroom window open), off as the glass dries (1.6 to 1.8)
rain = stretch(AU / "S2/sfx/src/fs-844678_12896641.mp3", 40.0, T0, 2.2, hp=120, lp=6000, w=0.7)
outside += (rain.T * (db(-24) * GW["MON"] ** 1.5)).T * WIN_PAN


# one far low thunder roll (no lightning picture), on the first rain night (f 31: t 1.3), made in code
def thunder(dur=3.2, seed=5):
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    x = np.cumsum(r.standard_normal(n)).astype(np.float32)               # brown noise
    x = filt(filt(x, "highpass", 28), "lowpass", 180, 4)
    tt = np.arange(n) / SR
    rumble = np.interp(tt, np.arange(0, dur + 0.25, 0.25), r.uniform(0.35, 1.0, int(dur / 0.25) + 2))
    e = (1 - np.exp(-tt / 0.35)) * np.exp(-tt / 1.1) * rumble
    y = x * e
    return (y / np.abs(y).max()).astype(np.float32)


th = thunder()
th = th * (SPEECH_RMS / active_rms(th))
place(outside, space(th, IR_OUT, -4, -0.1), 1.08, -28)


# 3d. October's last day: a dry wind and leaf rustle as the leaves fall (2.3 to 2.9), made in code
def wind_rustle(dur, seed=9):
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    tt = np.arange(n) / SR
    w = filt(filt(r.standard_normal(n).astype(np.float32), "highpass", 250), "lowpass", 1100)
    w *= np.interp(tt, np.linspace(0, dur, 7), [0.2, 0.7, 1.0, 0.8, 1.0, 0.6, 0.2])
    g = np.zeros(n, np.float32)                                         # dry leaf ticks: short bright grains
    for at in np.sort(r.uniform(0.05, dur - 0.05, 90)):
        i = int(at * SR)
        ln = int(r.uniform(0.004, 0.018) * SR)
        g[i:i + ln] += r.standard_normal(ln).astype(np.float32) * np.hanning(ln) * r.uniform(0.3, 1.0)
    g = filt(g, "highpass", 2500)
    y = w / (np.abs(w).max() + 1e-6) + 0.6 * g / (np.abs(g).max() + 1e-6)
    return y.astype(np.float32)


wr = wind_rustle(0.9)
wr = fade(wr * (SPEECH_RMS / active_rms(wr)), 0.25, 0.35)
place(outside, pan(wr, -0.2) * WIN_PAN, 2.55, -31)            # v3: the leaves fall f 60-76

# 3e. the landing: one koel (Bengaluru's Feb to Mar), soft morning birds already in the day bed, room air
KOEL_AT = 5.10
ko = load(SRC4 / "fs-460466_923357.mp3", start=2.10, dur=0.80, mono=True)
ko = fade(filt(filt(ko, "highpass", 450), "lowpass", 5000), 0.03, 0.15)
ko = ko * (SPEECH_RMS / active_rms(ko))
place(outside, space(ko, IR_OUT, -8, -0.25), KOEL_AT - 0.06, -27)

# ================================================================ 4. the swell (time-lapse), made in code
# band-passed noise + air, centre sweeping 300 Hz > 3 kHz from time-on to the landing, from inaudible to about 8 dB
# under the music, accelerating with the cycles; at the landing it opens (a little brighter) and stops in 0.25 s.
def swell():
    r = np.random.default_rng(23)
    x = r.standard_normal((N, 2)).astype(np.float32)
    out = np.zeros_like(x)
    blk = 1024
    zi = None
    u = np.clip((t - TIME_ON) / (LAND - TIME_ON), 0, 1)
    fc = 300 * (10 ** (u ** 1.4))                        # 300 Hz > 3 kHz, accelerating
    for i in range(0, N, blk):
        c = float(fc[min(N - 1, i + blk // 2)])
        sos = signal.butter(2, [c / 1.6, min(c * 1.6, SR / 2 - 100)], "bandpass", fs=SR, output="sos")
        if zi is None:
            zi = np.zeros((sos.shape[0], 2, 2))
        y, zi = signal.sosfilt(sos, x[i:i + blk], axis=0, zi=zi)
        out[i:i + blk] = y
    air_ = filt(r.standard_normal((N, 2)).astype(np.float32), "highpass", 5000)
    out = out / (np.sqrt(np.mean(out ** 2)) + 1e-9) + 0.35 * air_ / (np.sqrt(np.mean(air_ ** 2)) + 1e-9) * u[:, None]
    out = to_speech(out)
    lvl = -60 + 30 * (np.clip((t - TIME_ON) / (LAND - TIME_ON), 0, 1) ** 1.6)  # -60 > -30: 6 to 8 dB under the music as heard (its own dip from 3.56)
    lvl = lvl + 1.5 * (LAND - 0.25 < t) * (t < LAND)                          # it opens
    g = db(lvl) * (t >= TIME_ON) * (1 - np.clip((t - LAND) / 0.25, 0, 1))     # and stops in 0.25 s
    g = g * (0.85 + 0.15 * TL)                                                # with the cycles
    return (out.T * g).T.astype(np.float32)


swell_st = swell()

# ================================================================ 5. the stall of Scene 5, leading by 3 frames
LEAD = 3 / 24
STALL_IN = OUT_C - DIS / 2 - LEAD                       # 6.775
STALL = {"street": dict(file="audio/S3/sfx/src/fs-689356_1661766.mp3", start=116.0, level=-23, hp=90, w=0.8),
         "kettle": dict(file="audio/S3/sfx/src/fs-627045_5843132.mp3", start=124.0, level=-31, hp=200, lp=7000,
                        w=0.3, pan=[-5, 0])}
stall = np.zeros((N, 2), np.float32)
st = stretch(SRC3 / "fs-689356_1661766.mp3", 116.0, STALL_IN, T1, hp=90, w=0.8, pre=0.0)
stall += st * db(-23)
kt = stretch(SRC3 / "fs-627045_5843132.mp3", 124.0, STALL_IN, T1, hp=200, lp=7000, w=0.3, pre=0.0)
stall += (kt * np.array([db(-5), 1.0], np.float32)) * db(-31)
stall = (stall.T * qs(STALL_IN, OUT_C + DIS / 2)).T

# ================================================================ the mix and Scene 1's bus (as v1)
stems = dict(music=music, room=room, outside=outside, swell=swell_st, s3tail=s3tail, stall=stall)
mix = sum(stems.values())
mix[: int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
for k, v in stems.items():
    write(HERE / "stems-v3" / f"{k}.wav", v)
pre = HERE / "_premix.wav"
write(pre, mix)
out = HERE / "S4-v3-FINAL-music.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)

# ================================================================ timing.json (the scene clock, v2)
lm = CK.landmarks()
T = {
    "scene": "Thoda Waqt S4 v3 (window time-lapse, months; title design B; 10-frame days)",
    "clock": "S4 t: 0 = centre of the S3-12 > S4 dissolve (= S3 t 45.6), 7.25 = centre of the S4 > Scene 5 dissolve; "
             "24 fps; day phase, speeds and season crossfades in anim/S4/s4v3_clock.py",
    "file": {"name": "S4-v3-FINAL-music.wav", "starts_at_t": T0, "ends_at_t": T1, "length": round(T1 - T0, 3),
             "file_time": "t + 0.35"},
    "sample_rate": SR, "master_gain_db": MASTER_DB, "scene_end": OUT_C,
    "join_in": {"dissolve": [-0.35, 0.35], "from": "S3-12",
                "audio": "S3-FINAL-music.wav to S3 45.25, then this file from its start; 0.2 s equal-gain crossfade "
                         "(identical signal under it)"},
    "join_out": {"dissolve": [OUT_C - DIS / 2, OUT_C + DIS / 2], "to": "Scene 5 (camera W, the stall at evening)",
                 "audio": "the stall leads the picture by 3 frames (in from %.3f, full at %.2f)" % (STALL_IN, T1)},
    "segments_s": [
        {"id": "JOIN IN", "t": [-0.35, 0.33]},
        {"id": "MONSOON real speed", "t": [0.33, 0.75]},
        {"id": "MONSOON ramp", "t": [0.75, 1.81], "rain_night_t": round(lm["nights_f"][0] / 24, 3)},
        {"id": "OCTOBER", "t": [1.81, 2.75], "rain_off_t": [43.5 / 24, 48.5 / 24], "yellow_t": [58 / 24, 64 / 24],
         "bare_t": [63 / 24, 69 / 24], "leaves_fall_t": [60 / 24, 76 / 24]},
        {"id": "WINTER", "t": [2.75, 3.83], "razai_on_t": [74.5 / 24, 77.5 / 24]},
        {"id": "LANDING", "t": [3.83, 5.00], "bloom_and_sheet_t": [102.5 / 24, 108.5 / 24],
         "last_night_t": round(lm["nights_f"][-1] / 24, 3)},
        {"id": "BLOOM MORNING real speed", "t": [5.00, 6.92]},
        {"id": "JOIN OUT", "t": [6.92, 7.60]},
    ],
    "nights_t": [round(f / 24, 3) for f in lm["nights_f"]],
    "sunrises_t": [round(f / 24, 3) for f in lm["sunrise_f"]],
    "events": {
        "time_starts": TIME_ON, "swell": [TIME_ON, LAND], "swell_stops": [LAND, LAND + 0.25],
        "rain": [T0, 2.02], "thunder_roll": [1.08, 4.3], "dry_wind_leaves": [2.55, 3.45],
        "day_night_beds": "birds + traffic gated by the day light, crickets by the night (80 ms smoothing)",
        "koel_call": [KOEL_AT, KOEL_AT + 0.62], "stall_in": [round(STALL_IN, 3), round(OUT_C + DIS / 2, 3)],
        "music_phrase_end": round(39.0 - OFFSET, 2), "music_dip": [round(39.0 - OFFSET, 2), round(42.5 - OFFSET, 2)],
    },
    "music": {"track": "Simple Duet, Kevin MacLeod (incompetech.com), CC BY 4.0",
              "file": "../music-cands-film/p2-simple-duet.mp3", "track_gain_db": round(TRACK_GAIN, 2),
              "source": "t + 35.44", "env_db_vs_speech": [[a, round(b, 3)] for a, b in MUSIC_ENV],
              "for_scene_5": "at t 7.25 the source is 42.69 s (the next phrase starts 42.78), level -16; continue "
                             "from there"},
    "stall_for_scene_5": {k: {**v, "file_time_at_t": "start + (t - %.3f)" % STALL_IN} for k, v in STALL.items()},
    "title": {"design": "B (Eczar, centred)", "file": "anim/S4/title.txt", "line1_in": [4.95, 5.40], "line2_in": [5.15, 5.60],
              "full": [5.40, 7.20], "out": [7.20, 7.55]},
    "earlier": "v1: mix_s4.py (6.0 s scene); v2: mix_s4_v2.py (9-frame days); both rebuild their own files",
}
(HERE / "timing.json").write_text(json.dumps(T, indent=1))
print("written", out)
