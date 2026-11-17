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
import os
# v3 = the director's ending option A (anim/S6-S7/DIRECTOR-ENDING.md section 4; Sourabh 2026-11-17 21:2x): run with V3=1.
# Without it the script makes the approved v2 (S6S7-FINAL-music) exactly as before. Everything before t 12.2 is the same.
# v4 = the shorter ending, option A of anim/S6-S7/DIRECTOR-SHORTER.md (Sourabh 2026-11-17): run with V4=1. Built on v3
# (V4 implies V3): one more music splice (a bar of the last descent) puts the cadence at 16.78 and the end at 17.98.
# Everything before t 13.7 is the same as v3.
# v5 = a proper music ending on v4 (AUDIO-BRIEF-S7-MUSIC-END.md; Sourabh 2026-11-17 21:4x): run with END_V=E1|E2|E3
# (implies V4). v4 stops on the soft chord at source 186.45, which is the DOMINANT (G: D G B) of the piece's C major, and
# fades it after 1.2 s, so the ear waits for the tonic (the final C chord, source 190.40 to its release at 196.76).
#   E1: the descent's G7 goes straight to the final C chord (V7 > I) on the wide 16.78; the C rings 1.05 s, then a 0.8 s
#       equal-power join into the chord's own late ring (source 196.05) and the track's real release (196.76) to silence.
#   E2: v4's G kept, ringing out naturally through its last arpeggio notes to source 190.10 (just before the C).
#   E3: a short G breath (0.88 s) then the C on the wide 16.78: the bar splice moves earlier (181.50 > 184.82, cut 3.32,
#       11 eighths, both on onsets, chroma 0.77) so the G lands at 15.91 as the P5 > X dissolve ends; tail as E1.
END_V = os.environ.get("END_V", "")
V4 = os.environ.get("V4") == "1" or bool(END_V)
V3 = V4 or os.environ.get("V3") == "1"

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

# v4: the one-bar splice inside the last phrase: source 182.06 > 184.47 (both on a note onset in a quiet trough, chroma
# 0.85), 0.30 s equal-power crossfade centred 0.05 s before the onsets, at t 14.84 (after the laughs, under the rise)
SPL_SRC, SPL_CUT, SPL_XF = 182.06, 2.41, 0.30
SPL_T = round(SPL_SRC - SRC_AT_0 - LAG, 2)        # 14.84
T1 = END                                          # the work grid stays to v2/v3's end in v4 (same stretches, same
if V4:                                            # levelling, so the start is identical); the file is cut at END
    WIDE = round(CADENCE_SRC - SRC_AT_0 - LAG - SPL_CUT, 2)   # 16.78
    END = round(WIDE + 1.20, 2)                                # 17.98
G_ON, C_ON, C_LATE, C_XF = 186.449, 190.396, 196.05, 0.80        # source: the G onset, the C onset, the late C ring
C_HOLD = 1.05                                                    # the C at full ring before the join into its tail
if END_V == "E3":
    SPL_SRC, SPL_CUT = 181.50, 3.32
    SPL_T = round(SPL_SRC - SRC_AT_0 - LAG, 2)                  # 14.28
G_T = round(G_ON - SRC_AT_0 - LAG - SPL_CUT, 3)                 # the G onset in t: v4/E1/E2 16.819, E3 15.909
C_T = round(G_ON - SRC_AT_0 - LAG - 2.41, 3)                    # the C onset in t (E1, E3): on the wide, 16.819
if END_V in ("E1", "E3"):
    END = round(C_T + C_HOLD + C_XF / 2 + (196.76 - C_LATE) + 0.42, 2)   # the release at 196.76, +0.42 to near silence
elif END_V == "E2":
    END = round(G_T + (190.10 - G_ON), 2)                        # the G rung out to just before the C
