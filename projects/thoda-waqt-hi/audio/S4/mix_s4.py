"""Thoda Waqt, Scene 4: the window time-lapse (about 6 s, no voices). Sound + the music (Simple Duet continued).

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S4/mix_s4.py
Plan: board/S4-PLAN.md "Sound" (revision 2026-11-17) + ANIM-BRIEF-S4.md step 1.
Out:  S4-FINAL-music.wav/.mp3, stems/ (music, room, outside, s3tail, stall: pre-master scale), timing.json.

Clock (24 fps, S4-PLAN.md): t = 0 is the centre of the S3-12 > S4 dissolve (= Scene 3's end, S3 t 45.6), t = 6.0 the
centre of the dissolve into Scene 5. The FILE starts at t = -0.35 (the tail-in: the dissolve's first half) and ends at
t = 6.35 (the handle into Scene 5): 6.7 s, file time = t + 0.35.

Join with Scene 3 (seamless): from -0.35 to 0 this file carries exactly what Scene 3's mix had running at its end,
rebuilt sample for sample with mix_s3.py's own calls (the dusk street 689356 and the kettle 627045 beds, the 3F scooter
tail, the music M3 at its envelope), then fades it out over the dissolve while the room and the day come in. Join =
S3-FINAL-music.wav up to S3 45.25, this file from its start, a 0.2 s equal-gain crossfade (the same signal on both
sides, so nothing is heard; S3's last 50 ms file fade is never used).

The music (Simple Duet, Kevin MacLeod, CC BY 4.0) continues M3 with no jump: source = t + 35.44, at Scene 3's
envelope (-18.2 vs speech at -0.35) and raised to -16 over the in-dissolve; not cut, not re-edited: its phrase ends at
source 0:39 (t 3.56) and its own quiet dip 0:39 to 0:42.5 sits under the morning, the text and the last night. At
t = 6.0 the source is 0:41.44 (Scene 5 continues from there, level -16).

Five overlapping sounds, outside, heard through the window (picture centre-left, slightly far, a light top cut + the
roadside IR; never a loop, never a whoosh, never cut to a state), over one continuous quiet room bed:
  1. DAY: birds (690626) and far city traffic (404900, Bengaluru), from the in-dissolve, thinning through the afternoon
     into dusk (gone by 2.4).
  2. One far temple bell (876449, its last strike) at 2.0 (dusk), its ring carrying into the night.
  3. Crickets (482687, Scene 3's night recording of this room, high-passed) from 2.5 to the end: up in the night, soft
     under the morning, back up in the last night, handing to the stall under the out-dissolve.
  4. One koel call (460466) at 3.58, on the bloom.
  5. From 5.525 (3 frames before the out-dissolve starts) the stall bed of Scene 5: the dusk street (689356) and the
     kettle (627045), as Scene 3's 3F, at fresh file offsets; full by 6.35.
Levels are dB vs speech (every bed levelled to -18 LUFS = SPEECH_LUFS, as mix_s3.py), then Scene 1's master gain and
limiter (mix_s3.py), so Scene 4 sits on Scene 3's exact scale.
"""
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
T0, T1 = -0.35, 6.35            # the file covers S4 t from T0 to T1
N = int(round((T1 - T0) * SR))
t = T0 + np.arange(N) / SR      # S4 clock of every sample
DIS = 0.7
OUT_C = 6.0                     # centre of the out-dissolve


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

# ================================================================ 2. the room bed (continuous, quiet, never a hum)
rng = np.random.default_rng(41)
air = filt(filt(rng.standard_normal((N, 2)).astype(np.float32), "lowpass", 900), "highpass", 60)
air = to_speech(air)
room = (air.T * (db(-46) * drift(43, 1.5, 3.0) * window(0.0, OUT_C, DIS, DIS))).T

# ================================================================ 3. outside, through the window (centre-left, far)
outside = np.zeros((N, 2), np.float32)
WIN_PAN = np.array([1.0, db(-2.5)], np.float32)        # the window: picture centre-left

