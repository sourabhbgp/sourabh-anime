"""Thoda Waqt, Scenes 6 + 7 (homecoming after the rain, the kitchen ending): the complete audio WITH the music
(Simple Duet continuing from Scene 5 into its ending), about 21 s. No narrator: the film ends on the picture.

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S6-S7/mix_s67.py
Out:  S6S7-FINAL-music.wav/.mp3, stems/ (voice, bed, fx, s5tail, music: pre-master), S5S6-join.mp3 (Scene 5's last 4 s
      into this), timing.json (the one clock, with word and laugh times for the lip sync).
Plan: board/S6-S7-PLAN.md "The beats and cuts", "The last 3 s", "Joins", "Sound"; DETAILS.md "Scenes 6 and 7";
      brief ANIM-BRIEF-S6-S7.md step 1. Sheet: SOUND.md. Sources: CREDITS.md. Takes: takes/README.md.

Clock: t = 0 is the centre of the Scene 5 > S6-01 dissolve (= S5 t 12.0). The file covers t -0.35 to END (file time =
t + 0.35). END = the music's final cadence + 1.8 s (the plan ties the end to the cadence): the one music edit (below)
puts the cadence at 19.19, so the wide lands at 19.19 and the cut at 20.99 (plan: 19.0 / 20.8, +0.19 s).
Join in: the reel joiner plays Scene 5's file to its t 11.65 (its file time 12.0 = this file's start) and crossfades
0.2 s equal-gain into this file; this file's first 0.7 s carry Scene 5's own stems (pre-master, sample-exact), so the
signal under that crossfade is identical. The music is the same source position at the same gain (no jump).
Out: the film ends here: a 6-frame fade ending on the last sample, the chord still ringing.
Levels: every source levelled to speech loudness (SPEECH_LUFS) first, so a gain reads as dB vs speech; Scene 1's master
gain and limiter (as Scenes 3 to 5), so speech is level across the joins.
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
AU = HERE.parent
TK = HERE / "takes"
SRC = HERE / "sfx" / "src"
SRC1 = AU / "S1" / "sfx" / "src"
SRC2 = AU / "S2" / "sfx" / "src"
SRC3 = AU / "S3" / "sfx" / "src"
SRC5 = AU / "S5" / "sfx" / "src"
TRACK = AU / "music-cands-film" / "p2-simple-duet.mp3"
SR = 48000
SPEECH_LUFS = -18.0
MASTER_DB = json.loads((AU / "S1" / "timing.json").read_text())["master_gain_db"]  # 11.42, as Scenes 3 to 5
FPS = 30

# ================================================================ the music edit (decides the end)
# Scene 5 hands over source = t + 152.82 (its timing.json join_out). Simple Duet's lift sub-phrase ends in a dip at
# about source 154.0 to 154.5; the same material repeats 14.40 s later (chroma match best at lag 14.40 (0.72), beat
# grid: 154.11 + 14.40 = 168.51 is a beat; levels in the dip -22.4 / -22.9 dB). ONE forward edit there, during the
# walk (no line), a 0.40 s equal-power crossfade centred on source 154.40, puts the ending's last cadence (the drop
# into the final soft chord, onset at source 186.41) at t 19.19.
SRC_AT_0 = 152.82
EDIT_SRC, LAG, EDIT_XF = 154.40, 14.40, 0.40
EDIT_T = EDIT_SRC - SRC_AT_0                       # 1.58
CADENCE_SRC = 186.41
WIDE = round(CADENCE_SRC - SRC_AT_0 - LAG, 2)      # 19.19
END = round(WIDE + 1.80, 2)                        # 20.99

T0, T1 = -0.35, END
N = int(round((T1 - T0) * SR))
t = T0 + np.arange(N) / SR
DIS, SOFT = 0.7, 8 / FPS

# ================================================================ THE CLOCK (S6-S7-PLAN "The beats and cuts")
CUTS = [("S6-01", "C10 (S1-07t's high wide)", 0.0, "dissolve 0.7"), ("S6-02", "D1 threshold insert", 2.5, "soft cut 6 frames"),
        ("S6-03", "H1 hall", 4.0, "soft cut 8 frames"), ("S6-04", "H2 MCU", 6.6, "soft cut 8 frames"),
        ("S7-01", "K1 kitchen", 9.2, "soft cut 8 frames"), ("S7-02", "K2 two-shot", 12.6, "soft cut 8 frames"),
        ("S7-03", "K1 then X (the house from across the lane)", 14.4, "soft cut 8 frames")]
BEAT = {
    # S6-01: two light flip-flop taps on the wet road, the step across the kneel-spot puddle, the gate
    "flipflop_tap_1": 0.55, "flipflop_tap_2": 1.05, "puddle_step": 1.50, "gate_latch": 1.95,
    "gate_hinge": [2.00, 2.45], "steps_through_gate": 2.20,
    # S6-02: the right flip-flop lands kicked off (3 frames before the cut), bare right foot on the threshold, the left
    # flip-flop slips off onto the mat, the bare left foot steps in
    "flipflop_kicked_off": 2.40, "bare_step_threshold": 2.68, "left_flipflop_off": 3.15, "bare_step_in": 3.55,
    # S6-03: his bare step into the hall (lands on the cut), the far kitchen from 3.9, his call 4.4
    "bare_step_hall": 4.05, "kitchen_far_in": 3.9,
    # S6-04: her line, the far ladle tap in its gap, the smile swap inside a blink, his turn and two bare steps
    "ladle_tap_far": 6.88, "smile_swap_blink": 7.3, "turn_starts": 8.4, "bare_steps_out": [8.62, 8.98],
    # S7-01: the ladle on the kadhai at the cut, his palms, the reach for the bite, the ladle tap on his hand
    "ladle_tap_close": 9.24, "palms_up": 9.3, "reach_for_bite": 10.4, "ladle_on_hand": 10.9, "bite_to_mouth": 11.7,
    # S7-02 / S7-03: the laugh, her hand to him (the 13.9 swap), her head onto his shoulder
    # v2 (Sourabh 2026-11-17): the laugh once each, short (his 12.3 to 14.3, hers 12.75 to 15.2); S7-02 12.6 to 14.4;
    # the slow pull back 14.4 to the wide, the house (their voices, the kitchen) fading with it, the lane and the
    # music's ending closing the film
    "laugh_burst": 12.3, "her_laugh_catches": 12.75, "laugh_pulse_swap": 13.6, "head_to_shoulder": 14.75,
    "pull_back": [14.4, WIDE], "house_fades": [14.4, WIDE], "wide": WIDE, "eave_drip": round(WIDE + 0.6, 2),
    "end": END,
    "music_edit": round(EDIT_T, 2),
}


# ================================================================ helpers (Scene 5's)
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


IR_LANE = make_ir(0.30, 61, 4200, ((0.014, 0.35), (0.037, 0.2)))          # the lane: house fronts, a wall
IR_HALL = make_ir(0.55, 62, 4500, ((0.008, 0.45), (0.017, 0.3), (0.029, 0.2)))   # the hall: tile, bare walls
IR_KITCHEN = make_ir(0.45, 63, 5200, ((0.007, 0.45), (0.012, 0.35), (0.021, 0.25)))  # the tiled kitchen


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
    """slow random gain drift: a bed never stands still."""
    rng = np.random.default_rng(seed)
    kt = np.arange(T0 - period, T1 + period, period / 3)
    return db(np.interp(t, kt, rng.uniform(-depth_db, depth_db, len(kt)))).astype(np.float32)


def stretch(path, start, a, b, hp=None, lp=None, w=1.0, pre=0.4, level=True):
    """One unlooped stretch of a recording, file time `start` at scene time a, laid from a - pre to b + pre, levelled
    to speech."""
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


def tilt(x, sides):
    return (x.T * np.asarray(sides, np.float32)[:, None]).T if x.ndim == 2 else x


# ================================================================ 0. Scene 5's tail (sample-exact, pre-master)
# Scene 5's file = S5 t -0.35 to 12.35; its file time 12.0 is this t = -0.35. Its stems run to this t = 0.35.
S5ST = AU / "S5" / "stems"
s5 = {k: load(S5ST / f"{k}.wav", start=12.0, dur=0.70) for k in ["voice", "bed", "fx", "s4tail", "music"]}
n5 = min(len(v) for v in s5.values())


def s5_lay(x):
    out = np.zeros((N, 2), np.float32)
    out[:n5] = x[:n5]
    return out


s5 = {k: s5_lay(v) for k, v in s5.items()}
# the stall (street, kettle, its drips and birds) hands over to the lane under the dissolve: identical to -0.15 (the
# join's crossfade), gone by 0.35; B's laugh tail in Scene 5's voice stem fades out by 0.35 (its file end)
s5tail = (s5["bed"] + s5["fx"] + s5["s4tail"]).T * (1 - qs(-0.15, 0.35))
s5tail = s5tail.T + (s5["voice"].T * (1 - qs(0.05, 0.35))).T

# ================================================================ 1. the lane, the hall, the kitchen (beds)
# where the listener is: outside (S6-01, to 2.5), at the door (S6-02, to 4.0), the hall (S6-03/04, to 9.2), the kitchen
# (S7-01 to S7-03, K1/K2), then the slow pull back (14.4 to the wide): the house fades away, the lane comes up
OUT_W = 1 - qs(2.5 - SOFT / 2, 2.5 + SOFT / 2) * 0.55 - qs(4.0 - SOFT / 2, 4.0 + SOFT / 2) * 0.3   # outside heard
KITCHEN = qs(9.2 - SOFT / 2, 9.2 + SOFT / 2)              # 0 = the kitchen is a room away, 1 = we are in it
# v2 (Sourabh): as the camera pulls back the house gets gradually quieter (their voices, the kitchen), as if we move
# away: level by AWAY_DB, the top end closing (L) as the distance grows; the outside (drips, wet leaves, a few birds
# settling, the far city) comes up under the music's ending
AWAY_DB = [(T0, 0.0), (14.4, 0.0), (15.4, -3.0), (16.4, -7.0), (17.4, -12.0), (18.4, -19.0), (WIDE, -28.0),
           (END, -40.0)]
AWAY = env(AWAY_DB)
L = qs(14.4, 18.0)                                        # 0 = full range, 1 = only the low-passed far sound
OUTSIDE_UP = qs(15.0, 18.0)                               # the lane comes up with the pull back

# drips from the eaves and the gate bars after the rain (the roof drips of Scene 2, file 2 s on: unlooped), centre-wide
drips = stretch(SRC2 / "fs-637774_612689.mp3", 2.0, T0, T1, hp=500, w=0.8)
drips_lp = filt(drips, "lowpass", 4500)
drips_out = (drips.T * (qs(-0.15, 0.12) * env([(T0, -27), (2.3, -27), (2.6, -30), (T1, -30)]))).T
inside = np.clip(1 - OUT_W, 0, 1)
d_mix = (drips_out.T * (1 - inside)).T + (filt(drips_out, "lowpass", 4500).T * inside * db(-5)).T
# in the kitchen the lane is behind the open front window (faint), back up with the pull back
d_mix = (d_mix.T * (((1 - KITCHEN) + KITCHEN * db(-6)) * (1 - OUTSIDE_UP))).T + \
        (drips_out.T * (OUTSIDE_UP * env([(T0, 0), (17.6, 0), (WIDE, 1.5), (T1, 1.5)]))).T
d_mix = (d_mix.T * drift(71, 1.2, 3.0)).T
# drips onto wet wood/leaves (Scene 5's after-rain layer), only outside, a little to the left (the tree by the gate)
wood = stretch(SRC5 / "fs-452296_612689.mp3", 40.0, T0, T1, hp=400, w=0.6)
wood = tilt(wood, [1.0, db(-4)])
wood = (wood.T * (qs(-0.15, 0.25) * env([(T0, -31), (T1, -31)]) * (1 - qs(2.3, 3.4)))).T
wood_end = stretch(SRC5 / "fs-452296_612689.mp3", 60.0, 16.0, T1, hp=400, w=0.6)
wood_end = (wood_end.T * (qs(15.6, 18.0) * env([(T0, -33), (T1, -33)]))).T
# birds settling for the night: mynas and sparrows, far and thinning, only in the lane (gone by the door insert)
birds = stretch(SRC5 / "fs-752071_71257.mp3", 26.0, T0, 4.0, hp=1600, lp=7000, w=0.6)
birds = (birds.T * (qs(-0.15, 0.3) * env([(T0, -33), (0.8, -33), (2.3, -36), (2.9, -42), (3.6, -60), (4.0, -80)]))).T
# v2 (Sourabh: "leaving the outside (drips, birds)"): a few birds settling, far, as the lane comes back (file 8 s on,
# a different stretch from the walk's), never on the chord's onset as a specific: a bed only
birds_end = stretch(SRC5 / "fs-752071_71257.mp3", 8.0, 14.6, T1, hp=1800, lp=6500, w=0.6)
birds_end = (birds_end.T * (qs(15.6, 18.2) * env([(T0, -40), (18.2, -38), (T1, -37)]) * drift(74, 1.5, 2.0))).T
# the far city at night beyond the lane (Scene 3's dusk street, low-passed far), wash only
city = stretch(SRC3 / "fs-689356_1661766.mp3", 92.0, T0, T1, hp=80, lp=1800, w=0.7)
city = (city.T * (qs(-0.15, 0.3) * env([(T0, -38), (2.3, -38), (2.8, -42), (9.0, -44), (9.4, -48), (15.0, -48),
                                         (18.0, -41), (T1, -41)]) * drift(72, 1.5, 4.0))).T
# the kitchen: aloo frying in the kadhai on a low flame, with the kitchen's own room in it (file 27 s on: sizzle, no
# words); far (a room away, picture right, behind the camera) from 3.9; close from the S7-01 cut; through the window
# at the end
kit = stretch(SRC / "fs-862622_15636277.mp3", 27.0, 3.6, T1, hp=150, lp=9000, w=0.5)
kit_far = filt(kit, "lowpass", 2400)
kit_far = tilt(kit_far, [db(-4), 1.0])
kit_close = tilt(kit, [db(-2.5), 1.0])                 # the stove is at picture right of centre in K1
kit_win = filt(kit, "lowpass", 3000)
KIT_ENV = [(T0, -80), (3.6, -60), (3.9, -38), (4.4, -40), (6.2, -42), (8.4, -38), (9.2, -36)]
kit_bed = (kit_far.T * (env(KIT_ENV) * (1 - KITCHEN))).T
KITC_ENV = [(T0, -80), (9.0, -27), (9.35, -29), (10.35, -27), (10.95, -29), (12.0, -29), (12.25, -31), (14.0, -31), (14.6, -27), (T1, -27)]
kit_in = (kit_close.T * (1 - L)).T + (kit_win.T * L).T          # v2: the kitchen fades away with the pull back
kit_bed += (kit_in.T * (env(KITC_ENV) * KITCHEN * AWAY)).T
kit_bed = (kit_bed.T * drift(73, 1.0, 2.5)).T
bed = d_mix + wood + wood_end + birds + birds_end + city + kit_bed

# ================================================================ 2. foley (every visible cause, CREDITS.md)
fx = np.zeros((N, 2), np.float32)
REF = to_speech(filt(load(TK / "call-3.mp3", 0.0, 1.75, mono=True), "highpass", 80))
SPEECH_RMS = active_rms(REF)


def lvl(x):
    return x * (SPEECH_RMS / active_rms(x))


FLIP = SRC / "fs-452865_9101469.mp3"
# two light flip-flop taps on the wet road (far: he is small in the high wide), walking left
for at, src_t, g, p in [(BEAT["flipflop_tap_1"], 1.60, -31, 0.05), (BEAT["flipflop_tap_2"], 2.22, -31, -0.05)]:
    x = lvl(clip(FLIP, src_t, src_t + 0.28, lp=3500, hp=150, fo=0.12))
    place(fx, space(x, IR_LANE, -10, p), at - onset(x), g)
# his step across the kneel-spot puddle: one small wet slap (Scene 1's puddle step, smaller)
pud = lvl(clip(SRC1 / "fs-207139_2568776.mp3", 0.96, 1.60, lp=4000, hp=200, fo=0.25))
place(fx, space(pud, IR_LANE, -10, -0.12), BEAT["puddle_step"] - onset(pud), -29)
# the gate: the iron latch lifting, then a short hinge squeal as the leaf swings in (no bell: the file's 2.0 s ring cut)
latch = lvl(clip(SRC / "fs-274767_389377.mp3", 1.04, 1.40, lp=6000, hp=300, fo=0.1))
place(fx, space(latch, IR_LANE, -9, -0.25), BEAT["gate_latch"] - onset(latch), -24)
hinge = lvl(clip(SRC / "fs-682776_14662423.mp3", 0.55, 1.45, lp=5000, hp=400, fi=0.06, fo=0.3))
place(fx, space(hinge, IR_LANE, -10, -0.30), BEAT["gate_hinge"][0], -29)
# S6-02, the lens 25 cm off the floor: the kicked-off flip-flop landing on the mat (heard 3 frames before we see it
# lying), the bare foot on the stone threshold, the left flip-flop slipping off, the bare foot stepping in
x = lvl(clip(FLIP, 2.76, 3.05, lp=7000, hp=120, fo=0.1))
place(fx, space(x, IR_HALL, -16, 0.10), BEAT["flipflop_kicked_off"] - onset(x), -22)
STEP = SRC2 / "fs-575517_9771749.mp3"
for at, src_t, g, p in [(BEAT["bare_step_threshold"], 2.06, -23, 0.05), (BEAT["bare_step_in"], 3.65, -25, 0.0)]:
    x = lvl(clip(STEP, src_t, src_t + 0.30, lp=5000, fo=0.1))
    place(fx, space(x, IR_HALL, -15, p), at - onset(x), g)
x = lvl(clip(FLIP, 1.58, 1.85, lp=6500, hp=120, fo=0.1))
place(fx, space(x, IR_HALL, -16, -0.10), BEAT["left_flipflop_off"] - onset(x), -25)
# S6-03: his bare step into the hall (the hall's tile), then nothing under his call
x = lvl(clip(STEP, 3.65, 3.95, lp=4500, fo=0.1))
place(fx, space(x, IR_HALL, -10, -0.30), BEAT["bare_step_hall"] - onset(x), -28)
# S6-04: the far ladle tap on the kadhai in the gap of her line (between "Yahan hoon," and "pehle"), a room away
LADLE = SRC / "fs-719240_15107322.mp3"
x = lvl(clip(LADLE, 6.76, 7.10, lp=3000, hp=400, fo=0.15))
place(fx, space(x, IR_KITCHEN, -6, 0.50, dry_db=-3), BEAT["ladle_tap_far"] - onset(x), -27)
# his turn and two bare steps toward the camera, passing it at picture right (the second one closer, panned right)
for at, src_t, g, p in [(BEAT["bare_steps_out"][0], 2.06, -27, 0.10), (BEAT["bare_steps_out"][1], 3.65, -24, 0.45)]:
    x = lvl(clip(STEP, src_t, src_t + 0.30, lp=4500, fo=0.1))
    place(fx, space(x, IR_HALL, -13, p), at - onset(x), g)
# S7-01: the ladle on the kadhai right at the cut (the kitchen jumps from far to close), before "Dho liye"
x = lvl(clip(LADLE, 10.10, 10.45, lp=8000, hp=300, fo=0.15))
place(fx, space(x, IR_KITCHEN, -16, 0.35), BEAT["ladle_tap_close"] - onset(x), -26)
# the ladle's flat on the back of his hand: a soft pat (skin), a tiny steel tick, her bangles moving with the swat
pat = lvl(clip(SRC / "fs-802602_3501916.mp3", 1.52, 1.80, lp=6000, hp=120, fo=0.1))
place(fx, space(pat, IR_KITCHEN, -16, 0.0), BEAT["ladle_on_hand"] - onset(pat), -21)
x = lvl(clip(LADLE, 9.00, 9.18, lp=9000, hp=1500, fo=0.08))
place(fx, space(x, IR_KITCHEN, -16, 0.05), BEAT["ladle_on_hand"] + 0.005 - onset(x), -36)
BANG = SRC2 / "fs-175435_3263046.mp3"
x = lvl(clip(BANG, 1.95, 2.35, lp=7500, fo=0.2))
place(fx, space(x, IR_KITCHEN, -15, 0.25), BEAT["ladle_on_hand"] - 0.06, -31)
# S7-02 (13.6): her hand to his: the bangles once
x = lvl(clip(BANG, 0.60, 1.00, lp=7000, fo=0.2))
place(fx, space(x, IR_KITCHEN, -15, 0.15), BEAT["laugh_pulse_swap"] - 0.05, -33)
# S7-03: her head onto his shoulder: cotton against denim, a bangle
CLOTH = SRC2 / "fs-481075_6652872.mp3"
x = lvl(clip(CLOTH, 2.90, 3.60, lp=5000, fi=0.08, fo=0.25))
place(fx, space(x, IR_KITCHEN, -16, 0.10), BEAT["head_to_shoulder"] - 0.1, -33)
x = lvl(clip(BANG, 0.60, 0.95, lp=6000, fo=0.2))
place(fx, space(x, IR_KITCHEN, -15, 0.10), BEAT["head_to_shoulder"] + 0.05, -36)
# the last frame: one drip off the porch eave (picture left, the lamp side), 0.6 s after the wide
drip = lvl(clip(SRC1 / "fs-546279_4937681.mp3", 0.0, 0.6, lp=6000, hp=600, fi=0.002, fo=0.15))
place(fx, space(drip, IR_LANE, -8, -0.45), BEAT["eave_drip"] - onset(drip), -27)

# ================================================================ 3. the voices (placed by shot, side and distance)
voice = np.zeros((N, 2), np.float32)
lines = []
TAKES = json.loads((TK / "takes.json").read_text())


def put_line(lid, who, take, a, b, at, sp_fn, gain, text, note):
    x = clip(TK / take, a, b, hp=85, fi=0.008, fo=0.08)
    x = to_speech(x)
    on = onset(x)
    place(voice, sp_fn(x), at - on, gain)
    start = at - on - a                                      # scene time of the take's file time 0
    words = [[round(w0 + start, 2), round(w1 + start, 2)] for w0, w1 in TAKES[take].get("words", [])]
    lines.append({"id": lid, "speaker": who, "take": f"takes/{take} {a:.2f}-{b:.2f}", "text": text,
                  "voice_on": at, "end": round(at - on + (b - a), 2), "words": words, "level_db": gain, "how": note})


# S6-03: his call into the house (H1: he faces the camera, the kitchen is behind it): close, a little hall
put_line("01-him-call", "BETA", "call-3.mp3", 0.0, 1.78, 4.40,
         lambda x: space(x, IR_HALL, -14.0, -0.12, dry_db=0.0), 0.0, "Mummy! Kahan ho?",
         "close, the hall's small reverb, pan -0.12")
# S6-04: her answer off screen from the kitchen (a room away, picture right, behind the camera): down, duller, wetter
put_line("02-her-haath", "MUMMY", "haath-1.mp3", 0.0, 2.10, 6.30,
         lambda x: space(filt(x, "lowpass", 5200), IR_KITCHEN, -7.0, 0.45, dry_db=-1.5, wet_pan=0.25), -5.0,
         "Yahan hoon, pehle haath dho le.", "off screen, just through the kitchen arch behind the camera: -5, low-passed 5.2 kHz, kitchen wet, pan +0.45")
# S7-01 (K1): him at picture left on the counter, her at the stove at picture right
put_line("03-him-dho", "BETA", "dho-1.mp3", 0.0, 1.00, 9.40,
         lambda x: space(x, IR_KITCHEN, -16.0, -0.28), 0.0, "Dho liye!", "close, kitchen slap, pan -0.28")
# v2 (Sourabh: SOFT, gentle, playful, a smile in the voice, not loud; must read "chal", not "jal"): take chalsoft2-1
# ("[softly, smiling] chal, hat"), the pause between the words tightened from 0.30 to 0.15 s (silence removed only),
# levelled to speech then -3.5 dB (the quietest line; the music makes room for it); Whisper reads "chal" + "haat" on the take
import os as _os, json as _json
_CHAL = _json.loads(_os.environ["CHAL"]) if _os.environ.get("CHAL") else _json.loads((HERE / "CHAL-FINAL.json").read_text())  # v3 final (Sourabh 2026-11-17: Option A); CHAL env overrides
if _CHAL:  # Sourabh 2026-11-17 evening: back to the first take's feel ("[fondly, pretending to be stern]"), quick, NO gap between the words
    CH = TK / _CHAL["take"]
    _parts = [clip(CH, a, b, hp=85, fi=0.008, fo=0.02) for a, b in _CHAL["segs"]]
    ch = to_speech(np.concatenate(_parts).astype(np.float32))
    CH_GAIN = _CHAL.get("gain", -1.0)
else:
    CH = TK / "chalsoft2-1.mp3"
    ch1 = clip(CH, 0.84, 1.27, hp=85, fi=0.008, fo=0.03)
    ch2 = clip(CH, 1.42, 1.96, hp=85, fi=0.02, fo=0.10)
    ch = to_speech(np.r_[ch1, ch2].astype(np.float32))
    CH_GAIN = -3.5
AT_CH = 11.00
on_ch = onset(ch)
place(voice, space(ch, IR_KITCHEN, -16.0, 0.28), AT_CH - on_ch, CH_GAIN)
_c0 = AT_CH - on_ch
lines.append({"id": "04-her-chal", "speaker": "MUMMY", "take": (f"takes/{_CHAL['take']} " + " + ".join(f"{a:.2f}-{b:.2f}" for a, b in _CHAL["segs"])) if _CHAL else "takes/chalsoft2-1.mp3 0.84-1.27 + 1.42-1.96",
              "text": "Chal hat!", "voice_on": AT_CH, "end": round(_c0 + len(ch) / SR, 2),
              "words": ([[round(_c0 + a, 2), round(_c0 + b, 2)] for a, b in _CHAL["words"]] if _CHAL and "words" in _CHAL else [[round(_c0 + 0.01, 2), round(_c0 + 0.38, 2)], [round(_c0 + 0.43 + 0.08, 2), round(_c0 + 0.43 + 0.30, 2)]]),  # take-relative word times (Whisper + energy runs)
              "level_db": CH_GAIN, "how": ("v3 final: [sarcastic but fond, smiling] take, one quick phrase," if _CHAL else "soft take,") + f" close, kitchen slap, pan +0.28, {CH_GAIN} vs speech (the music dips to -24 and its 1-4 kHz band 6 dB under it)"})

# the laughs (v2, Sourabh: fewer and shorter): his open laugh once, bursting at 12.3 (9 frames before the S7-02 cut),
# about 2 s; hers once, catching it a beat later, about 2.4 s, its tail going away with the pull back. No bursts, no
# chuckles. Levelled by RMS to his call (short laugh clips have no reliable gated LUFS).
LAUGHS = [  # id, speaker, take, a, b, onset at, pan, gain, wet, fo
    ("05-him-laugh", "BETA", "hislaugh2-1.mp3", 0.00, 2.00, BEAT["laugh_burst"], -0.25, -3.0, -15.0, 0.5),
    ("06-her-laugh", "MUMMY", "herlaugh3-4.mp3", 0.00, 2.45, BEAT["her_laugh_catches"], 0.25, -4.0, -15.0, 0.6),
]
for lid, who, f, a, b, at, p, g, wet, fo in LAUGHS:
    x = clip(TK / f, a, b, hp=90, fi=0.01, fo=fo)
    x = x * (SPEECH_RMS / active_rms(x))
    on = onset(x)
    place(voice, space(x, IR_KITCHEN, wet, p), at - on, g)
    lines.append({"id": lid, "speaker": who, "take": f"takes/{f} {a:.2f}-{b:.2f}", "text": "(laugh)",
                  "voice_on": at, "end": round(at - on + (b - a), 2), "level_db": g, "pan": p})

# v2: the voices go away with the pull back (from 14.4): the top end closes, narrower, the lane's slap grows, the
# level falls by AWAY_DB (her laugh's tail is the last of the house we hear)
v_far = filt(voice, "lowpass", 3000)
m = v_far.mean(1, keepdims=True)
v_far = m + (v_far - m) * 0.4
lane_wet = np.stack([signal.fftconvolve(v_far[:, c], IR_LANE)[:N] for c in range(2)], 1).astype(np.float32) * db(-10)
v_far = v_far + lane_wet
voice = ((voice.T * (1 - L)).T + (v_far.T * L).T)
voice = (voice.T * AWAY).T

# laugh envelope for the picture (the laugh pulses), 30 fps: the voice stem's level in dB per frame, 12.0 to the end
fr = np.arange(int(12.0 * FPS), int(END * FPS))
lv = []
for k in fr:
    i = int(round((k / FPS - T0) * SR))
    seg = voice[i:i + SR // FPS].mean(1)
    lv.append(round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)), 1))

# ================================================================ 4. the music: Simple Duet, the lift into the ending
TRACK_GAIN = SPEECH_LUFS - lufs_file(TRACK)
src = load(TRACK) * db(TRACK_GAIN)
s_a = int(round((T0 + SRC_AT_0) * SR))
mA = src[s_a:s_a + N].copy()                               # source = t + 152.82 (Scene 5's continuation)
s_b = int(round((T0 + SRC_AT_0 + LAG) * SR))
mB = src[s_b:s_b + N].copy()                               # source = t + 167.22 (after the edit)
x_ = np.clip((t - (EDIT_T - EDIT_XF / 2)) / EDIT_XF, 0, 1)
music = (mA.T * np.cos(x_ * np.pi / 2)).T + (mB.T * np.sin(x_ * np.pi / 2)).T    # equal-power crossfade
# levels (dB vs speech; this is the track's full, dense passage, about 5 dB over its average): Scene 5 hands over at
# -17 (its ramp matched sample-exact under the dissolve); the walk home carries it (-15); the dip for his call starts
# on its first syllable (an 8 dB dip, hidden under the loud "Mummy!"), -23/-24 under the call and her off-screen line;
# up in his turn (-17); in the kitchen -20 under the two short lines, -17 in their gaps, -19 under the laugh at face
# size; -17 as the camera leaves through the window, -19 under the last burst so it reads; then the cadence lands on
# the wide on top (-10, the final chord -7), ringing; a 6-frame fade ends on the last frame
# (v1 had -18 / -14 / -16: her off-screen line only 3.7 dB over the music in the phone band, the kitchen lines 5 to 6)
MUSIC_ENV = [(T0, -22.0 + 5.0 * 0.75 / 1.1), (0.0, -17.0), (0.35, -17.0), (1.2, -16.0), (2.0, -15.0), (4.35, -15.0),
             (4.65, -23.0), (6.1, -23.0), (6.4, -24.0), (8.35, -24.0), (8.8, -17.0), (9.25, -17.0), (9.45, -20.0),
             (10.35, -20.0), (10.5, -17.0), (10.85, -17.0), (11.02, -24.0), (11.9, -24.0), (12.1, -18.0),
             (12.2, -18.0), (12.45, -19.0), (14.4, -19.0), (15.5, -16.0), (16.8, -13.0), (18.4, -12.0),
             (WIDE - 0.05, -10.0), (WIDE + 0.3, -7.0), (END, -7.0)]
music = (music.T * env(MUSIC_ENV)).T
# 1 to 4 kHz carve under every line and the face-size laugh (sound-mix: carve, do not duck harder)
mask = np.zeros(N, np.float32)
for a_, b_ in [(4.35, 6.05), (6.25, 8.35), (9.35, 10.4), (10.95, 12.0), (12.25, 14.9)]:
    mask = np.maximum(mask, qs(a_ - 0.3, a_) * (1 - qs(b_, b_ + 0.5)))
band = signal.sosfiltfilt(signal.butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), music, axis=0).astype(np.float32)
CARVE_DB = -3.0
music = music + (band.T * ((db(CARVE_DB) - 1) * mask)).T
# v2: her soft "Chal hat" gets 3 dB more of the band cut (6 in all) for its 0.9 s
mask_ch = qs(10.75, 10.98) * (1 - qs(11.95, 12.2))
music = music + (band.T * ((db(-3.0) - 1) * mask_ch * db(CARVE_DB))).T
# continuity with Scene 5's own music stem under the dissolve (the same source and gain): measured below
m_check = float(20 * np.log10(np.sqrt(np.mean((music[:n5] - s5["music"][:n5]) ** 2)) /
                              (np.sqrt(np.mean(s5["music"][:n5] ** 2)) + 1e-12) + 1e-12))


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
stems = dict(voice=voice, bed=bed, fx=fx, s5tail=s5tail, music=music)
mix = sum(stems.values())
nf = int(6 / FPS * SR)                                    # the 6-frame fade ending exactly on the last frame
mix[-nf:] *= (np.cos(np.linspace(0, np.pi / 2, nf)) ** 2)[:, None]
for kname, v in stems.items():
    write(HERE / "stems" / f"{kname}.wav", v)
pre = HERE / "_premix.wav"
write(pre, mix)
out = HERE / "S6S7-FINAL-music.wav"
CHAIN = (f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
         "aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af", CHAIN, "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)

# the join for listening: Scene 5's file from its t 7.65 to 11.65, then this file, 0.2 s equal-gain crossfade
s5f = load(AU / "S5" / "S5-FINAL-music.wav")
s6f = load(out)
a5 = int(round((7.65 + 0.35) * SR)); c5 = int(round((11.65 + 0.35) * SR)); xf = int(0.2 * SR)
ramp = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
head = s5f[a5:c5 + xf].copy()
head[-xf:] = head[-xf:] * (1 - ramp) + s6f[:xf] * ramp
join = np.concatenate([head, s6f[xf:]])
write(HERE / "_join.wav", join)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "_join.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                str(HERE / "S5S6-join.mp3")], check=True)
(HERE / "_join.wav").unlink()

# ================================================================ timing.json (the one clock)
T = {
    "scene": "Thoda Waqt S6 + S7 (homecoming after the rain, the kitchen ending; no narrator)",
    "clock": "t: 0 = centre of the Scene 5 > S6-01 dissolve (= S5 t 12.0); END = the music's final cadence + 1.8 s; "
             "picture 30 fps",
    "file": {"name": "S6S7-FINAL-music.wav", "starts_at_t": T0, "ends_at_t": END, "length": round(END - T0, 3),
             "file_time": "t + 0.35"},
    "sample_rate": SR, "master_gain_db": MASTER_DB, "end": END, "wide": WIDE,
    "plan_shift": "v2 (Sourabh: less laughter): S7-02 12.6 to 14.4 (was 15.2), S7-03 from 14.4, the laugh 12.3 to "
                  "about 15.2 (was 12.3 to 20.9); the wide / end stay %.2f / %.2f (the plan's 19.0 / 20.8 + 0.19: the "
                  "only clean music edit fixes the cadence), so the slow pull back runs 14.4 to %.2f (4.8 s, was "
                  "3.8 s) with the house fading" % (WIDE, END, WIDE),
    "join_in": {"dissolve": [-DIS / 2, DIS / 2], "from": "Scene 5 (S5-04, the three-shot laugh)",
                "audio": "S5-FINAL-music.wav to S5 t 11.65 (its file time 12.0), then this file from its start; 0.2 s "
                         "equal-gain crossfade (identical signal under it: this file's first 0.7 s carry Scene 5's "
                         "stems sample-exact)"},
    "join_out": {"end": END, "audio": "the film ends: a 6-frame fade ending on the last frame, the chord ringing; "
                                      "no black, no hold"},
    "cuts": [{"id": c, "camera": cam, "t": s, "join": j} for c, cam, s, j in CUTS],
    "beats": BEAT,
    "lines": lines,
    "laugh_level_db_per_frame": {"from_frame": int(fr[0]), "fps": FPS,
                                 "note": "voice stem level per frame (after the through-window change), for the laugh "
                                         "pulses and mouth states", "db": lv},
    "music": {"track": "Simple Duet, Kevin MacLeod (incompetech.com), CC BY 4.0",
              "file": "../music-cands-film/p2-simple-duet.mp3", "track_gain_db": round(TRACK_GAIN, 2),
              "source": "t + %.2f until the edit; t + %.2f after it" % (SRC_AT_0, SRC_AT_0 + LAG),
              "edit": {"t": round(EDIT_T, 2), "source_out": EDIT_SRC, "source_in": round(EDIT_SRC + LAG, 2),
                       "crossfade_s": EDIT_XF, "why": "the lift's sub-phrase dip repeats 14.40 s later (chroma 0.72, "
                       "beat-aligned); one forward edit during the walk, no line on it"},
              "cadence": {"source": CADENCE_SRC, "t": WIDE}, "env_db_vs_speech": MUSIC_ENV, "carve_1_4k_db": CARVE_DB,
              "join_residual_vs_scene5_db": round(m_check, 1)},
}
(HERE / "timing.json").write_text(json.dumps(T, indent=1))
print("written", out, "| wide %.2f end %.2f | music vs S5 stem residual %.1f dB" % (WIDE, END, m_check))
