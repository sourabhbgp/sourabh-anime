"""Thoda Waqt, Scene 5 (the same tea stall months later, just after a rain shower; he starts the talk): the complete
scene audio WITH the music (Simple Duet's lift), about 12.0 s.

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S5/mix_s5.py
Out:  S5-FINAL-music.wav/.mp3, stems/ (voice, bed, fx, s4tail, music: pre-master), S4S5-join.mp3 (Scene 4's last 5 s
      into Scene 5), timing.json (the scene clock).
Plan: board/S5-PLAN.md "Sound" + "The beats and cuts" (the one clock); DETAILS.md "Scene 5"; brief ANIM-BRIEF-S5.md.

Clock: t = 0 is the centre of the Scene 4 > S5-01 dissolve (= S4 t 7.25); 12.0 is the centre of the S5-04 > Scene 6
dissolve. The file covers t -0.35 to 12.35 (file time = t + 0.35), both dissolve halves, like Scene 4's file.
Join in: the reel joiner plays Scene 4's file to its t 6.90 (= this file's start) and crossfades 0.2 s equal-gain into
this file; this file's first 0.7 s carry Scene 4's own stems (stems-v3, pre-master, sample-exact) and fade them over
the dissolve, so the signal under that crossfade is identical. The stall bed Scene 4 led in with (street + kettle,
3 frames early) continues here from the same file positions at the fitted gains (no jump).
Cuts (30 fps): S5-01 W 0 to 2.4 (the lull, his turn from 2.05), S5-02 T 2.4 to 5.6 (his line), S5-03 O 5.6 to 10.0
(A's murmur, the smile at 7.0), S5-04 F 10.0 to 12.0 (the laugh). Soft cuts 8 frames.
Light mode (the film's first light scene): no pops or stings; nothing new on his line; real stall sounds only.
Levels: every source levelled to speech loudness (SPEECH_LUFS) first, so a gain reads as dB vs speech; Scene 1's
master gain and limiter (as Scenes 3 and 4), so speech is level across the joins. Sources: CREDITS.md. Sheet: SOUND.md.
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
AU = HERE.parent
TK = HERE / "takes"
SRC5 = HERE / "sfx" / "src"
SRC3 = AU / "S3" / "sfx" / "src"
SRC4 = AU / "S4" / "sfx" / "src"
TRACK = AU / "music-cands-film" / "p2-simple-duet.mp3"
SR = 48000
SPEECH_LUFS = -18.0
MASTER_DB = json.loads((AU / "S1" / "timing.json").read_text())["master_gain_db"]  # 11.42, as Scenes 3 and 4
T0, T1 = -0.35, 12.35
N = int(round((T1 - T0) * SR))
t = T0 + np.arange(N) / SR
DIS, SOFT = 0.7, 8 / 30
S4_OUT_C = 7.25                     # this t = 0 on Scene 4's clock

# ================================================================ THE CLOCK (S5-PLAN "The beats and cuts")
CUTS = [("S5-01", "W", 0.0), ("S5-02", "T", 2.4), ("S5-03", "O", 5.6), ("S5-04", "F", 10.0)]
BEAT = {"turn_starts": 2.05, "his_line_first_syllable": 2.30, "blink_after_line": 4.7, "a_reply_starts": 5.0,
        "funny_turn": 6.8, "b_small_laugh": 6.9, "smile_swap": 7.0, "music_full_entry": 7.6, "a_punch_line": 9.5,
        "laugh_burst": 9.87, "scene_end": 12.0}


# ================================================================ helpers (Scene 3/4's)
def load(p, start=0.0, dur=None, mono=False):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, start)}", "-i", str(p)]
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


IR_OUT = make_ir(0.25, 11, 4500, ((0.012, 0.35), (0.031, 0.2)))   # Scene 3's roadside stall: short, a wall and the tarp


def space(m, ir, wet_db, p, dry_db=0.0, wet_pan=None):
    wet = signal.fftconvolve(m, ir).astype(np.float32) * db(wet_db)
    dry = np.r_[m, np.zeros(len(wet) - len(m), np.float32)] * db(dry_db)
    return pan(dry, p) + pan(wet, -p * 0.4 if wet_pan is None else wet_pan)


def place(buf, x, at, gain_db=0.0, p=None):
    """x placed so that its first sample sounds at scene time `at`."""
    x = x * db(gain_db)
    if x.ndim == 1:
        x = pan(x, p or 0.0)
    i = int(round((at - T0) * SR))
    a = max(0, -i)
    i = max(i, 0)
    j = min(N, i + len(x) - a)
    if j > i:
        buf[i:j] += x[a: a + j - i]


def env(points):
    ts, ds = zip(*points)
    return db(np.interp(t, ts, ds)).astype(np.float32)


def qs(a, b):
    """0 before a, 1 after b, equal-power (sin^2 of a quarter) between."""
    x = np.clip((t - a) / max(b - a, 1e-6), 0, 1)
    return (np.sin(x * np.pi / 2) ** 2).astype(np.float32)


def drift(seed, depth_db=1.5, period=5.0):
    """slow random gain drift: an outdoor bed never stands still."""
    rng = np.random.default_rng(seed)
    kt = np.arange(T0 - period, T1 + period, period / 3)
    return db(np.interp(t, kt, rng.uniform(-depth_db, depth_db, len(kt)))).astype(np.float32)


def stretch(path, start, a, b, hp=None, lp=None, w=1.0, pre=0.4, level=True):
    """One unlooped stretch of a recording, file time `start` at scene time a, laid from a - pre to b + pre, levelled
    to speech (Scene 4's helper)."""
    x = load(path, start=max(0.0, start - pre), dur=(b - a) + 2 * pre)
    if hp:
        x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    if level:
        x = to_speech(x)
    if w != 1.0:
        m = x.mean(1, keepdims=True)
        x = m + (x - m) * w
    out = np.zeros((N, 2), np.float32)
    place(out, x, a - min(pre, start))
    return out


def clip(path, a, b, lp=None, hp=70, fi=0.004, fo=0.06):
    x = load(path, start=a, dur=b - a, mono=True)
    x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    return fade(x, fi, fo)


def onset(m):
    thr = np.abs(m).max() * 0.06
    return np.argmax(np.abs(m) > thr) / SR


# ================================================================ 0. Scene 4's tail (sample-exact, pre-master)
# Scene 4's file = S4 t -0.35 to 7.60; its file time 7.25 is this t = -0.35. Its stems run to this t = 0.35.
S4ST = AU / "S4" / "stems-v3"
s4 = {k: load(S4ST / f"{k}.wav", start=7.25, dur=0.70) for k in ["music", "room", "outside", "swell", "s3tail", "stall"]}
n4 = min(len(v) for v in s4.values())


def s4_lay(x):
    out = np.zeros((N, 2), np.float32)
    out[:n4] = x[:n4]
    return out


s4 = {k: s4_lay(v) for k, v in s4.items()}
# Scene 4's room and window-outside (the bloom morning) hand over under the dissolve: identical to -0.15 (the join's
# crossfade), gone by 0.35; its music is in its own near-silent dip (source 42.34 to 42.69 at -48 dBFS) and leaves
# before the next phrase (source 42.75 = t 0.06).
out_g = 1 - qs(-0.15, 0.35)
s4tail = (s4["room"] + s4["outside"] + s4["swell"] + s4["s3tail"]).T * out_g
s4tail = s4tail.T
s4music = (s4["music"].T * (1 - qs(-0.15, 0.03))).T

# ================================================================ 1. the stall bed Scene 4 led in with, continued
# Scene 4 (mix_s4_v2.py section 5): street = 689356 from file 116.0 at S4 t 6.775 (hp 90, w 0.8, -23);
# kettle = 627045 from 124.0 (hp 200, lp 7000, w 0.3, L -5 dB, -31); both shaped by qs(6.775, 7.60). So here the
# file time is start + (t + 0.475). The gains are fitted on Scene 4's own stall stem so the continuation is seamless.
LEAD_OFF = S4_OUT_C - (S4_OUT_C - DIS / 2 - 3 / 24)    # 0.475
street_raw = stretch(SRC3 / "fs-689356_1661766.mp3", 116.0 + LEAD_OFF + T0, T0, T1, hp=90, w=0.8, pre=0.0)
kettle_raw = stretch(SRC3 / "fs-627045_5843132.mp3", 124.0 + LEAD_OFF + T0, T0, T1, hp=200, lp=7000, w=0.3, pre=0.0)
kettle_raw = kettle_raw * np.array([db(-5), 1.0], np.float32)
s4q = np.clip((t + S4_OUT_C - 6.775) / (7.60 - 6.775), 0, 1)
s4q = (np.sin(s4q * np.pi / 2) ** 2).astype(np.float32)
k = int(0.70 * SR)
Aft = np.stack([(street_raw[:k].T * s4q[:k]).ravel(), (kettle_raw[:k].T * s4q[:k]).ravel()], 1)
g_fit, *_ = np.linalg.lstsq(Aft, s4["stall"][:k].T.ravel(), rcond=None)
G_STREET, G_KETTLE = (float(20 * np.log10(abs(g) + 1e-9)) for g in g_fit)
street_c = street_raw * float(g_fit[0])
kettle_c = kettle_raw * float(g_fit[1])
# levels after the join (dB re the fitted continuation = Scene 4's -23 / -31): the street thins under talk; the
# kettle, at the end of its boil in this file, stays a soft hiss and hands to the steady boil below
STREET_ENV = [(T0, 0.0), (0.35, 0.0), (1.6, 0.0), (2.1, -3.0), (4.4, -3.0), (4.9, -2.0), (9.8, -2.0),
              (10.4, -1.0), (T1, -1.0)]
_d = drift(51, 1.0)
_d = 1 + (_d - 1) * qs(0.35, 1.5)                                  # no drift until the join is done
street = (street_c.T * (s4q * env(STREET_ENV) * _d)).T
s4stall_hand = (s4["stall"].T * (1 - qs(-0.15, 0.35))).T            # Scene 4's own stall stem, out over the dissolve
street_in = qs(-0.15, 0.35)
street = (street.T * street_in).T
kettle_end = (kettle_c.T * (s4q * street_in * (1 - qs(1.6, 3.4)))).T   # the old boil's end, crossed to the steady boil
# a steady soft boil (file 96 s on: no clinks) for the rest of the scene, in under the S5-01 wide
kettle2 = stretch(SRC3 / "fs-627045_5843132.mp3", 96.0, 1.6, T1, hp=200, lp=7000, w=0.3, pre=0.6)
kettle2 = kettle2 * np.array([db(-5), 1.0], np.float32)
kettle2 = (kettle2.T * (qs(1.6, 3.4) * env([(T0, -33), (9.8, -33), (10.3, -31), (T1, -31)]) * drift(52, 1.0))).T
stall_bed = street + kettle_end + kettle2 + s4stall_hand

# ================================================================ 2. the after-rain layers
# drips from the tarp edge and the tree onto wood (irregular, 1 to 2 a second, own birds far under), centre-wide
drips = stretch(SRC5 / "fs-452296_612689.mp3", 16.0, T0, T1, hp=350, w=0.85)
drips = (drips.T * (qs(-0.35, 0.6) * env([(T0, -27), (1.8, -27), (2.2, -30), (4.4, -30), (4.9, -29), (T1, -29)])
                    * drift(53, 1.5, 3.0))).T
# a few drips on the kiosk's tin roof (sparse), picture right (the kiosk side in W and F)
tin = stretch(SRC5 / "fs-637774_612689.mp3", 36.0, T0, T1, hp=700, w=0.5)
tin = tin * np.array([db(-4), 1.0], np.float32)
tin = (tin.T * (qs(-0.2, 0.8) * env([(T0, -35), (T1, -35)]))).T
# birds coming back: mynas and house sparrows (file 16 s on: chirps, no squawk), up in the lull, thinner under talk
birds = stretch(SRC5 / "fs-752071_71257.mp3", 16.0, T0, T1, hp=1400, lp=8000, w=0.7)
birds = (birds.T * (qs(-0.35, 0.5) * env([(T0, -27), (1.7, -27), (2.2, -33), (4.3, -33), (4.9, -31), (9.6, -32),
                                           (10.4, -30), (T1, -30)]) * drift(54, 2.0, 2.5))).T
# one far koel (Scene 4's landing bird, now in the street), in the wide's lull, far left (the tree side)
fx = np.zeros((N, 2), np.float32)
REF = to_speech(filt(load(TK / "him-2.mp3", 0.0, 2.05, mono=True), "highpass", 80))
SPEECH_RMS = active_rms(REF)
koel = clip(SRC4 / "fs-460466_923357.mp3", 2.10, 2.90, lp=3200, hp=500, fi=0.03, fo=0.2)
koel = koel * (SPEECH_RMS / active_rms(koel))
B_KOEL = 0.80
place(fx, space(koel, IR_OUT, -6, -0.55), B_KOEL, -34)
# one far wet-road pass (a car through the wet street, beyond the bench), peak at 0.95 in the wide, gone before his line
B_ROAD = 0.95
road = stretch(SRC5 / "fs-613963_2061858.mp3", 13.3 - B_ROAD + T0, T0, 2.4, hp=70, lp=4500, w=0.9, pre=0.0,
               level=False)
road = road * db(SPEECH_LUFS - lufs(load(SRC5 / "fs-613963_2061858.mp3", 12.3, 2.0)))  # its pass levelled to speech
road = (road.T * (qs(-0.35, 0.3) * (1 - qs(1.55, 2.15)) * env([(T0, -30), (T1, -30)]))).T
# the uncle sets a steel glass down after wiping it (the lull, before the turn): picture right, the counter
B_GLASS = 1.45
gl = clip(SRC3 / "fs-627045_5843132.mp3", 133.36, 133.80, lp=7500, hp=300, fi=0.003, fo=0.18)
gl = gl * (SPEECH_RMS / active_rms(gl))
place(fx, space(gl, IR_OUT, -12, 0.45), B_GLASS, -30)
# S5-04: a glass touched on the counter behind the laugh (the owner's pour), after the laugh's first burst
B_GLASS2 = 11.15
gl2 = clip(SRC3 / "fs-627045_5843132.mp3", 135.56, 135.95, lp=6500, hp=300, fi=0.003, fo=0.15)
gl2 = gl2 * (SPEECH_RMS / active_rms(gl2))
place(fx, space(gl2, IR_OUT, -12, 0.30), B_GLASS2, -35)
bed = stall_bed + drips + tin + birds + road

# ================================================================ 3. the voices (placed by shot and screen side)
voice = np.zeros((N, 2), np.float32)
lines = []

# v4 (Sourabh 2026-11-17, ANIM-BRIEF-S5-LAUGH2): every voice sounds from its person on screen: one room (IR_OUT) for
# all three, wet by shot distance only (two-shot/OTS close: -17; three-shot F a step wider: -15), level by nearness,
# pans gentle (0.15 to 0.30, mono-safe), no far-background treatment on anyone talking in the shot.
WET_CLOSE, WET_THREE = -17.0, -15.0
# his line (him-2, picked by measure: TAKES.md): close, slightly left (screen direction), the stall's open slap
him = REF
on_him = onset(him)
AT_HIM = BEAT["his_line_first_syllable"]
place(voice, space(him, IR_OUT, WET_CLOSE, -0.15, dry_db=-0.5), AT_HIM - on_him)
lines.append({"id": "01-him", "speaker": "BETA", "take": "takes/him-2.mp3 0.00-2.05",
              "text": "Aur suna, tera kya chal raha hai?", "voice_on": AT_HIM,
              "end": round(AT_HIM - on_him + 1.95, 2), "pan": -0.15, "level_db": 0})

# A's reply (v4: in-scene, his level; was background chat 8 dB under his line), edited from two takes so its beats land on the plan:
# seg1 "Kuch khaas nahi yaar" (reply-2) from 5.0; seg2 "pehle hi din boss ki kursi pe baith gaya" (reply-1) with
# "boss" on the funny turn (6.8); seg3 "wo bola... bhai, ek chai la de!" (reply-1, laughing) with "chai" at about 9.5
# and the gap inside it shortened. In S5-02 (5.0 to 5.6) A faces us at picture right; from the S5-03 cut his back is
# to us at picture right: duller (off axis) and a little lower.
A_SEGS = [  # take, file a, file b, scene time of file a
    ("reply-2.mp3", 0.04, 1.10, 4.96),
    ("reply-1.mp3", 5.86, 7.80, 6.16),
    ("reply-1.mp3", 7.93, 8.80, 8.12),
    ("reply-1.mp3", 9.04, 10.30, 8.92),
]
a_raw = np.zeros(N, np.float32)
for f, a, b, at in A_SEGS:
    x = clip(TK / f, a, b, hp=90, fi=0.012, fo=0.06)
    i = int(round((at - T0) * SR))
    a_raw[i:i + len(x)] += x[: N - i]
a_raw = to_speech(a_raw)
# v4: an in-scene voice (was -8 dB "background chat", Sourabh: it sounded like it came from somewhere else). S5-02: A
# beside him at picture right, the same size: his level, his room, pan +0.20. S5-03: A in the foreground at picture
# right, back to us, nearer than him: full level, only a touch of off-axis air (lowpass 7 kHz), pan +0.25. S5-04:
# A in the middle of the three-shot: a step wider (wet -15, dry -1), pan +0.05.
A_LVL = 0.0
cut_o = qs(5.6 - SOFT / 2, 5.6 + SOFT / 2)
a_face = space(a_raw, IR_OUT, WET_CLOSE, 0.20, dry_db=-0.5)[:N]
a_back = space(filt(a_raw, "lowpass", 7000), IR_OUT, WET_CLOSE, 0.25, dry_db=0.0)[:N]
a_voice = (a_face.T * (1 - cut_o)).T + (a_back.T * cut_o).T
# in the S5-04 three-shot (from 10.0) his laughing tail is face-on again, centre
cut_f = qs(10.0 - SOFT / 2, 10.0 + SOFT / 2)
a_three = space(a_raw, IR_OUT, WET_THREE, 0.05, dry_db=-1.0)[:N]
a_voice = (a_voice.T * (1 - cut_f)).T + (a_three.T * cut_f).T
voice += a_voice * db(A_LVL)
lines.append({"id": "02-friendA", "speaker": "FRIEND_A", "take": "takes/reply-2.mp3 + reply-1.mp3 (edited, A_SEGS)",
              "text": "Kuch khaas nahi yaar... pehle hi din boss ki kursi pe baith gaya! Wo bola... "
                      "bhai, ek chai la de!", "voice_on": 5.0, "end": round(8.92 + 10.24 - 9.04, 2),
              "segments": [{"take": f, "file": [a, b], "at": at} for f, a, b, at in A_SEGS],
              "pan": "0.20 (S5-02) > 0.25 foreground (S5-03) > 0.05 (S5-04)", "level_db": A_LVL})

# the laughs: B's small chuckle off screen on the funny turn; then the three together (B biggest, A, his own soft
# breath laugh under the friends') from 9.87, 4 frames before the S5-04 cut; S5-04 positions: him picture left (20%),
# A next to him, B on the stool at picture right
LAUGHS = [  # id, speaker, take, a, b, at (onset), pan, level, lowpass, wet
    # v4: B off screen in S5-03 (on his stool behind A, as in S5-02): picture right, a step back; the laughs in the
    # three-shot: one room (wet -15), pans to each face (him left -0.25, A centre +0.05, B right +0.25)
    ("03-b-chuckle", "FRIEND_B", "bchuckle2-1.mp3", 0.20, 0.82, BEAT["b_small_laugh"], 0.30, -15.0, 6500, WET_CLOSE + 2),
    ("04-b-laugh", "FRIEND_B", "blaugh-2.mp3", 0.18, 2.75, BEAT["laugh_burst"], 0.25, -6.0, None, WET_THREE),
    # v5 (Sourabh 2026-11-17, ANIM-BRIEF-S5-LAUGH3: "only B laughs in the last seconds; A and he just have their
    # mouths open"): THREE distinct laughs in the second burst. The first-burst laughs of A and him up (-9 > -7.5,
    # -12 > -9) so they are heard, and each gets a second laugh with B's run (B 11.23, A 11.33, him 11.43: staggered):
    # him = Scene 6+7's take hislaugh2-1, its SECOND "hahaha" phrase 2.25-3.25 (AST snicker/giggle/laughter; Scene 7
    # uses 0.00-2.00 of it, so not the same laugh twice); A = his only laugh phrase (alaugh2-1 0.52-1.12) re-shaped so
    # it is not a copy of his first: rubberband 1.25x longer, +0.8 st, formants kept (his timbre). B dips 2 dB from
    # 11.15 so the other two are clearly heard (B still the loudest). No new ElevenLabs credits.
    ("05-a-laugh", "FRIEND_A", "alaugh2-1.mp3", 0.52, 1.12, 10.12, 0.05, -7.5, None, WET_THREE),
    ("06-him-laugh", "BETA", "hislaugh2-2.mp3", 0.24, 0.62, 10.02, -0.25, -9.0, None, WET_THREE),
    ("07-a-laugh2", "FRIEND_A", "alaugh2-1.mp3|rb", 0.52, 1.12, 11.33, 0.08, -7.0, None, WET_THREE),
    ("08-him-laugh2", "BETA", "../../S6-S7/takes/hislaugh2-1.mp3", 2.25, 3.25, 11.43, -0.25, -7.5, None, WET_THREE),
]
B_DIP = (11.15, 11.30, -2.0)   # B's laugh: -2 dB from the second burst on (ramp 11.15 to 11.30)


def reshape(path, a, b, tempo=0.8, semis=0.8):
    """rubberband (formants kept) on a take slice: tempo < 1 = longer, pitch up `semis`."""
    src, dst = HERE / "_rb_in.wav", HERE / "_rb_out.wav"
    write(src, np.stack([load(path, a, b - a, mono=True)] * 2, 1))
    subprocess.run(["rubberband", "-q", "-3", "-F", "-T", f"{tempo}", "-p", f"{semis}", str(src), str(dst)], check=True)
    y = load(dst, mono=True)
    src.unlink(); dst.unlink()
    return y


laugh_dry = {}                                   # v5: each speaker's laughs alone (dry, as placed) for the mouth charts
for lid, who, f, a, b, at, p, lvl, lp, wet in LAUGHS:
    if f.endswith("|rb"):
        x = filt(reshape(TK / f[:-3], a, b), "highpass", 90)
        x = fade(x, 0.01, 0.12)
    else:
        x = clip(TK / f, a, b, lp=lp, hp=90, fi=0.01, fo=0.25 if (b - a) > 1 else 0.1)
    x = x * (SPEECH_RMS / active_rms(x))     # RMS levelling: clips under 0.4 s have no gated LUFS
    on = onset(x)
    sp = space(x, IR_OUT, wet, p)
    if lid == "04-b-laugh":
        g = np.interp(at - on + np.arange(len(sp)) / SR, B_DIP[:2], [1.0, db(B_DIP[2])]).astype(np.float32)
        sp = (sp.T * g).T
    place(voice, sp, at - on, lvl)
    d = laugh_dry.setdefault(who, np.zeros((N, 2), np.float32))
    place(d, x * (g[:len(x)] if lid == "04-b-laugh" else 1.0), at - on, lvl, p=0.0)
    lines.append({"id": lid, "speaker": who, "take": f"takes/{f} {a:.2f}-{b:.2f}", "text": "(laugh)",
                  "voice_on": at, "end": round(at - on + len(x) / SR, 2), "pan": p, "level_db": lvl})
for who, d in laugh_dry.items():
    write(HERE / "stems" / "laughs" / f"{who}.wav", d)

# ================================================================ 4. the music: Simple Duet, "the lift"
TRACK_GAIN = SPEECH_LUFS - lufs_file(TRACK)
src = load(TRACK) * db(TRACK_GAIN)
OFFSET = 140.82                     # source = t + 140.82: the full entry (source 148.42) lands at 7.6
s0 = int(round((T0 + OFFSET) * SR))
music = src[s0:s0 + N].copy()
# source 140.5 to 141.3 is the last note of the phrase before the soft passage (about -22 dBFS): faded in under the
# dissolve so it reads as an entry, not a cut note; the soft passage (141.5 to 146, about 16 dB under the full part)
# sits at -14; the swell before the entry (146.5) and the full entry (148.42 = 7.6) at -16; it runs on into Scene 6
# (its sub-phrase ends about source 154 = t 13.2) without a stop.
# v1 check: at a flat -16 the full part (about 5 dB over the track's average) sat level with the laughs; so the bloom
# is -16 on the smile, then a slow ride (1 s and more per move) under A's story and down under the punch line and
# the laugh, and back up as the laugh fades, into Scene 6.
MUSIC_ENV = [(T0, -70.0), (0.0, -34.0), (0.6, -20.0), (1.3, -14.0), (2.1, -14.0), (2.25, -15.0), (4.2, -15.0),
             (4.6, -14.0), (7.0, -14.0), (7.55, -16.0), (8.4, -16.0), (9.3, -19.0), (9.8, -22.0), (10.9, -22.0),
             (12.0, -17.0), (T1, -17.0)]
music = (music.T * env(MUSIC_ENV)).T
# 1 to 4 kHz carve under his line and A's reply (sound-mix: carve, do not duck harder)
A_ON, A_END = 4.96, 10.15
mask = np.maximum(qs(AT_HIM - 0.3, AT_HIM) * (1 - qs(4.25, 4.85)), qs(A_ON - 0.3, A_ON) * (1 - qs(A_END, A_END + 0.6)))
band = signal.sosfiltfilt(signal.butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), music, axis=0).astype(np.float32)
CARVE_DB = -2.5
music = music + (band.T * ((db(CARVE_DB) - 1) * mask)).T
music = music + s4music