# 1. DAY: birds + far city traffic, in with the in-dissolve, thinning through the afternoon, gone into dusk
birds = stretch(SRC4 / "fs-690626_15050538.mp3", 44.0, T0, 2.6, hp=350, lp=6000, w=0.5)
birds = (birds.T * env([(T0, -60), (-0.15, -37), (0.35, -24), (1.05, -25), (1.5, -28), (1.85, -34), (2.2, -46),
                        (2.4, -80), (T1, -90)], 0.15)).T
traffic = stretch(SRC3 / "fs-404900_3288322.mp3", 92.0, T0, 2.6, hp=90, lp=2400, w=0.6)
traffic = (traffic.T * env([(T0, -60), (-0.15, -39), (0.35, -29), (1.05, -29), (1.65, -31), (2.0, -36), (2.3, -45),
                            (2.5, -80), (T1, -90)], 0.15)).T
outside += (birds + traffic) * WIN_PAN

# 2. one far temple bell at 2.0 (its last strike, 12.83 in the file), the ring carrying into the night
BELL_AT = 2.0
bell = load(SRC4 / "fs-876449_14047045.mp3", start=12.80, dur=7.0, mono=True)
bell = fade(filt(filt(bell, "highpass", 350), "lowpass", 4200), 0.02, 1.5)
bell = bell * (SPEECH_RMS / active_rms(bell[: int(0.6 * SR)]))
bl = space(bell, IR_OUT, -6, -0.2)
bl = bl[: N]
bell_buf = np.zeros((N, 2), np.float32)
place(bell_buf, bl, BELL_AT - 0.03, -30)
bell_buf = (bell_buf.T * env([(T0, 0), (3.6, 0), (4.8, -6), (5.6, -14), (T1, -30)])).T
outside += bell_buf

# 3. crickets (Scene 3's night in this room, 482687, high-passed: no frogs), from 2.5 to the end
cr = stretch(SRC3 / "fs-482687_6996854.mp3", 16.0, 2.3, T1, hp=1500, lp=5500, w=0.5)
cr = (cr.T * env([(T0, -90), (2.3, -70), (2.5, -50), (2.9, -36), (3.15, -36), (3.45, -42), (4.45, -43), (4.75, -37),
                  (5.65, -37), (6.0, -42), (T1, -48)], 0.1)).T
outside += cr * WIN_PAN

# 4. one koel call on the bloom (the call's first note at 3.58)
KOEL_AT = 3.58
ko = load(SRC4 / "fs-460466_923357.mp3", start=2.10, dur=0.80, mono=True)
ko = fade(filt(filt(ko, "highpass", 450), "lowpass", 5000), 0.03, 0.15)
ko = ko * (SPEECH_RMS / active_rms(ko))
place(outside, space(ko, IR_OUT, -8, -0.25), KOEL_AT - 0.06, -27)

# ================================================================ 4. the stall of Scene 5, leading by 3 frames
LEAD = 3 / 24
STALL_IN = OUT_C - DIS / 2 - LEAD                       # 5.525
STALL = {"street": dict(file="audio/S3/sfx/src/fs-689356_1661766.mp3", start=116.0, level=-23, hp=90, w=0.8),
         "kettle": dict(file="audio/S3/sfx/src/fs-627045_5843132.mp3", start=124.0, level=-31, hp=200, lp=7000,
                        w=0.3, pan=[-5, 0])}
stall = np.zeros((N, 2), np.float32)
st = stretch(SRC3 / "fs-689356_1661766.mp3", 116.0, STALL_IN, T1, hp=90, w=0.8, pre=0.0)
stall += st * db(-23)
kt = stretch(SRC3 / "fs-627045_5843132.mp3", 124.0, STALL_IN, T1, hp=200, lp=7000, w=0.3, pre=0.0)
stall += (kt * np.array([db(-5), 1.0], np.float32)) * db(-31)
stall = (stall.T * qs(STALL_IN, OUT_C + DIS / 2)).T