T0 = -0.35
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
if V3:
    # option A: P4 12.6 to 13.3, the lean 13.3 (her head lands about 13.45), P5 held, the pull back from 14.2, dissolves
    # P5 > P6 15.6-16.4 and P6 > X 17.2-18.4 (the kitchen thins, the lane comes up), the wide 19.19
    CUTS = CUTS[:5] + [("S7-02", "P4 two-shot (K2)", 12.6, "soft cut 8 frames"),
                       ("S7-02b", "P5 lean onto his shoulder", 13.3, "the lean in-betweens"),
                       ("S7-03", "P6 the kitchen wide", 15.6, "dissolve 15.6-16.4 inside the pull"),
                       ("S7-03x", "X the house from across the lane", 17.2, "dissolve 17.2-18.4 inside the pull")]
    BEAT.update({"head_to_shoulder": 13.45, "pull_back": [14.2, WIDE], "house_fades": [17.2, 18.4]})
if V4:
    # shorter option A: P5 held from 13.6, the pull from 14.0, P6 dropped, dissolve P5 > X 15.0-16.0, X lands on the
    # chord 16.78, last hold 1.2 s, one eave drip 17.38, the music fades 17.48-17.98
    CUTS = CUTS[:7] + [("S7-03x", "X the house from across the lane", 15.0, "dissolve 15.0-16.0 inside the pull")]
    BEAT.update({"pull_back": [14.0, WIDE], "house_fades": [15.0, 16.0], "music_splice": SPL_T, "wide": WIDE,
                 "eave_drip": round(WIDE + 0.6, 2), "end": END, "music_fade": [round(END - 0.5, 2), END]})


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
if V3:  # the kitchen stays low under the pull and thins only through the P6 > X dissolve (17.2-18.4)
    AWAY_DB = [(T0, 0.0), (17.2, 0.0), (18.4, -14.0), (WIDE, -22.0), (END, -34.0)]
# v4: the house thins through the P5 > X dissolve (15.0-16.0) and keeps falling to the wide
HOUSE = (15.0, 16.0) if V4 else (17.2, 18.4)
if V4:
    AWAY_DB = [(T0, 0.0), (15.0, 0.0), (16.0, -14.0), (WIDE, -22.0), (END, -34.0), (T1, -40.0)]
AWAY = env(AWAY_DB)
L = qs(*HOUSE) if V3 else qs(14.4, 18.0)                  # 0 = full range, 1 = only the low-passed far sound
OUTSIDE_UP = qs(*HOUSE) if V3 else qs(15.0, 18.0)         # the lane (drips off the eave) comes up

# drips from the eaves and the gate bars after the rain (the roof drips of Scene 2, file 2 s on: unlooped), centre-wide
drips = stretch(SRC2 / "fs-637774_612689.mp3", 2.0, T0, T1, hp=500, w=0.8)
drips_lp = filt(drips, "lowpass", 4500)
drips_out = (drips.T * (qs(-0.15, 0.12) * env([(T0, -27), (2.3, -27), (2.6, -30), (T1, -30)]))).T
inside = np.clip(1 - OUT_W, 0, 1)
d_mix = (drips_out.T * (1 - inside)).T + (filt(drips_out, "lowpass", 4500).T * inside * db(-5)).T
# in the kitchen the lane is behind the open front window (faint), back up with the pull back
d_mix = (d_mix.T * (((1 - KITCHEN) + KITCHEN * db(-6)) * (1 - OUTSIDE_UP))).T + \
        (drips_out.T * (OUTSIDE_UP * env([(T0, 0), ((16.0 if V4 else 17.6), 0), (WIDE, 1.5), (T1, 1.5)]))).T