# ================================================================ 5. the mix and Scene 1's bus
def peak_ctl(x, ceil, att=0.002, rel=0.08):
    from scipy.ndimage import maximum_filter1d
    a = np.abs(x).max(1)
    pk = maximum_filter1d(a, int(att * SR) * 2 + 1)
    g = np.minimum(1.0, ceil / (pk + 1e-9))
    kk = np.exp(-1 / (rel * SR))
    out = np.empty_like(g)
    cur = 1.0
    for i in range(len(g)):
        cur = g[i] if g[i] < cur else g[i] + (cur - g[i]) * kk
        out[i] = cur
    return (x.T * out).T


fx = peak_ctl(fx, SPEECH_RMS * db(6.0))
stems = dict(voice=voice, bed=bed, fx=fx, s4tail=s4tail, music=music)
mix = sum(stems.values())
mix[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))[:, None]
for kname, v in stems.items():
    write(HERE / "stems" / f"{kname}.wav", v)
pre = HERE / "_premix.wav"
write(pre, mix)
out = HERE / "S5-FINAL-music.wav"
CHAIN = (f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
         "aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af", CHAIN, "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)

# the join for listening: Scene 4's file from its t 2.25 to 6.90, then this file, 0.2 s equal-gain crossfade
s4f = load(AU / "S4" / "S4-v3-FINAL-music.wav")
s5f = load(out)
a4 = int(round((2.25 + 0.35) * SR)); c4 = int(round((6.90 + 0.35) * SR)); xf = int(0.2 * SR)
ramp = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
head = s4f[a4:c4 + xf].copy()
head[-xf:] = head[-xf:] * (1 - ramp) + s5f[:xf] * ramp
join = np.concatenate([head, s5f[xf:]])
write(HERE / "_join.wav", join)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "_join.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                str(HERE / "S4S5-join.mp3")], check=True)
(HERE / "_join.wav").unlink()

# ================================================================ timing.json (the scene clock)
T = {
    "scene": "Thoda Waqt S5 (the same tea stall months later, just after rain; he starts the talk)",
    "clock": "S5 t: 0 = centre of the Scene 4 > S5-01 dissolve (= S4 t 7.25); 12.0 = centre of the S5-04 > Scene 6 "
             "dissolve; picture 30 fps",
    "file": {"name": "S5-FINAL-music.wav", "starts_at_t": T0, "ends_at_t": T1, "length": round(T1 - T0, 3),
             "file_time": "t + 0.35"},
    "sample_rate": SR, "master_gain_db": MASTER_DB, "scene_end": 12.0,
    "join_in": {"dissolve": [-0.35, 0.35], "from": "Scene 4 (S4-01e, the bloom window)",
                "audio": "S4-v3-FINAL-music.wav to S4 t 6.90 (its file time 7.25), then this file from its start; "
                         "0.2 s equal-gain crossfade (identical signal under it: this file's first 0.7 s carry Scene 4's "
                         "stems-v3 sample-exact)"},
    "join_out": {"dissolve": [12.0 - DIS / 2, 12.0 + DIS / 2], "to": "Scene 6 (he goes home)",
                 "audio": "the music keeps playing (no stop): at t 12.0 the source is %.2f s at -17 vs speech; "
                          "its sub-phrase ends about source 154 (t 13.2); Scene 6 continues source = t6 + %.2f"
                          % (12.0 + OFFSET, 12.0 + OFFSET)},
    "cuts": [{"id": c, "camera": cam, "t": s, "join": "dissolve 0.7" if i == 0 else "soft cut 8 frames"}
             for i, (c, cam, s) in enumerate(CUTS)],
    "beats": {**BEAT, "koel": B_KOEL, "wet_road_pass_peak": B_ROAD, "glass_set_down": B_GLASS,
              "glass_touch_s5_04": B_GLASS2},
    "lines": lines,
    "music": {"track": "Simple Duet, Kevin MacLeod (incompetech.com), CC BY 4.0",
              "file": "../music-cands-film/p2-simple-duet.mp3", "track_gain_db": round(TRACK_GAIN, 2),
              "source": "t + %.2f (the lift)" % OFFSET, "full_entry": {"source": 148.42, "t": round(148.42 - OFFSET, 2)},
              "env_db_vs_speech": MUSIC_ENV, "carve_1_4k_db": CARVE_DB,
              "scene4_music": "Scene 4's M3 (source t + 42.69) in its own dip, out by t 0.03 (before its 42.75 phrase)",
              "for_scene_6": "continue source = t + %.2f at -17 (no stop); 'the ending' (3:03) stays for Scene 7"
                             % OFFSET},
    "stall_continued": {"street": {"file": "audio/S3/sfx/src/fs-689356_1661766.mp3",
                                   "file_time_at_t": "116.475 + t", "fit_db": round(G_STREET, 2)},
                        "kettle_end": {"file": "audio/S3/sfx/src/fs-627045_5843132.mp3",
                                       "file_time_at_t": "124.475 + t", "fit_db": round(G_KETTLE, 2),
                                       "out": [1.6, 3.4]},
                        "kettle_steady": {"file": "audio/S3/sfx/src/fs-627045_5843132.mp3",
                                          "file_time_at_t": "96.0 + (t - 1.6)", "in": [1.6, 3.4]}},
}
(HERE / "timing.json").write_text(json.dumps(T, indent=1))
print("written", out, "fit street %.2f dB kettle %.2f dB" % (G_STREET, G_KETTLE))