# ================================================================ the mix and Scene 1's bus (as mix_s3_music.py)
stems = dict(music=music, room=room, outside=outside, s3tail=s3tail, stall=stall)
mix = sum(stems.values())
mix[: int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
for k, v in stems.items():
    write(HERE / "stems" / f"{k}.wav", v)
pre = HERE / "_premix.wav"
write(pre, mix)
out = HERE / "S4-FINAL-music.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)

# ================================================================ timing.json (the scene clock for the picture)
T = {
    "scene": "Thoda Waqt S4 (window time-lapse)",
    "clock": "S4 t: 0 = centre of the S3-12 > S4 dissolve (= S3 t 45.6), 6.0 = centre of the S4 > Scene 5 dissolve; "
             "24 fps",
    "file": {"name": "S4-FINAL-music.wav", "starts_at_t": T0, "ends_at_t": T1, "length": round(T1 - T0, 3),
             "file_time": "t + 0.35"},
    "sample_rate": SR, "master_gain_db": MASTER_DB, "scene_end": OUT_C,
    "join_in": {"dissolve": [-0.35, 0.35], "from": "S3-12",
                "audio": "S3-FINAL-music.wav to S3 45.25, then this file from its start; 0.2 s equal-gain crossfade "
                         "(identical signal under it)"},
    "join_out": {"dissolve": [5.65, 6.35], "to": "Scene 5 (camera W, the stall at evening)",
                 "audio": "the stall leads the picture by 3 frames (in from 5.525, full at 6.35)"},
    "states": [
        {"id": "DAY", "plate": "S4-01a", "clean": [0.35, 1.05]},
        {"id": "AFTERNOON", "plate": "S4-01a + warm grade + sun patch", "clean": [1.05, 1.65]},
        {"id": "to DUSK", "xfade": [1.50, 1.85]},
        {"id": "DUSK", "plate": "S4-01b", "clean": [1.85, 2.35], "streetlight_on": 2.20},
        {"id": "to NIGHT", "xfade": [2.35, 2.65]},
        {"id": "NIGHT", "plate": "S4-01c", "clean": [2.65, 3.15]},
        {"id": "to MORNING", "xfade": [3.15, 3.45]},
        {"id": "MORNING", "plate": "S4-01d", "clean": [3.45, 4.45]},
        {"id": "to NIGHT 2", "xfade": [4.45, 4.75]},
        {"id": "NIGHT 2", "plate": "S4-01e", "clean": [4.75, 5.65]},
    ],
    "text": {"words": "Kuch mahine baad", "in": [3.50, 3.80], "full": [3.80, 5.65], "out": [5.65, 6.05]},
    "events": {
        "day_birds_traffic": [T0, 2.4], "temple_bell_strike": BELL_AT, "crickets_from": 2.5,
        "koel_call": [KOEL_AT, KOEL_AT + 0.62], "stall_in": [round(STALL_IN, 3), OUT_C + DIS / 2],
        "music_phrase_end": round(39.0 - OFFSET, 2), "music_dip": [round(39.0 - OFFSET, 2), round(42.5 - OFFSET, 2)],
    },
    "music": {"track": "Simple Duet, Kevin MacLeod (incompetech.com), CC BY 4.0",
              "file": "../music-cands-film/p2-simple-duet.mp3", "track_gain_db": round(TRACK_GAIN, 2),
              "source": "t + 35.44", "env_db_vs_speech": [[a, round(b, 3)] for a, b in MUSIC_ENV],
              "for_scene_5": "at t 6.0 the source is 41.44 s (inside the track's own dip, next phrase 42.78), "
                             "level -16; continue from there"},
    "stall_for_scene_5": {k: {**v, "file_time_at_t": "start + (t - %.3f)" % STALL_IN} for k, v in STALL.items()},
}
(HERE / "timing.json").write_text(json.dumps(T, indent=1))
print("written", out)