d_mix = (d_mix.T * drift(71, 1.2, 3.0)).T
# drips onto wet wood/leaves (Scene 5's after-rain layer), only outside, a little to the left (the tree by the gate)
wood = stretch(SRC5 / "fs-452296_612689.mp3", 40.0, T0, T1, hp=400, w=0.6)
wood = tilt(wood, [1.0, db(-4)])
wood = (wood.T * (qs(-0.15, 0.25) * env([(T0, -31), (T1, -31)]) * (1 - qs(2.3, 3.4)))).T
wood_end = stretch(SRC5 / "fs-452296_612689.mp3", 60.0 - (1.4 if V4 else 0.0), 14.6 if V4 else 16.0, T1, hp=400, w=0.6)
wood_end = (wood_end.T * ((qs(*HOUSE) if V3 else qs(15.6, 18.0)) * env([(T0, -33), (T1, -33)]))).T
# birds settling for the night: mynas and sparrows, far and thinning, only in the lane (gone by the door insert)
birds = stretch(SRC5 / "fs-752071_71257.mp3", 26.0, T0, 4.0, hp=1600, lp=7000, w=0.6)
birds = (birds.T * (qs(-0.15, 0.3) * env([(T0, -33), (0.8, -33), (2.3, -36), (2.9, -42), (3.6, -60), (4.0, -80)]))).T
# v2 (Sourabh: "leaving the outside (drips, birds)"): a few birds settling, far, as the lane comes back (file 8 s on,
# a different stretch from the walk's), never on the chord's onset as a specific: a bed only
birds_end = stretch(SRC5 / "fs-752071_71257.mp3", 8.0, 14.6, T1, hp=1800, lp=6500, w=0.6)
birds_end = (birds_end.T * ((qs(*HOUSE) if V3 else qs(15.6, 18.2)) * env([(T0, -40), (18.2, -38), (T1, -37)]) * drift(74, 1.5, 2.0))).T
# the far city at night beyond the lane (Scene 3's dusk street, low-passed far), wash only
city = stretch(SRC3 / "fs-689356_1661766.mp3", 92.0, T0, T1, hp=80, lp=1800, w=0.7)
CITY_ENV = [(T0, -38), (2.3, -38), (2.8, -42), (9.0, -44), (9.4, -48)] + \
    ([(HOUSE[0], -48), (HOUSE[1], -41)] if V3 else [(15.0, -48), (18.0, -41)]) + [(T1, -41)]
city = (city.T * (qs(-0.15, 0.3) * env(CITY_ENV) * drift(72, 1.5, 4.0))).T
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
if V3:  # sizzle kept low (-31) under the laugh and the pull; no lift
    KITC_ENV = KITC_ENV[:7] + [(T1, -31)]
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
# v7 (QA-v4 #4): the bare step in, alone (the same placement as above), so v7 can take it out of E1's fx (no sound on
# the still foot of the feet shot; the step heard is the hall step on the S6-03 cut)
fx_bs = np.zeros((N, 2), np.float32)
x = lvl(clip(STEP, 3.65, 3.95, lp=5000, fo=0.1))
place(fx_bs, space(x, IR_HALL, -15, 0.0), BEAT["bare_step_in"] - onset(x), -25)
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
# v3 (option A): each laugh trimmed to its first phrase (his first burst, cut in the -47 dB gap at 0.9; hers cut in the
# dip at 1.0-1.1), each 1.5 dB quieter. The level match and the placement come from the v2 segment, so the gain change
# is exactly -1.5 dB and the take starts where it did (his 12.227, hers 12.6).
TRIM = {"05-him-laugh": (0.95, 0.15, -4.5), "06-her-laugh": (1.10, 0.20, -5.5)}
for lid, who, f, a, b, at, p, g, wet, fo in LAUGHS:
    x = clip(TK / f, a, b, hp=90, fi=0.01, fo=fo)
    k = SPEECH_RMS / active_rms(x)
    on = onset(x * k)
    if V3:
        b, fo, g = TRIM[lid]
        x = clip(TK / f, a, b, hp=90, fi=0.01, fo=fo)
    x = x * k
    place(voice, space(x, IR_KITCHEN, wet, p), at - on, g)
    lines.append({"id": lid, "speaker": who, "take": f"takes/{f} {a:.2f}-{b:.2f}", "text": "(laugh)",
                  "voice_on": at, "end": round(at - on + (b - a), 2), "level_db": g, "pan": p,
                  **({"fade_out_s": fo} if V3 else {})})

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
if V4:  # the one-bar splice: source + 2.41 after t 14.84 (mB > mC), 0.30 s equal-power, centred 0.05 s before the onset
    s_c = int(round((T0 + SRC_AT_0 + LAG + SPL_CUT) * SR))
    mC = src[s_c:s_c + N].copy()
    x2 = np.clip((t - (SPL_T - 0.05 - SPL_XF / 2)) / SPL_XF, 0, 1)
    music = (music.T * np.cos(x2 * np.pi / 2)).T + (mC.T * np.sin(x2 * np.pi / 2)).T
