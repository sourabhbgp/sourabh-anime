"""Thoda Waqt, Scene 3 (passing days, uneven healing): the complete scene audio, NO music (music goes on last).

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S3/mix_s3.py
Out:  S3-FINAL.wav/.mp3, stems/ (voice, room, fx), S2S3-join.mp3 (Scene 2's last 6 s into Scene 3), timing.json.

Brief: AUDIO-BRIEF-S3.md. Clock: konte-S3-full.json (40.0 s, 13 cuts); t = 0 is the S3-01 start (the centre of the
0.7 s dissolve from S2-16c). Every line and sound is placed where its speaker or cause is on screen (pan + distance).
Sourabh 2026-11-17: 3F is a DRY evening on another day (no wet tyres, no drips); the rain belongs only to the crying
night (3E) and stops under the dissolve into 3F.
Levels: every source is levelled to speech loudness first (SPEECH_LUFS), so each gain reads as dB vs speech. Scene 1's
master gain and limiter (audio/S1/timing.json), so speech is level across the joins. Sad mode: no pops, no stings,
nothing new in a story-turn pause. Sources and licences: CREDITS.md. Sound sheet: SOUND.md.
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
AU = HERE.parent
SRC = HERE / "sfx" / "src"
SRC2 = AU / "S2" / "sfx" / "src"
SR = 48000
SPEECH_LUFS = -18.0
MASTER_DB = json.loads((AU / "S1" / "timing.json").read_text())["master_gain_db"]  # 11.42
SH = 5.6     # v2 (Sourabh 2026-11-17, 3B option A "Let her talk", board/S3B-OPTIONS.md): 3B is 11.6 s (was 6.0);
             # every time after 3B is SH later (written as X + SH below, X = the v1 time)
END = 40.0 + SH
N = int(END * SR)
t = np.arange(N) / SR


# ================================================================ helpers (as mix_s2.py)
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
    ramp = lambda n: np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    if na:
        x[:na] = (x[:na].T * ramp(na)).T
    if nb:
        x[-nb:] = (x[-nb:].T * ramp(nb)[::-1]).T
    return x


def pan(m, p):
    a = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1).astype(np.float32)


def lufs(x):
    tmp = HERE / "_lvl.wav"
    write(tmp, x if x.ndim == 2 else np.stack([x, x], 1))
    o = subprocess.run(["ffmpeg", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    tmp.unlink()
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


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


IR_ROOM = make_ir(0.4, 7, 5000)                                   # his bedroom (Scene 2's)
IR_OUT = make_ir(0.25, 11, 4500, ((0.012, 0.35), (0.031, 0.2)))   # the open roadside: short, a wall and the tarp
IR_MEM = make_ir(0.7, 21, 3500, (), pre=0.02)                     # the memory: a SHORT soft tail (Sourabh 2026-11-17:
                                                                  # the 2.6 s dark tail made the words unclear)


def space(m, ir, wet_db, p, dry_db=0.0, wet_pan=None):
    wet = signal.fftconvolve(m, ir).astype(np.float32) * db(wet_db)
    dry = np.r_[m, np.zeros(len(wet) - len(m), np.float32)] * db(dry_db)
    return pan(dry, p) + pan(wet, -p * 0.4 if wet_pan is None else wet_pan)


def place(buf, x, at, gain_db=0.0, p=None):
    x = x * db(gain_db)
    if x.ndim == 1:
        x = pan(x, p or 0.0)
    i = int(round(at * SR))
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


def window(a, b, fi, fo):
    """0 outside [a-fi/2, b+fo/2], equal-power cosine ramps centred on a and b (dissolves)."""
    up = np.clip((t - (a - fi / 2)) / max(fi, 1e-6), 0, 1)
    dn = np.clip(((b + fo / 2) - t) / max(fo, 1e-6), 0, 1)
    return (np.sin(up * np.pi / 2) * np.sin(dn * np.pi / 2)).astype(np.float32)


def drift(seed, depth_db=1.5, period=6.0):
    rng = np.random.default_rng(seed)
    kt = np.arange(0, END + period, period / 3)
    return db(np.interp(t, kt, rng.uniform(-depth_db, depth_db, len(kt)))).astype(np.float32)


def bed(path, start, a, b, fi=0.7, fo=0.7, hp=None, lp=None, w=1.0):
    """One unlooped stretch of a recording laid from scene time a to b (file time `start` at scene time a),
    levelled to speech, its own dissolve ramps."""
    pre = fi / 2
    x = load(path, start=max(0.0, start - pre), dur=(b - a) + pre + fo / 2 + 0.1)
    if hp:
        x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    x = to_speech(x)
    if w != 1.0:  # narrower stereo
        m = x.mean(1, keepdims=True)
        x = m + (x - m) * w
    out = np.zeros((N, 2), np.float32)
    place(out, x, a - pre)
    return (out.T * window(a, b, fi, fo)).T


def clip(path, a, b, lp=None, hp=60, fi=0.004, fo=0.08, ref=None):
    x = load(path, start=a, dur=b - a, mono=True)
    x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    x = fade(x, fi, fo)
    return x * (SPEECH_RMS / active_rms(x))


# ================================================================ THE CLOCK (konte-S3-full.json, cut starts)
CUTS = [("S3-01", 0.0), ("S3-01b", 3.0), ("S3-02", 5.5), ("S3-03", 8.0), ("S3-03c", 10.0), ("S3-04", 14.0),
        ("S3-05", 15.8), ("S3-06", 14.0 + SH), ("S3-07", 17.0 + SH), ("S3-08", 23.5 + SH), ("S3-09", 28.5 + SH),
        ("S3-10", 31.0 + SH), ("S3-11", 34.0 + SH), ("S3-12", 36.0 + SH)]
DISSOLVES = {"S2_to_3A": 0.0, "3A_to_3B": 8.0, "3B_to_3C": 14.0 + SH, "3D_in": 23.5 + SH, "3D_to_3E": 28.5 + SH,
             "3E_to_3F": 36.0 + SH}
DIS = 0.7

V = HERE / "voice"
LINES = [  # id, file, first word at, speaker, text
    ("01-mummy", "01-mummy.wav", 1.00, "MUMMY", "Thoda kha le beta."),
    ("02-him", "02-him.wav", 3.35, "BETA", "Haan maa, rakh do."),
    ("03-girl-msg", "03-girl-msg.wav", None, "GIRL", "(old voice message) a laugh... Sun na... main aaj na, soch rahi th-"),
    ("04-frienda", "04-frienda.wav", 17.55 + SH, "FRIEND_A", "Tu aaya kar, baat karne ka mann nahi hai toh mat kar."),
    ("05-girl-memory", "../../S1/voice/05-girl.wav", 29.55 + SH, "GIRL", "(memory, Scene 1's take) Ab mann badal gaya."),
]
MSG_STOP = 12.40   # v2: on his face (S3-03c), his thumb stops it inside "thi" (the file ends there; heard, not seen)


def onset(m):
    thr = np.abs(m).max() * 0.02
    return np.argmax(np.abs(m) > thr) / SR, (len(m) - np.argmax(np.abs(m[::-1]) > thr)) / SR


voice = np.zeros((N, 2), np.float32)
line_info = []
raw = {k: load(V / f, mono=True) for k, f, *_ in LINES}
REF = filt(raw["02-him"], "highpass", 80)
SPEECH_RMS = active_rms(to_speech(REF))   # 'speech level' = a close line levelled to SPEECH_LUFS

# 01 Mother: off screen, from the door behind the camera (picture right), soft: a little off-mic, the room's echo up
m = to_speech(filt(filt(raw["01-mummy"], "highpass", 90), "lowpass", 7000))
on0, off0 = onset(raw["01-mummy"])
place(voice, space(m, IR_ROOM, -13.5, 0.45, dry_db=-7.5), LINES[0][2] - on0)
# 02 Him: near, at the window, without turning: close and dry-ish, a touch left of centre (he faces the window)
m = to_speech(REF)
on1, off1 = onset(raw["02-him"])
place(voice, space(m, IR_ROOM, -19.0, -0.12, dry_db=-1.0), LINES[1][2] - on1)
# 03 The old voice message through the phone's small speaker (in his hands, centre): band-limited, a little
# boxy and gritty, quieter than a person; it ends where his thumb stops it (a hard 4 ms cut is in the file)
m = raw["03-girl-msg"]
m = filt(filt(m, "highpass", 380, 4), "lowpass", 3800, 4)
m = m + 0.6 * filt(filt(m, "highpass", 900), "lowpass", 1600)       # the small speaker's honk
m = np.tanh(m / (np.abs(m).max() * 0.6)) * np.abs(m).max() * 0.6    # a little grit
m = to_speech(m)
MSG_ON = MSG_STOP - len(m) / SR
on3, _ = onset(raw["03-girl-msg"])
msg = space(m, IR_ROOM, -18.0, -0.03, dry_db=-7.0)
msg[len(m):] = 0.0  # no room tail after the stop either: the speaker is cut, the room goes quiet at once
place(voice, msg, MSG_ON)
# 04 Friend A: picture right foreground (his shoulder), close, outdoors at the stall: short open slap
m = to_speech(filt(raw["04-frienda"], "highpass", 85))
on4, off4 = onset(raw["04-frienda"])
place(voice, space(m, IR_OUT, -17.0, 0.30, dry_db=-1.0), LINES[3][2] - on4)
# 05 The memory: v4 (Sourabh 2026-11-17): REMOVED entirely. No "Ab mann badal gaya" in Scene 3: only the rain starting
# on the window and his face carry 3E. (v1b placed it clearer; v1c played it in a flashback, FLASHBACK = True below.)
on5, off5 = onset(raw["05-girl-memory"])

for (k, f, at, who, text), (on, off) in zip(LINES, [(on0, off0), (on1, off1), (None, None), (on4, off4), (on5, off5)]):
    if k == "03-girl-msg":
        line_info.append({"id": k, "speaker": who, "text": text, "file": f"voice/{f}", "voice_on": round(MSG_ON + on3, 3),
                          "end": MSG_STOP, "note": "playing from the phone; stopped mid-word by his thumb at end"})
    else:
        line_info.append({"id": k, "speaker": who, "text": text, "file": f"voice/{f}" if "S1" not in f else "../S1/voice/05-girl.wav",
                          "voice_on": at, "end": round(at + (off - on), 3)})
L = {d["id"]: d for d in line_info}

# his non-verbal sounds: his own voice (BETA) from the approved Scene 1 and 2 takes
BR1, BR2 = AU / "S1" / "breath" / "seg", AU / "S2" / "breath"
B = {}
# S3-05: a long breath out as his head goes back against the mattress (S1 ba4: sigh), controlled, not a sob
B["long_breath"] = 16.30
br = clip(BR1 / "ba4.wav", 0.0, 1.05, lp=5000, fi=0.06, fo=0.35)
place(voice, space(br, IR_ROOM, -20, -0.05), B["long_breath"], -21)
# S3-10: one held breath in through the nose (S2 in1, as Scene 2's held breath)
B["held_breath"] = 31.75 + SH
br = clip(BR2 / "in1.mp3", 0.0, 0.62, lp=5500, fi=0.05, fo=0.12)
place(voice, space(br, IR_ROOM, -20, 0.0), B["held_breath"], -25)
# S3-11: one small held-in catch (Scene 1's approved cry take, the same catch), dark: his face is in the pillow
B["catch"] = 34.55 + SH
c = clip(AU / "S1" / "voice" / "cry.wav", 0.15, 0.58, lp=1600, fi=0.02, fo=0.12)
place(voice, space(c, IR_ROOM, -22, 0.0), B["catch"], -22)

# ================================================================ PLACES (beds: unlooped stretches, one per place)
room = np.zeros((N, 2), np.float32)
d = DISSOLVES
# room air: the faint air of each room (seeded, dark, slow random level; never a hum), under all indoor beats
rng = np.random.default_rng(3)
air = to_speech(filt(filt(rng.standard_normal((N, 2)).astype(np.float32), "lowpass", 900), "highpass", 60))
indoor = np.maximum(window(-1.0, d["3B_to_3C"], 0.1, DIS), window(d["3D_to_3E"], d["3E_to_3F"], DIS, DIS))
room += (air.T * (db(-47) * drift(13, 2, 5) * indoor)).T

# 3A AFTERNOON (0 to 8): birds outside the open window, dry; neighbours far (rural terrace afternoon, 398860)
aft = bed(SRC / "fs-398860_7631926.mp3", 5.0, 0.0, d["3A_to_3B"], fi=DIS, fo=DIS, hp=300, lp=6000, w=0.6)
# the window is in front of him (picture centre-left in S3-01); closer in his close at the grille (S3-01b),
# small and far behind the desk in S3-02; a dip under her line and his
aft = (aft.T * env([(0, -25), (0.8, -28), (2.6, -28), (3.0, -22), (3.3, -26), (4.8, -26), (5.3, -23), (5.5, -29),
                    (8.0, -30)], 0.25)).T
room += (aft * np.array([1.0, db(-3)], np.float32))
# one far pressure cooker whistle from another house under the dissolve: home life, time has passed (536520)
ck = clip(SRC / "fs-536520_8268006.mp3", 1.60, 2.55, lp=2600, hp=500, fi=0.12, fo=0.35)
place(room, space(ck, IR_OUT, -8, 0.35), 0.05, -31)

# 3B NIGHT (8 to 19.6, v2 option A): near silence: the room air, very faint far crickets. Nothing is added on her
# words or in the first second after the stop (12.4). The room does not change at the stop; 0.5 s later the crickets
# lift 2 dB over 1.5 s (the room comes forward when she is gone). Then, only in the silence: one far dog (left), one
# far two-wheeler on the main road (left to right, very faint), his breath (above), the phone's knock (below).
B["msg_stop"] = MSG_STOP
B["crickets_lift"] = [MSG_STOP + 0.5, MSG_STOP + 2.0]
nite = bed(SRC / "fs-482687_6996854.mp3", 12.0, d["3A_to_3B"], d["3B_to_3C"], fi=DIS, fo=DIS, hp=1500, lp=5000, w=0.5)
room += (nite.T * env([(0, -48), (MSG_STOP + 0.5, -48), (MSG_STOP + 2.0, -46), (END, -46)])).T
B["far_dog"] = 17.00
dog = clip(SRC / "fs-705299_1661766.mp3", 20.40, 21.20, lp=2200, hp=300, fi=0.02, fo=0.25)
place(room, space(dog, IR_OUT, -6, -0.45), B["far_dog"], -33)
B["far_two_wheeler"] = [18.0, 19.2]
tw = load(SRC / "fs-450702_612689.mp3", start=21.4, dur=1.2, mono=True)
tw = fade(filt(filt(tw, "highpass", 120), "lowpass", 2200), 0.45, 0.5)
tw = tw * (SPEECH_RMS / active_rms(tw))
twp = np.linspace(-0.55, 0.45, len(tw))
tw2 = np.stack([tw * np.cos((twp + 1) * np.pi / 4), tw * np.sin((twp + 1) * np.pi / 4)], 1)
place(room, tw2, B["far_two_wheeler"][0], -40)

# 3C STALL, late afternoon (14 to 23.5): a Bengaluru residential cross road (404900): crows on the wide,
# vehicles, far voices; the kettle hissing at the kiosk (picture right); thinner under A's line
PRE = 4 / 24   # the stall street pre-laps 4 frames before the dissolve
st = bed(SRC / "fs-404900_3288322.mp3", 36.0 - PRE, d["3B_to_3C"] - PRE, d["3D_in"], fi=DIS, fo=DIS, hp=90, w=0.8)
st = (st.T * env([(x + SH, g) for x, g in [(13.6, -22), (16.6, -22), (17.3, -27), (21.2, -27), (22.2, -25), (23.5, -25)]], 0.3)).T
room += st
kt = bed(SRC / "fs-627045_5843132.mp3", 86.0 - PRE, d["3B_to_3C"] - PRE, d["3D_in"], fi=DIS, fo=DIS, hp=200, lp=7000, w=0.3)
kt = (kt.T * env([(x + SH, g) for x, g in [(13.6, -31), (16.8, -31), (17.2, -29), (17.4, -33), (21.2, -33), (22.0, -30), (23.5, -30)]], 0.3)).T
room += (kt * np.array([db(-4), 1.0], np.float32))

# 3D STALL, morning (23.5 to 28.5): morning birds (508976), the kettle (thicker steam), a far street
mb = bed(SRC2 / "fs-508976_3662372.mp3", 18.0, d["3D_in"], d["3D_to_3E"], fi=DIS, fo=DIS, hp=250, w=0.8)
room += (mb.T * db(-25)).T
kt2 = bed(SRC / "fs-627045_5843132.mp3", 98.0, d["3D_in"], d["3D_to_3E"], fi=DIS, fo=DIS, hp=200, lp=7000, w=0.3)
room += (kt2 * np.array([db(-5), 1.0], np.float32)) * db(-30)
fst = bed(SRC / "fs-404900_3288322.mp3", 84.0, d["3D_in"], d["3D_to_3E"], fi=DIS, fo=DIS, hp=90, lp=3500, w=0.8)
room += fst * db(-31)

# 3E RAIN (28.5 to 36): the rain starts on his window (picture left) and grows; it stops under the dissolve to 3F.
# The start is real: Scene 2's own recording of a shower from a bedroom with the window open (844678, the same room
# sound as Scene 2), at the moment the shower begins (file 15 s: a few drops, 16 to 20 s the spatter arrives, then rain)
rain = bed(SRC2 / "fs-844678_12896641.mp3", 15.0, d["3D_to_3E"], d["3E_to_3F"], fi=DIS, fo=DIS, hp=120, lp=6000, w=0.7)
rain = rain * np.array([1.0, db(-5)], np.float32)                     # the window is picture left
rain = (rain.T * env([(x + SH, g) for x, g in [(28.0, -23), (31.0, -23), (34.0, -21), (36.4, -21)]], 0.4)).T
room += rain

# 3F DUSK, DRY (36 to 40), another day (Sourabh 2026-11-17: not after rain): a city neighbourhood at dusk, far
# traffic, birds settling (689356); the kettle; no wet tyres, no drips
dk = bed(SRC / "fs-689356_1661766.mp3", 64.0, d["3E_to_3F"], END + 0.35, fi=DIS, fo=0.01, hp=90, w=0.8)
room += dk * db(-23)
kt3 = bed(SRC / "fs-627045_5843132.mp3", 104.0, d["3E_to_3F"], END + 0.35, fi=DIS, fo=0.01, hp=200, lp=7000, w=0.3)
room += (kt3 * np.array([db(-5), 1.0], np.float32)) * db(-31)

# ================================================================ FOLEY and the friends (background, words not clear)
fx = np.zeros((N, 2), np.float32)
# 3A, S3-02: her hands set the steel thali on the desk (right of centre), her bangles, her bare steps going away
B["plate"] = 5.78
pl = clip(SRC / "fs-382643_4297074.mp3", 10.55, 11.10, lp=6500, fo=0.25)
place(fx, space(pl, IR_ROOM, -16, 0.18), B["plate"], -17)
BANG = SRC2 / "fs-175435_3263046.mp3"
place(fx, space(clip(BANG, 8.62, 8.98, lp=6000, fo=0.15), IR_ROOM, -18, 0.25), 5.62, -25)
place(fx, space(clip(BANG, 20.80, 21.25, lp=5000, fo=0.2), IR_ROOM, -18, 0.40), 6.20, -27)
STEP = SRC2 / "fs-575517_9771749.mp3"
B["her_steps_away"] = [6.55, 7.05, 7.55]
for k_, (at, s) in enumerate(zip(B["her_steps_away"], [8.07, 7.59, 7.00])):
    place(fx, space(clip(STEP, s, s + 0.30, lp=3400, fo=0.1), IR_ROOM, -15, [0.45, 0.55, 0.62][k_]), at,
          [-21, -23, -26][k_])
# 3B, S3-04: his thumb on the screen stops it (one small tap, right as the voice cuts)
B["tap"] = MSG_STOP
tp = clip(SRC / "fs-332713_2884593.mp3", 0.0, 0.10, lp=7000, hp=400, fi=0.001, fo=0.04)
place(fx, space(tp, IR_ROOM, -22, -0.03), MSG_STOP - 0.004, -26)
# S3-05: the phone slides down onto the floor tiles, screen down (soft), his head back against the mattress (cloth)
B["phone_on_tiles"] = 15.85   # v2: the knock, the S3-05 cut is fully in on it
ph = clip(SRC / "fs-791870_15708273.mp3", 0.16, 0.62, lp=4500, fo=0.2)
place(fx, space(ph, IR_ROOM, -16, -0.10), B["phone_on_tiles"], -21)
CLOTH = SRC2 / "fs-481075_6652872.mp3"
B["head_back"] = 16.20
place(fx, space(clip(CLOTH, 0.20, 0.95, lp=5000, fi=0.05, fo=0.2), IR_ROOM, -22, 0.0), B["head_back"], -25)
# 3C, S3-06: a scooter passes on the road (left to right, far side), no footsteps for him
B["scooter_3C"] = 14.45 + SH
sc = load(SRC / "fs-450702_612689.mp3", start=21.0, dur=2.6, mono=True)
sc = fade(filt(sc, "highpass", 80), 0.4, 0.8)
sc = sc * (SPEECH_RMS / active_rms(sc))
pn = np.linspace(-0.6, 0.5, len(sc))
place(fx, (pan(sc, 0) * 0 + np.stack([sc * np.cos((pn + 1) * np.pi / 4), sc * np.sin((pn + 1) * np.pi / 4)], 1)),
      B["scooter_3C"], -24)
# S3-07: his fingers close round the glass. The glass slide (17.30 + SH) is DROPPED (orchestrator 2026-11-17, v5): in the
# redrawn S3-07 the glass is already in A's hand, nothing slides. GLASS_SLIDE = True rebuilds the v4 mix.
GLASS_SLIDE = False
if GLASS_SLIDE:
    B["glass_slide"] = 17.30 + SH
    gs = clip(SRC / "fs-581138_4891278.mp3", 2.60, 3.40, lp=6000, fi=0.03, fo=0.2)
    gpan = np.linspace(0.3, -0.1, len(gs))
    place(fx, np.stack([gs * np.cos((gpan + 1) * np.pi / 4), gs * np.sin((gpan + 1) * np.pi / 4)], 1), B["glass_slide"], -22)
B["fingers_close"] = 22.00 + SH
gl = clip(SRC / "fs-497946_10783560.mp3", 4.36, 4.60, lp=5000, fo=0.12)
place(fx, space(gl, IR_OUT, -18, -0.15), B["fingers_close"], -33)
# 3F: one scooter passing with its light on the road (picture left to right, small)
B["scooter_3F"] = 37.40 + SH
sc2 = load(SRC / "fs-828204_9616576.mp3", start=0.0, dur=4.2, mono=True)
sc2 = fade(filt(sc2, "highpass", 90), 0.5, 1.0)
sc2 = sc2 * (SPEECH_RMS / active_rms(sc2))
pn2 = np.linspace(-0.5, 0.5, len(sc2))
place(fx, np.stack([sc2 * np.cos((pn2 + 1) * np.pi / 4), sc2 * np.sin((pn2 + 1) * np.pi / 4)], 1), B["scooter_3F"], -27)
# 3E, S3-11: the blanket's cloth tightening in his hand
B["blanket"] = 34.25 + SH
place(fx, space(clip(CLOTH, 2.05, 2.85, lp=4500, fi=0.08, fo=0.25), IR_ROOM, -22, 0.05), B["blanket"], -24)

# the friends: one background take (FRIEND_B tells, FRIEND_A laughs), far and dark so the words are not clear
MUR = HERE / "takes" / "murmur-1.mp3"


def murmur(a, b, lp, gain, p, at, fi=0.3, fo=0.5):
    x = clip(MUR, a, b, lp=lp, hp=200, fi=fi, fo=fo)
    place(fx, space(x, IR_OUT, -9, p), at, gain)


B["friends_3C"] = 14.30 + SH       # S3-06 wide: B's story and A's laugh across the road, picture right
murmur(0.04, 2.30, 1700, -29, 0.30, 14.30 + SH)
murmur(6.00, 7.20, 2000, -28, 0.20, 16.10 + SH, fi=0.05, fo=0.4)
B["laugh_burst_3D"] = 25.87 + SH        # 4 frames before the smile's picture (S3-08b at 26.0)
murmur(9.90, 12.25, 2600, -23, 0.35, B["laugh_burst_3D"] - 2.35)   # B at picture right telling it
murmur(12.25, 14.10, 3000, -21, 0.0, B["laugh_burst_3D"], fi=0.02, fo=0.9)  # A in the middle laughing
B["friends_3F"] = 36.40 + SH       # S3-12 wide at dusk: B talking about the match, far, picture right
murmur(14.49, 18.00, 2200, -27, 0.30, 36.40 + SH, fi=0.6, fo=0.8)

# ================================================================ BUS (Scene 1's chain and master gain)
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

# ================================================================ FLASHBACK (v1c only; removed by Sourabh 2026-11-17)
FLASHBACK = False                   # True rebuilds the v1c mix (S3-FINAL-v1c.wav); the scene is 40.0 s without it
# At FB_AT the scene cuts hard to the breakup night for FB_LEN s (picture: S1-04en 0.8 s, S1-05ta 0.7 s). The sound
# is that moment as it sounded then: her line "Ab mann badal gaya" from Scene 1's approved voice-direction stems
# (stems-S1-FINAL-space: voice + the loud lane rain, pre-master, so Scene 1's master gain and limiter here give
# Scene 1's loudness), cut hard in and out with the picture (FB_XF equal-power edges, no clicks). Everything after
# FB_AT moves FB_LEN later; the quiet room and the soft window rain resume where they were.
FB_AT, FB_LEN, FB_XF = 30.0, 1.5, 0.012
FB_SRC = 13.08                      # Scene 1 time at the cut in: her voice starts 13.22, ends 14.445 (S1 timing.json)
S1ST = AU / "S1" / "stems-S1-FINAL-space"


def fb_shift(x):
    return x if x < FB_AT else round(x + FB_LEN, 3)


def splice(x, ins):
    """x with ins (FB_LEN s, plus FB_XF/2 handles each side) inserted at FB_AT, equal-power edges."""
    i0, L, h = int(round(FB_AT * SR)), int(round(FB_LEN * SR)), int(round(FB_XF / 2 * SR))
    ins = np.pad(ins, ((0, max(0, L + 2 * h - len(ins))), (0, 0)))
    out = np.zeros((len(x) + L, 2), np.float32)
    out[:i0] = x[:i0]
    out[i0 + L:] = x[i0:]
    up = np.sin(np.linspace(0, np.pi / 2, 2 * h)) ** 2
    seg = ins[h: h + L].copy()
    out[i0:i0 + L] = seg
    # edge in: x continues h past FB_AT fading out, ins starts h before FB_AT fading in
    out[i0 - h:i0 + h] = x[i0 - h:i0 + h] * (1 - up)[:, None] + ins[:2 * h] * up[:, None]
    # edge out: ins runs h past the end fading out, x (resumed) fades in from h before
    out[i0 + L - h:i0 + L + h] = ins[L:L + 2 * h] * (1 - up)[:, None] + x[i0 - h:i0 + h] * up[:, None]
    return out


_h = FB_XF / 2
fb_voice = load(S1ST / "voice.wav", start=FB_SRC - _h, dur=FB_LEN + FB_XF)
fb_rain = load(S1ST / "rain.wav", start=FB_SRC - _h, dur=FB_LEN + FB_XF)
END_FB = END
if FLASHBACK:
    voice = splice(voice, fb_voice)
    room = splice(room, fb_rain)
    fx = splice(fx, np.zeros_like(fb_rain))
    END_FB = END + FB_LEN
mix = voice + room + fx
fi_n, fo_n = int(0.30 * SR), int(0.05 * SR)
mix[:fi_n] *= (np.sin(np.linspace(0, np.pi / 2, fi_n)) ** 2)[:, None]   # alone, the file eases in (the join has its dissolve)
mix[-fo_n:] *= np.linspace(1, 0, fo_n)[:, None]
sd = HERE / "stems"
for name, x in [("voice", voice), ("room", room), ("fx", fx)]:
    write(sd / f"{name}.wav", x)
pre = HERE / "_premix.wav"
write(pre, mix)
out = HERE / "S3-FINAL.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)

# the join: Scene 2's final (no rain) into Scene 3 through the 0.7 s dissolve (equal power, centred on the cut)
s2 = load(AU / "S2" / "S2-FINAL-norain.wav")
s3 = load(out)
h = int(DIS / 2 * SR)
tail = s2[-(6 * SR):].copy()
tail[-h:] *= (np.cos(np.linspace(0, np.pi / 2, h)) ** 2)[:, None]  # Scene 2's last 0.35 s dissolves out
ov = int(0.15 * SR)                                                  # and overlaps Scene 3's eased-in head a little
j = np.concatenate([tail, np.zeros((len(s3) - ov, 2), np.float32)])
j[len(tail) - ov:] += s3
write(HERE / "_join.wav", j)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "_join.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                str(HERE / "S2S3-join.mp3")], check=True)
(HERE / "_join.wav").unlink()

timing = {
    "scene": "Thoda Waqt S3", "total": END, "sample_rate": SR, "master_gain_db": MASTER_DB, "music": "none (no-music master)",
    "clock": f"seconds from the S3-01 start = the centre of the 0.7 s dissolve from S2-16c (v2: {END} s, 3B option A)",
    "lines": line_info,
    "beats": {**B, "her_line": L["01-mummy"]["voice_on"], "his_line": L["02-him"]["voice_on"],
              "msg_playing": [L["03-girl-msg"]["voice_on"], MSG_STOP], "msg_stop_tap": MSG_STOP,
              "a_line": [L["04-frienda"]["voice_on"], L["04-frienda"]["end"]],
              "his_look_up_pause": [L["04-frienda"]["end"], B["fingers_close"]],
              "memory_line": [L["05-girl-memory"]["voice_on"], L["05-girl-memory"]["end"]],
              "cooker_whistle_far": 0.05, "rain_starts": DISSOLVES["3D_to_3E"],
              "rain_stops": DISSOLVES["3E_to_3F"], "scene_end": END},
    "dissolves": {k: [round(v - DIS / 2, 3), round(v + DIS / 2, 3)] for k, v in DISSOLVES.items()},
    "cuts": [{"id": c, "start": s} for c, s in CUTS],
    "note": "Picture follows this. Shot times are the konte's, unchanged. 3F is dry (Sourabh 2026-11-17).",
}
if FLASHBACK:
    # the flashback: every time after FB_AT moves FB_LEN later; its own cuts and the line inside it
    for d in timing["lines"]:
        if d["id"] == "05-girl-memory":
            d.update(text="(FLASHBACK, Scene 1's night: her line with Scene 1's lane rain) Ab mann badal gaya.",
                     file="../S1/stems-S1-FINAL-space (voice + rain, 13.08 to 14.58)",
                     voice_on=round(FB_AT + 13.22 - FB_SRC, 3), end=round(FB_AT + 14.445 - FB_SRC, 3))
        else:
            d["voice_on"], d["end"] = fb_shift(d["voice_on"]), fb_shift(d["end"])
    bt = timing["beats"]
    for k, v in bt.items():
        if k == "memory_line":
            continue
        bt[k] = [fb_shift(x) for x in v] if isinstance(v, list) else fb_shift(v)
    bt["memory_line"] = [round(FB_AT + 13.22 - FB_SRC, 3), round(FB_AT + 14.445 - FB_SRC, 3)]
    bt["flashback"] = [FB_AT, FB_AT + FB_LEN]
    bt["scene_end"] = END_FB
    timing["dissolves"] = {k: [fb_shift(a), fb_shift(b)] for k, (a, b) in timing["dissolves"].items()}
    timing["total"] = END_FB
    timing["clock"] = timing["clock"].replace("40.0 s", f"{END_FB} s with the {FB_LEN} s flashback")
    timing["cuts"] = [c for c in timing["cuts"] if c["start"] < FB_AT] + [
        {"id": "FB-S1-04en", "start": FB_AT}, {"id": "FB-S1-05ta", "start": FB_AT + 0.8}, {"id": "S3-10", "start": FB_AT + FB_LEN},
        {"id": "S3-11", "start": 34.0 + FB_LEN}, {"id": "S3-12", "start": 36.0 + FB_LEN}]
    timing["note"] = ("Picture follows this. Shot times are the konte's, plus the 1.5 s flashback at 30.0 (Sourabh "
                      "2026-11-17): S3-09 28.5 to 30.0, flashback 30.0 to 31.5, S3-10 31.5; later times +1.5. 3F is dry.")
else:   # v1d: no memory line at all
    timing["lines"] = [d for d in timing["lines"] if d["id"] != "05-girl-memory"]
    timing["beats"].pop("memory_line", None)
    timing["note"] = ("Picture follows this. v2 (Sourabh 2026-11-17): 3B is option A (board/S3B-OPTIONS.md): S3-03 8.0, "
                      "S3-03c 10.0, S3-04 14.0, S3-05 15.8, her message stopped inside 'thi' at 12.4; every time "
                      "after 3B is 5.6 s later (scene 45.6 s). No memory line in 3E. 3F is dry.")
(HERE / "timing.json").write_text(json.dumps(timing, indent=1))
print(json.dumps({k: (v["voice_on"], v["end"]) for k, v in L.items()}))