if END_V in ("E1", "E3"):  # the G (E1: replaced at its onset; E3: after a 0.88 s breath) > the final C, then its tail
    def seg(src_at_t):     # the track with source = t + src_at_t
        i0 = int(round((T0 + src_at_t) * SR))
        return src[i0:i0 + N].copy()
    mD = seg(C_ON - C_T)                                   # the C onset on C_T
    xc = np.clip((t - (C_T - 0.03 - 0.06)) / 0.12, 0, 1)   # 0.12 s equal-power, centred 0.03 s before the onsets
    music = (music.T * np.cos(xc * np.pi / 2)).T + (mD.T * np.sin(xc * np.pi / 2)).T
    t_join = C_T + C_HOLD + C_XF / 2
    mE = seg(C_LATE - t_join)                              # the same chord's late ring and the track's own release
    xe = np.clip((t - (C_T + C_HOLD)) / C_XF, 0, 1)
    music = (music.T * np.cos(xe * np.pi / 2)).T + (mE.T * np.sin(xe * np.pi / 2)).T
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
if V3:  # the rise starts at 13.8 (was 14.4): the same shape 0.6 s earlier; the last two points (19.14, 19.49) unchanged
    MUSIC_ENV = MUSIC_ENV[:21] + [(13.8, -19.0), (15.2, -16.0), (16.6, -13.0), (18.4, -12.0),
                                  (WIDE - 0.05, -10.0), (WIDE + 0.3, -7.0), (END, -7.0)]
if V4:  # -19 at 13.8, -15 at 14.8, -12 at 16.0, -10 at 16.73, -7 at 17.08; a 0.5 s fade to the end (17.48-17.98)
    MUSIC_ENV = MUSIC_ENV[:21] + [(13.8, -19.0), (14.8, -15.0), (16.0, -12.0), (WIDE - 0.05, -10.0),
                                  (WIDE + 0.3, -7.0), (T1, -7.0)]
if END_V == "E3":  # the same rise, reaching the G (15.91) at -10, the C on the wide at -7
    MUSIC_ENV = MUSIC_ENV[:21] + [(13.8, -19.0), (14.6, -15.0), (15.5, -12.0), (G_T - 0.05, -10.0),
                                  (C_T - 0.1, -9.0), (C_T + 0.3, -7.0), (T1, -7.0)]
music = (music.T * env(MUSIC_ENV)).T
# v7: the same music with NO walk edit (source = t + 152.82 throughout), the same envelope: the v7 splice takes its
# out-side from this (the carve masks below start at 4.05, so before that it equals E1's chain sample for sample)
music_noedit = (mA.T * env(MUSIC_ENV)).T
if V4 and not END_V:
    music = (music.T * (1 - qs(END - 0.5, END))).T
if END_V == "E2":  # the G is at its quietest here (about 12 dB under its onset): a 0.3 s close before the C
    music = (music.T * (1 - qs(END - 0.3, END))).T
# 1 to 4 kHz carve under every line and the face-size laugh (sound-mix: carve, do not duck harder)
mask = np.zeros(N, np.float32)
for a_, b_ in [(4.35, 6.05), (6.25, 8.35), (9.35, 10.4), (10.95, 12.0), (12.25, 13.75 if V3 else 14.9)]:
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
# v7 (walkcut): the walk's own sounds on E1's clock: the two taps as E1, the latch ON THE TOUCH (walk-13, the hand on
# the shut gate, t 1.333: the latch clicks under his hand), no hinge (the gate never opens), no puddle step (he has
# stopped at the gate; the cut follows)
V7_TOUCH = 1.34
fxw7 = np.zeros_like(fx)
for at, src_t, g, p in [(BEAT["flipflop_tap_1"], 1.60, -31, 0.05), (BEAT["flipflop_tap_2"], 2.22, -31, -0.05)]:
    x = lvl(clip(FLIP, src_t, src_t + 0.28, lp=3500, hp=150, fo=0.12))
    place(fxw7, space(x, IR_LANE, -10, p), at - onset(x), g)
place(fxw7, space(latch, IR_LANE, -9, -0.25), V7_TOUCH - onset(latch), -24)
fxw7 = peak_ctl(fxw7, SPEECH_RMS * db(6.0))
fx_bs = peak_ctl(fx_bs, SPEECH_RMS * db(6.0))
stems = dict(voice=voice, bed=bed, fx=fx, s5tail=s5tail, music=music)

# ================================================================ v6 (Sourabh 2026-11-17 23:10, ANIM-BRIEF-S6-S7-V4.md):
# E1 one bar shorter inside the walk/threshold (run with END_V=E1 V6=1). New clock t' ; the E1 stems above are re-laid:
#   s5tail, voice : t' (the Scene 5 handover sample-exact; no voice before the hall line)
#   music  : E1's music to the splice, then E1's music at t' + D: ONE splice centred on the S6-01 > S6-02 cut (t' 0.90,
#            source 153.72 > 170.53: the old walk edit's jump + one bar = 16.81 s, chroma 0.73 (the approved edit 0.68),
#            0.40 s equal power), the louder bar after it ridden -3 dB back to 0 by t' 1.75 (before the hall line)
#   bed    : t' to the cut (the lane), then t' + D (the threshold, the hall): 0.20 s equal power on the cut
#   fx     : t' + W for the walk (he is mid-lane under the S5 dissolve; the gate latch keeps its drawing: walk-19 at
#            0.82, latch 0.85, the hinge only begins), then t' + D (the bare step in 1.14, the hall step 1.64)
#   from t' 1.59 (S6-03) on: E1 exactly, shifted by D (null test below, from the hall line 1.99)
V6 = os.environ.get("V6") == "1"
V6_D, V6_W, V6_CUT = 2.41, 1.10, 0.90
# v7 (walkcut, ANIM-BRIEF-S6-S7-V5-WALKCUT.md, Sourabh 23:38): the walk on E1's own clock (W = 0, v3's start and speed)
# to the touch drawing walk-13 (1.333), the cut to the feet at 1.50; D = 1.81 (the feet 0.69 s as v4, so the hall cut
# 2.19). Splice out 154.32 (inside the dip E1's own edit used, 154.40) > in 170.53 (v6's in-point: everything after the
# cut is v6/v4 exactly); the in-side's next beat (170.999) lands 0.044 s after where the out-side's beat (154.745) would
# fall, inside the piece's own rubato (its beats wander 0.53 to 0.70 s)
V7 = os.environ.get("V7") == "1"
if V7:
    V6 = True
    V6_D, V6_W, V6_CUT = 1.81, 0.0, 1.50
V7_FXX = 1.65                                            # fx: the walk's own > E1's shifted (E1 3.46, as v6's)
V6_INFO = {}
if V6:
    D_n = int(round(V6_D * SR))
    W_n = int(round(V6_W * SR))

    def shifted(x, k):                                   # x(t' + k samples), zero past the end
        y = np.zeros_like(x)
        y[:len(x) - k] = x[k:]
        return y

    def epx(x, y, at, ln):                               # equal power x > y centred on t' = at, length ln
        u = np.clip((t - (at - ln / 2)) / ln, 0, 1).astype(np.float32)
        return (x.T * np.cos(u * np.pi / 2) + y.T * np.sin(u * np.pi / 2)).T

    RIDE = float(os.environ.get("V7_RIDE", "-3.0")) if V7 else -3.0
    ride = env([(T0, 0.0), (V6_CUT - 0.2, 0.0), (V6_CUT + 0.2, RIDE), (V6_CUT + 0.85, 0.0), (T1, 0.0)])
    new = dict(voice=shifted(voice, D_n), s5tail=s5tail.copy())
    new["music"] = epx(music_noedit if V7 else music, (shifted(music, D_n).T * ride).T, V6_CUT, 0.40)
    new["bed"] = epx(bed, shifted(bed, D_n), V6_CUT, 0.20)
    fxw = (shifted(fx, W_n).T * qs(T0, T0 + 0.2)).T
    new["fx"] = epx(fxw, shifted(fx, D_n), 1.05, 0.10)
    if V7:
        new["fx"] = epx(fxw7, shifted(fx - fx_bs, D_n), V7_FXX, 0.10)
    V6_MUSIC_RAW = (music_noedit if V7 else music, music)   # for the splice report
    stems = new
    V6_INFO = dict(D=V6_D, W=V6_W, cut=V6_CUT, splice_src=[round(V6_CUT + SRC_AT_0, 2), round(V6_CUT + SRC_AT_0 + LAG + V6_D, 2)])
    END = round(END - V6_D, 2)
    WIDE = round(WIDE - V6_D, 2)
NE = int(round((END - T0) * SR))                         # v4: the file ends at END (the grid ran to v3's end)
stems = {k: v[:NE] for k, v in stems.items()}
mix = sum(stems.values())
nf = int(6 / FPS * SR)                                    # the 6-frame fade ending exactly on the last frame
mix[-nf:] *= (np.cos(np.linspace(0, np.pi / 2, nf)) ** 2)[:, None]
STEMS = HERE / ("stems-v7-E1walk" if V7 else "stems-v6-E1short" if V6 else f"stems-v5-{END_V}" if END_V else "stems-v4" if V4 else "stems-v3" if V3 else "stems")
for kname, v in stems.items():
    write(STEMS / f"{kname}.wav", v)
pre = HERE / "_premix.wav"
write(pre, mix)
out = HERE / ("S6S7-v7-E1walk.wav" if V7 else "S6S7-v6-E1short.wav" if V6 else f"S6S7-v5-{END_V}.wav" if END_V else "S6S7-v4-short.wav" if V4 else "S6S7-v3-endingA.wav" if V3 else "S6S7-FINAL-music.wav")
CHAIN = (f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
         "aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af", CHAIN, "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)

# the join for listening: Scene 5's file from its t 7.65 to 11.65, then this file, 0.2 s equal-gain crossfade
# (v3: not rebuilt; the join region is identical to v2)
s5f = None if V3 else load(AU / "S5" / "S5-FINAL-music.wav")
s6f = None if V3 else load(out)
a5 = int(round((7.65 + 0.35) * SR)); c5 = int(round((11.65 + 0.35) * SR)); xf = int(0.2 * SR)
ramp = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
if not V3:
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
    "file": {"name": out.name, "starts_at_t": T0, "ends_at_t": END, "length": round(END - T0, 3),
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
if V3:
    T["plan_shift"] = ("v3 = the director's option A (anim/S6-S7/DIRECTOR-ENDING.md): his laugh take 0.00-0.95 (ends "
                       "13.18, -4.5), hers 0.00-1.10 (ends 13.70, -5.5); the lean 13.3; the pull back from 14.2 with "
                       "dissolves P5 > P6 15.6-16.4 and P6 > X 17.2-18.4; the music rise from 13.8 (was 14.4); the "
                       "kitchen low to 17.2, thinned 17.2-18.4 as the lane comes up; the wide %.2f, the end %.2f "
                       "unchanged; everything before 12.2 identical to v2" % (WIDE, END))
    T["stems"] = "stems-v3/"
if V4:
    T["plan_shift"] = ("v4 = the shorter ending, option A of anim/S6-S7/DIRECTOR-SHORTER.md: v3 to 13.70 (laughs, the "
                       "lean 13.3, P5 settled 13.6); the pull from 14.0; P6 dropped; dissolve P5 > X 15.0-16.0 (the "
                       "house thins, the lane comes up); a one-bar music splice at %.2f puts the cadence (the wide) at "
                       "%.2f; last hold 1.2 s, eave drip %.2f, music fade %.2f-%.2f; END %.2f (v3 20.99, -3.01 s); "
                       "everything before 13.7 identical to v3" % (SPL_T, WIDE, WIDE + 0.6, END - 0.5, END, END))
    T["stems"] = "stems-v4/"
    T["music"]["source"] = ("t + %.2f until the walk edit; t + %.2f until the splice; t + %.2f after it"
                            % (SRC_AT_0, SRC_AT_0 + LAG, SRC_AT_0 + LAG + SPL_CUT))
    T["music"]["splice"] = {"t": SPL_T, "source_out": SPL_SRC, "source_in": round(SPL_SRC + SPL_CUT, 2),
                            "crossfade_s": SPL_XF, "centre_t": round(SPL_T - 0.05, 2),
                            "why": "the last descent repeats one bar later on the same harmony; both on a note onset "
                                   "in a quiet trough (-26.3 / -26.6 dB), chroma 0.85"}
    T["music"]["fade_out"] = [round(END - 0.5, 2), END]
if END_V:
    T["stems"] = f"stems-v5-{END_V}/"
    T["music"]["fade_out"] = [round(END - 0.3, 2), END] if END_V == "E2" else None
    T["beats"].pop("music_fade", None)
    T["music"]["ending"] = {
        "E1": "the G replaced at its onset by the final C chord (source %.3f) at t %.3f (the wide), C rings to %.2f, "
              "0.8 s join into its late ring (source %.2f) and the track's own release (196.76 = t %.2f); END %.2f"
              % (C_ON, C_T, C_T + C_HOLD, C_LATE, C_T + C_HOLD + C_XF / 2 + 196.76 - C_LATE, END),
        "E2": "v4's G (the dominant) at t %.3f rung out naturally to source 190.10 (t %.2f), 0.3 s close; END %.2f"
              % (G_T, END, END),
        "E3": "splice 181.50 > 184.82 at t %.2f; the G breath %.3f to %.3f; the final C on the wide at t %.3f; tail as "
              "E1; END %.2f" % (SPL_T, G_T, C_T, C_T, END)}[END_V]
    T["plan_shift"] += "; v5-%s: %s" % (END_V, T["music"]["ending"])
if V6:
    def _mt(x, walk_ok=True):                            # old t -> t' (walk beats by W, threshold/hall on by D)
        if x < 0.35:
            return round(x, 3)
        if x < 2.16 and walk_ok:
            return round(x - V6_W, 3)
        return round(x - V6_D, 3)
    nb = {}
    for k, v in T["beats"].items():
        if k in ("bare_step_threshold", "left_flipflop_off", "flipflop_tap_1"):
            continue                                     # cut with the threshold / before the file
        if k in ("music_edit",):
            continue
        if k in ("end", "wide"):
            nb[k] = END if k == "end" else WIDE          # the new values
            continue
        if k == "flipflop_kicked_off":
            nb[k] = "in the S6-02 drawing (its sound not used)"
            continue
        nb[k] = [_mt(x) for x in v] if isinstance(v, list) else _mt(v)
    if V7:                                               # the walk on E1's clock, ending on the touch
        for k in ("gate_hinge", "steps_through_gate", "puddle_step"):
            nb.pop(k, None)
        nb["flipflop_tap_1"], nb["flipflop_tap_2"] = BEAT["flipflop_tap_1"], BEAT["flipflop_tap_2"]
        nb["gate_latch"] = V7_TOUCH
        nb["gate_touch_drawing"] = "walk-13 (frame24 32, t 1.333): his right hand on the shut gate; held to the cut"
        nb["music_splice_v7"] = V6_CUT
        nb.pop("bare_step_in", None)                     # QA-v4 #4: out (the foot is still); the hall step is on the cut
    else:
        nb["music_splice_v6"] = V6_CUT
    nb["music_splice"] = round(T["beats"].get("music_splice", 14.84) - V6_D, 3)
    nb["s6_02_cut"] = V6_CUT
    T["beats"] = nb
    T["cuts"] = [dict(c, t=(0.0 if c["id"] == "S6-01" else V6_CUT if c["id"] == "S6-02" else round(c["t"] - V6_D, 3)))
                 for c in T["cuts"]]
    for ln in T["lines"]:
        ln["voice_on"] = round(ln["voice_on"] - V6_D, 3)
        ln["end"] = round(ln["end"] - V6_D, 3)
        if "words" in ln:
            ln["words"] = [[round(a - V6_D, 3), round(b - V6_D, 3)] for a, b in ln["words"]]
    T["laugh_level_db_per_frame"]["from_t"] = round(T["laugh_level_db_per_frame"]["from_frame"] / FPS - V6_D, 4)
    T["laugh_level_db_per_frame"]["note"] += " (v6: the list starts at from_t on the new clock)"
    T["file"].update(name=out.name, ends_at_t=END, length=round(END - T0, 3))
    T["end"], T["wide"] = END, WIDE
    T["join_out"]["end"] = END
    T["stems"] = "stems-v7-E1walk/" if V7 else "stems-v6-E1short/"
    T["music"]["source"] = ("t' + %.2f until the v6 splice (t' %.2f); then t' + %.2f; t' + %.2f after the end splice"
                            % (SRC_AT_0, V6_CUT, SRC_AT_0 + LAG + V6_D, SRC_AT_0 + LAG + V6_D + SPL_CUT))
    T["music"]["edit"] = {"t": V6_CUT, "source_out": V6_INFO["splice_src"][0], "source_in": V6_INFO["splice_src"][1],
                          "crossfade_s": 0.40, "ride_db": "%.1f at the splice back to 0 by t' %.2f" % (RIDE, V6_CUT + 0.85),
                          "why": "v6: the walk edit moved onto the S6-01 > S6-02 cut and one bar longer (16.81 s = the "
                                 "approved 14.40 + one bar 2.41): chroma 0.73 (the approved edit 0.68), level +2.2 dB "
                                 "(ridden)"}
    T["music"]["splice"]["t"] = round(T["music"]["splice"]["t"] - V6_D, 3)
    T["music"]["splice"]["centre_t"] = round(T["music"]["splice"]["centre_t"] - V6_D, 3)
    T["music"]["cadence"] = {"source": CADENCE_SRC, "t": WIDE, "final_C_t": round(C_T - V6_D, 3)}
    T["music"]["env_db_vs_speech"] = "as E1 on its clock (t' = t - %.2f after the splice)" % V6_D
    T["music"]["ending"] = "as E1, every time - %.2f: the final C at t' %.3f, END %.2f" % (V6_D, C_T - V6_D, END)
    T["plan_shift"] = ("v6 = E1 one bar (2.41 s) shorter inside 0-4 s (Sourabh 2026-11-17 23:10, ANIM-BRIEF-S6-S7-V4.md): "
                       "S6-01 = the walk from its clock 0.75 (W = %.2f: mid-lane under the S5 dissolve) to walk-19 (gate "
                       "a little open), cut to S6-02 at %.2f; S6-02 0.69 s (to 1.59); from S6-03 (1.59) on: E1 exactly, "
                       "every time - %.2f; one music splice on the S6-02 cut; END %.2f" % (V6_W, V6_CUT, V6_D, END))
    if V7:
        T["music"]["edit"]["why"] = ("v7: the walk back on E1's clock to the touch (walk-13); the splice on the S6-01 > "
                                     "S6-02 cut, out inside the dip E1's own walk edit used (154.40), in = v6's in-point "
                                     "(everything after the cut = v6); jump %.2f s (E1's 14.40 + 1.81)" %
                                     (V6_INFO["splice_src"][1] - V6_INFO["splice_src"][0]))
        T["music"]["source"] = ("t' + %.2f until the v7 splice (t' %.2f, no E1 walk edit before it); then t' + %.2f; "
                                "t' + %.2f after the end splice" % (SRC_AT_0, V6_CUT, SRC_AT_0 + LAG + V6_D,
                                                                    SRC_AT_0 + LAG + V6_D + SPL_CUT))
        T["plan_shift"] = ("v7 = E1 1.81 s shorter inside 0-4 s (Sourabh 23:38, ANIM-BRIEF-S6-S7-V5-WALKCUT.md): S6-01 = "
                           "v3's walk exactly (E1's clock: same start, same speed) to walk-13 (1.333: the right hand on "
                           "the SHUT gate, the latch on it), held to the cut to S6-02 at %.2f; S6-02 0.69 s (to %.2f); "
                           "from S6-03 on: E1 exactly, every time - %.2f; one music splice on the S6-02 cut; END %.2f"
                           % (V6_CUT, V6_CUT + 0.69, V6_D, END))
(HERE / ("timing-v7.json" if V7 else "timing-v6.json" if V6 else f"timing-v5-{END_V}.json" if END_V else "timing-v4.json" if V4 else "timing-v3.json" if V3 else "timing.json")).write_text(json.dumps(T, indent=1))
print("written", out, "| wide %.2f end %.2f | music vs S5 stem residual %.1f dB" % (WIDE, END, m_check))
