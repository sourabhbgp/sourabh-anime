"""Thoda Waqt, Scene 1 (rain breakup): the complete scene audio, voices + rain + foley + music (round 2).

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S1/mix_s1.py [--line F] [--cry F] [--music PLAN.json] [--out NAME]
Out:  NAME.wav (48 kHz stereo), NAME.mp3; for the main mix (--out S1-mix) also stems/ and timing.json

Round 2 (Sourabh 2026-11-16): his line re-voiced with more pain (longer: every later beat shifts by D, the gaps kept),
rain 2 dB lower under the dialogue, a piano and cello cue from 23.4 s (board time) per
docs/research/breakup-rain-scene-music-2026-11-16.md part 2, not held back (S1 alone must hurt), the crying re-taken.
Board times stay in the code; T() maps them to real times after his longer line.

The timeline follows the approved board (board/konte.json cut lengths); every time below is in seconds from the
scene start. Change a time here, rerun, and timing.json follows. Sources and licences: CREDITS.md.
Rules followed (sound-ambience, sound-mix): no looped bed (every rain layer is one unlooped stretch of a long
recording, gain drifting slowly), voices close and on top, rain never on a word louder than ~16 dB under it, the
stunned beat muffles the rain and snaps back hard on the cut, the world after she leaves is thinner and colder,
her steps are the only footsteps, nothing new enters on his crying hold except his own breath.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
SR = 48000
SRC = HERE / "sfx" / "src"
BOARD_END = 47.7  # board total (konte secs); Scene 2 cuts in here
ap = argparse.ArgumentParser()
ap.add_argument("--line", default="voice/03-him.wav", help="his line take (wav)")
ap.add_argument("--cry", default="voice/cry.wav", help="his short held-in cry after the tear lands (wav)")
ap.add_argument("--music", default="none", help="music cue plan (json) or none (round 3: none)")
ap.add_argument("--soften", type=float, default=0.0, help="dB to take his line down vs her lines (and a darker top)")
ap.add_argument("--out", default="S1-mix")
ap.add_argument("--no-tear", action="store_true", help="drop the tear tick")
ap.add_argument("--shape", default="main", choices=["main", "ref"],
                help="main = our judgement; ref = shaped like his reference reel (addendum 2: music leads, drop-out)")
A = ap.parse_args()
REF = A.shape == "ref"
MAIN = A.out == "S1-mix"
R1_LINE_END = 14.164  # where his line ended in round 1 (real time); everything after it moves with the new length
TAIL = 0.0 if A.music == "none" else 5.0  # with music: it carries about 5 s past the cut and rings out

# ---------------------------------------------------------------- the timeline (board cut starts, konte.json)
CUTS = [("S1-00w", 0.0), ("S1-01", 2.0), ("S1-01f", 4.4), ("S1-02", 6.0), ("S1-03c", 10.4), ("S1-03f", 15.4),
        ("S1-03h", 16.6), ("S1-04s", 19.4), ("S1-04e", 21.4), ("S1-05t", 25.4), ("S1-05j", 27.2), ("S1-05p", 28.3),
        ("S1-06", 30.6), ("S1-06w", 32.2), ("S1-07", 33.8), ("S1-07i1", 35.6), ("S1-07t", 36.4), ("S1-08a", 38.8),
        ("S1-08d", 40.4), ("S1-08g", 42.2), ("S1-08i2", 43.8), ("S1-08r", 44.7)]

# Lines: file, first word at (s), pan (-1 left .. +1 right), gain trim dB, text (Latin, for the page)
LINES = [
    ("01-girl", 0.35, 0.18, 0.0, "GIRL", "Mujhe ab tumhare saath nahi rehna."),
    ("02-girl", 6.20, 0.18, 0.0, "GIRL", "Bhool jao mujhe."),
    ("03-him", 10.80, -0.10, 0.0, "HIM", "Tumne kaha tha... kabhi chhodkar nahi jaogi."),
    ("04-girl", 19.70, 0.30, -1.0, "GIRL", "Kaha tha to?"),
    ("05-girl", 21.50, 0.30, -1.0, "GIRL", "Ab mann badal gaya."),
]
HIM_PAUSE = 0.9  # round 3: the pain sits in the one pause after "kaha tha" (stretched to 0.9 s of rain)


def stretch_pause(m):
    """Stretch the break after 'kaha tha' by inserting silence in the middle of the take's own pause (the longest
    contiguous quiet run between 0.8 and 2.4 s, quiet = 20 ms RMS more than 30 dB under the take's loudest frame)."""
    h = int(0.02 * SR)
    r = 20 * np.log10(np.sqrt(np.convolve(m ** 2, np.ones(h) / h, "same")) + 1e-9)
    q = r < r.max() - 30
    lo, hi = int(0.8 * SR), min(len(m), int(2.4 * SR))
    best, cur = (0, 0), None
    for i in range(lo, hi, 48):  # 1 ms steps
        if q[i]:
            cur = i if cur is None else cur
            if i - cur > best[1] - best[0]:
                best = (cur, i)
        else:
            cur = None
    a, b = best
    if b - a < int(0.15 * SR):
        return m
    extra = max(0, int(HIM_PAUSE * SR) - (b - a))
    return np.r_[m[:(a + b) // 2], np.zeros(extra, np.float32), m[(a + b) // 2:]]

BEATS = {  # markers for the animator (timing.json)
    "her_line_1": 0.35, "hand_tightens": 4.4, "her_shrug": 20.3,
    "her_exit_starts": 25.4, "her_puddle_step": 27.55,
    "her_gone": 29.6, "colder": 28.3, "knees_give": 35.2, "knee_splash": 35.6,
    "the_drop_lands": 41.4, "puddle_drop": 44.1,
    "hold_on_knees": [38.8, BOARD_END], "his_cry": 41.55,
    "scene_end": BOARD_END,
}

# his new line first: its length sets the shift D for everything after it
_m = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / A.line), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                  capture_output=True, check=True).stdout, np.float32)
_lead = np.argmax(np.abs(_m) > 0.01) / SR
_tail = (len(_m) - (len(_m) - 1 - np.argmax(np.abs(_m[::-1]) > 0.01))) / SR
_m = stretch_pause(_m) if HIM_PAUSE else _m
D = round(max(0.0, (10.80 - _lead + len(_m) / SR) - R1_LINE_END), 3)


# Round 4 (Sourabh: "the pause is too much"): three dialogue gaps squeezed, measured from the audible end of a line to
# the next line's first sound; everything inside a gap (rain envelopes, cut starts, beats) is compressed linearly and
# everything after it moves earlier. The rain beds themselves play on unbroken, so there is no seam.
GAP_TARGETS = [1.8, 2.0, 1.5]  # her two opening lines; "Bhool jao mujhe" to his line; his line to "Kaha tha to?"


def _audible(path, at, stretch=False):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / path), "-ac", "1", "-ar", str(SR), "-f", "f32le",
                                      "-"], capture_output=True, check=True).stdout, np.float32)
    x = stretch_pause(x) if stretch and HIM_PAUSE else x
    on = np.argmax(np.abs(x) > 0.01)
    off = len(x) - 1 - np.argmax(np.abs(x[::-1]) > 0.01)
    return at + (off - on) / SR  # audible end, in the round-3 clock


_e1 = _audible("voice/01-girl.wav", 0.35)
_e2 = _audible("voice/02-girl.wav", 6.20)
_e3 = _audible(A.line, 10.80, stretch=True)
GAPS = [(_e1, 6.20, GAP_TARGETS[0]), (_e2, 10.80, GAP_TARGETS[1]), (_e3, 19.70 + D, GAP_TARGETS[2]),
        # Round 5: her umbrella gone (29.6) to his knees giving (35.2) squeezed to 2.85 s ("too stretched")
        (29.6 + D, 35.2 + D, 2.85)]


def squeeze(x):
    out, cut = x, 0.0
    for a, b, new in GAPS:
        if x <= a:
            break
        if x < b:
            return a - cut + (x - a) * new / (b - a)
        cut += (b - a) - new
    return x - cut


def T(b):
    """Board time to real time: after his line everything moves by D, then the three dialogue gaps are squeezed."""
    return squeeze(b + D if b >= 14.25 else b)


END = T(BOARD_END)
N = int((END + TAIL) * SR)
t = np.arange(N) / SR


def load(p, start=0.0, dur=None, mono=False):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "1" if mono else "2", "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
    return x if mono else x.reshape(-1, 2)


def db(x):
    return 10 ** (x / 20)


def env(points, smooth=0.0):
    """Gain curve (linear) from [(time, dB)] keyframes; optional smoothing (s) for glides."""
    ts, ds = zip(*points)
    ts = [T(x) for x in ts]
    g = db(np.interp(t, ts, ds))
    if smooth:
        k = int(smooth * SR)
        g = np.convolve(g, np.ones(k) / k, mode="same")
    return g


def drift(seed, depth_db=1.5, period=7.0):
    """Slow random ebb and flow (never static, never periodic)."""
    rng = np.random.default_rng(seed)
    kt = np.arange(0, END + period, period / 3)
    kv = rng.uniform(-depth_db, depth_db, len(kt))
    return db(np.interp(t, kt, kv))


def fit(x):
    out = np.zeros((N, 2), np.float32)
    n = min(N, len(x))
    out[:n] = x[:n]
    return out


def pan(m, p):
    """Equal-power pan of a mono signal."""
    a = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1)


def width(x, w):
    """Stereo width per sample (w array or scalar): 0 mono, 1 as recorded, >1 wider."""
    mid, side = (x[:, 0] + x[:, 1]) / 2, (x[:, 0] - x[:, 1]) / 2
    side = side * w
    return np.stack([mid + side, mid - side], 1)


def filt(x, kind, f, order=2):
    sos = signal.butter(order, f, kind, fs=SR, output="sos")
    return signal.sosfiltfilt(sos, x, axis=0).astype(np.float32)


def place(buf, x, at, gain_db=0.0, p=None, norm=False, real=False):
    at = at if real else T(at)
    if norm:  # level a foley clip's active part to speech RMS, so gain_db reads as "dB under speech"
        a = np.abs(x if x.ndim == 1 else x.mean(1))
        act = a > a.max() * 0.05
        x = x * (SPEECH_RMS / (np.sqrt(np.mean((x if x.ndim == 1 else x.mean(1))[act] ** 2)) + 1e-9))
    x = x * db(gain_db)
    if x.ndim == 1:
        x = pan(x, p or 0.0)
    i = int(at * SR)
    j = min(N, i + len(x))
    if j > i:
        buf[i:j] += x[: j - i]


def fade(x, a=0.01, b=0.03):
    x = x.copy()
    na, nb = int(a * SR), int(b * SR)
    ramp = lambda n: np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    if na:
        x[:na] = (x[:na].T * ramp(na)).T
    if nb:
        x[-nb:] = (x[-nb:].T * ramp(nb)[::-1]).T
    return x


def lufs_gain(x, target):
    """Gain (dB) to bring a clip to a target integrated loudness (ffmpeg ebur128)."""
    tmp = HERE / "_lvl.wav"
    write(tmp, x if x.ndim == 2 else np.stack([x, x], 1))
    o = subprocess.run(["ffmpeg", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    tmp.unlink()
    return target - float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", str(x.shape[1]), "-i", "-",
                    "-c:a", "pcm_s24le", str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def onsets(m, thr=0.25, gap=0.35):
    e = np.convolve(np.abs(m), np.ones(480) / 480, "same")
    e /= e.max() + 1e-9
    out, last = [], -1e9
    for i in np.flatnonzero((e[1:] > thr) & (e[:-1] <= thr)):
        if (i - last) / SR > gap:
            out.append(i / SR)
            last = i
    return out


def peak_ctl(x, ceil, att=0.002, rel=0.08):
    """Stem peak control (lookahead-free, smooth): gain rides peaks above ceil (linear) down, quick in, slow out."""
    from scipy.ndimage import maximum_filter1d
    a = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    pk = maximum_filter1d(a, int(att * SR) * 2 + 1)
    g = np.minimum(1.0, ceil / (pk + 1e-9))
    k = np.exp(-1 / (rel * SR))
    out = np.empty_like(g); cur = 1.0
    for i in range(len(g)):  # one-pole release, instant attack (the max filter gives the lookahead)
        cur = g[i] if g[i] < cur else g[i] + (cur - g[i]) * k
        out[i] = cur
    return (x.T * out).T if x.ndim == 2 else x * out


def small_ir(rt60=0.35, pre=0.008, seed=3):
    """Outdoor slap off the house wall and gate: short, sparse, dark."""
    rng = np.random.default_rng(seed)
    n = int(rt60 * SR)
    ir = rng.standard_normal(n) * np.exp(-6.91 * np.arange(n) / n)
    ir = filt(ir, "lowpass", 3500)
    ir = np.r_[np.zeros(int(pre * SR)), ir]
    for d, g in [(0.011, 0.5), (0.019, 0.35), (0.031, 0.25)]:
        ir[int(d * SR)] += g
    return ir / np.sqrt(np.sum(ir ** 2))


# ---------------------------------------------------------------- VOICES
voice = np.zeros((N, 2), np.float32)
IR = small_ir()
line_info = []
SPEECH_LUFS = -18.0  # each line levelled here before the final gain (phrase spread under 2 LU)
for fid, at, p, trim, who, text in LINES:
    src = HERE / (A.line if fid == "03-him" else f"voice/{fid}.wav")
    m = load(src, mono=True)
    lead = np.argmax(np.abs(m) > 0.01) / SR  # where the voice starts inside the file
    if fid == "03-him" and HIM_PAUSE:
        m = stretch_pause(m)
    m = filt(m, "highpass", 80)
    if fid == "03-him" and A.soften:
        m = filt(m, "lowpass", 7000)
        trim -= A.soften
    g = lufs_gain(m, SPEECH_LUFS) + trim
    m = m * db(g)
    wet = signal.fftconvolve(m, IR)[: len(m)] * db(-19)
    st = pan(m, p) + pan(wet, -p * 0.5)
    at = T(at)
    start = at - lead
    place(voice, st, start, real=True)
    line_info.append({"id": fid, "speaker": who, "text": text, "file": str(src.relative_to(HERE)),
                      "start": round(start, 3), "voice_on": round(at, 3), "end": round(start + len(m) / SR, 3)})

# his breaths and held-in crying: his own voice (ElevenLabs BETA, non-verbal take), cut into events
BR = HERE / "breath"
# Round 3 (Sourabh): he is strong; before his knees no shaky gasps or crying sounds, only one held breath and one
# slow, controlled exhale; the only cry is a short, held-in one after the tear lands on his hand
breaths = [  # (file, at, dB vs speech level, pan)
]
for f, at, gdb, p in breaths:
    m = load(BR / f, mono=True)
    m = filt(m, "highpass", 90) * db(lufs_gain(m, SPEECH_LUFS) + gdb)
    place(voice, fade(pan(m, p), 0.02, 0.06), at)
# the cry: only after the tear lands (41.4): two or three quiet, held-in catches and a long uneven exhale, low and short
# Round 5 (Sourabh): much smaller, "people should not actively know he is crying; his body tells it": one low,
# held-in catch and one quiet uneven exhale (two pieces of the cry take), darkened to sound inward, at about the
# rain's own level in the close shot
if A.cry != "none":
    cry = load(HERE / A.cry, mono=True)
    catch = fade(cry[int(0.15 * SR):int(0.58 * SR)], 0.02, 0.12)
    exhale = fade(cry[int(3.22 * SR):int(3.90 * SR)], 0.06, 0.3)
    small = np.r_[catch, np.zeros(int(0.45 * SR), np.float32), exhale * db(-3)]
    small = filt(filt(small, "highpass", 90), "lowpass", 2200)
    small = small * db(lufs_gain(small, SPEECH_LUFS) - 33)
    place(voice, pan(small, -0.05), 41.55)

# ---------------------------------------------------------------- RAIN (all unlooped stretches of long recordings)
# BED: steady city rain, wide, the whole lane
bed = fit(load(SRC / "fs-217236_4054839.mp3", start=31.0, dur=END + TAIL + 1))
bed = bed * db(lufs_gain(bed, SPEECH_LUFS))  # every layer at speech level first; envelopes are dB vs speech
bed = (bed.T * drift(11, 1.2, 6.0)).T
bed_after = filt(bed, "highpass", 220)  # colder: a little less low end once she has gone
cold = np.clip((t - T(28.3)) / 2.0, 0, 1)
bed = (bed.T * (1 - cold)).T + (bed_after.T * cold).T
bed = width(bed, np.interp(t, [0, T(36.4), T(38.4), END], [0.9, 0.9, 1.4, 1.4]))  # wider when he is alone
# from the melody on, the world recedes (Thom): a gentle high cut on the bed
bed_far = filt(bed, "lowpass", 5000)
recede = np.clip((t - T(30.9)) / 3.0, 0, 1)
bed = (bed.T * (1 - recede)).T + (bed_far.T * recede).T
# levels are dB vs speech. Final fix (Sourabh, 2026-11-16: "a sudden change in the rain at 0:12, make the rain even"):
# no ducks under the lines any more (the words stay clear over the half-level rain); only slow changes over seconds
bed_g = env([(0, -17), (25.4, -17), (30.6, -18), (36.4, -20), (BOARD_END, -21)], 0.2)

# GROUND: close splats on the lane around his feet (the detail that thins after she goes)
grd = fit(load(SRC / "fs-673481_1661766.mp3", start=30.0, dur=END + TAIL + 1))
grd = grd * db(lufs_gain(grd, SPEECH_LUFS))
grd = (grd.T * drift(23, 2.0, 5.0)).T
grd_g = env([(0, -23), (25.4, -23), (36.4, -30), (BOARD_END, -32)], 0.2)

# GUTTER: the downpipe by his gate (picture left), a steady wet trickle, his side of the frame
gut = load(SRC / "fs-465698_4995514.mp3", start=60.0, dur=END + TAIL + 1)
gut = fit(width(gut, 0.4))
gut = gut * db(lufs_gain(gut, SPEECH_LUFS))
gut = (gut.T * drift(37, 2.5, 4.0)).T
gut = gut * np.array([db(0), db(-7)], np.float32)  # left-leaning: his gate is picture left
gut_g = env([(0, -25), (32.0, -25), (36.4, -28), (BOARD_END, -30)], 0.2)

# UMBRELLA: rain drumming on her canopy, frame right; follows her until she is gone
umb = fit(load(SRC / "fs-616617_97550.mp3", start=12.0, dur=END + TAIL + 1))
umb = umb * db(lufs_gain(umb, SPEECH_LUFS))
umb = (umb.T * drift(41, 1.0, 5.0)).T
umb_pan_r = np.interp(t, [0, T(25.4), T(29.6)], [0.35, 0.35, 0.95])  # moves off right as she leaves
umb_mono = umb.mean(1)
umb_lp_far = filt(umb_mono, "lowpass", 1800)
far = np.clip((t - T(25.9)) / 3.0, 0, 1)
umb_mono = umb_mono * (1 - far) + umb_lp_far * far
a = (umb_pan_r + 1) * np.pi / 4
umb = np.stack([umb_mono * np.cos(a), umb_mono * np.sin(a)], 1) * 1.2
umb_g = env([(0, -16), (25.4, -16), (29.6, -60), (BOARD_END, -80)], 0.2)  # steady while she is there; fades as she walks off

RAIN_REL = -9.0  # one knob for the whole rain vs speech; round 3: half of round 2 (-6 dB), heard but never the focus
rain = ((bed.T * bed_g).T + (grd.T * grd_g).T + (gut.T * gut_g).T + (umb.T * umb_g).T) * db(RAIN_REL)
rain = (rain.T * env([(0, -2.0), (22.7, -2.0), (26.0, 0.0), (BOARD_END, 0.0)], 0.2)).T  # 2 dB lower in the dialogue, slow 3 s return

# Round 6 (Sourabh): the muffle after 'Ab mann badal gaya' and its snap back are removed ("it disturbs the flow");
# the rain stays steady there.
# past the cut: the rain is heard from inside the bedroom (Scene 2's world), then the preview stops
indoor = filt(rain, "lowpass", 1200, order=4) * db(-10)
k_in = np.interp(t, [0, END - 0.04, END + 0.04, N / SR], [0, 0, 1, 1])
rain = (rain.T * (1 - k_in)).T + (indoor.T * k_in).T

# ---------------------------------------------------------------- FOLEY (sparse, each on a seen cause)
fx = np.zeros((N, 2), np.float32)
SPEECH_RMS = np.sqrt(np.mean(voice[np.abs(voice.mean(1)) > 0.003].mean(1) ** 2))

# (the shrug patter at S1-04s was removed in the final fix: a ~10 dB burst over the rain)

# her exit: a few soft wet steps going off right, the puddle step the clearest (S1-05j)
st_src = load(SRC / "fs-638843_1661766.mp3", mono=True)  # boots in rain on a wet road
steps = [fade(st_src[int((o - 0.03) * SR): int((o + 0.40) * SR)], 0.005, 0.12) for o in (16.75, 17.38, 18.11, 8.74, 10.70)]
pud = load(SRC / "fs-207139_2568776.mp3", mono=True)
pud = fade(pud[int(0.96 * SR): int(1.6 * SR)], 0.004, 0.2)  # the one puddle step
step_plan = [(25.75, -16, 0.45, 2600), (26.40, -18, 0.55, 2200), (26.98, -19, 0.62, 2000),
             (27.55, -9, 0.55, 6000),  # the puddle step on his reflection (seen)
             (28.15, -22, 0.75, 1500), (28.75, -27, 0.85, 1100)]
for k, (at, gdb, p, lp) in enumerate(step_plan):
    s = pud if k == 3 else steps[[0, 1, 2, 2, 3, 4][k]]
    place(fx, filt(s, "lowpass", lp), at, gdb, p, norm=True)

# S1-05p: drips off his knuckles, close, after the focus change
drip = load(SRC / "fs-546279_4937681.mp3", mono=True)
drip = fade(drip, 0.002, 0.05)
for at, gdb in [(30.05, -20), (30.42, -23)]:
    place(fx, drip, at, gdb, -0.25, norm=True)

# S1-07i1: his knee into the puddle: a soft wet thud and a small splash
sp = load(SRC / "fs-506526_10890814.mp3", mono=True)
splash = fade(sp[int(0.27 * SR): int(0.95 * SR)], 0.003, 0.25)
rng = np.random.default_rng(5)
thud = rng.standard_normal(int(0.12 * SR)).astype(np.float32)
thud = filt(thud, "lowpass", 160, 4) * np.exp(-np.arange(len(thud)) / (0.03 * SR))
thud = thud / np.abs(thud).max()
place(fx, thud, 35.60, -12, -0.15, norm=True)
place(fx, filt(splash, "lowpass", 7000), 35.61, -9, -0.15, norm=True)

# S1-08d: the tear lands on the back of his hand: a tiny, intimate tick, almost nothing
tear = load(SRC / "fs-667386_14357477.mp3", mono=True)
tear = fade(filt(filt(tear, "lowpass", 3000), "highpass", 400), 0.002, 0.05)
if not A.no_tear:
    place(fx, tear, 41.40, -27, 0.0, norm=True)

# S1-08i2: a drop into the puddle by his knee
plip = load(SRC / "fs-166325_2104797.mp3", mono=True)
place(fx, fade(filt(plip, "lowpass", 6000), 0.002, 0.1), 44.05, -20, 0.2, norm=True)

# ---------------------------------------------------------------- MUSIC (optional; real, human-made tracks)
# A plan (JSON) places sections of one track at REAL times (seconds in this mix) and gives its gain curve in real time,
# dB vs speech level (the music is first levelled to speech loudness over what is used). Main shape (Sourabh's brief,
# 2026-11-16): nothing under any line; a soft entry right after her last line; it grows as she leaves; about 1 s of thin
# before the knee splash (the splash lands dry); fullest just after the tear drop but under his small cry; it carries
# past the cut and rings out. The rain steps down a little once the music leads ("rain_trim").
music = np.zeros((N, 2), np.float32)
plan = None if A.music == "none" else json.loads((HERE / A.music).read_text())
if plan:
    for sg in plan["segments"]:
        x = load(HERE / plan["file"], start=sg["from"], dur=sg["to"] - sg["from"])
        x = fade(x, sg.get("fade_in", 2.0), sg.get("fade_out", 2.5))
        place(music, x, sg["at"], real=True)
    used = np.abs(music).max(1) > 1e-6
    music = music * db(lufs_gain(music[used], SPEECH_LUFS))
    kt, kv = zip(*([(0.0, -90.0)] + [tuple(k) for k in plan["env"]] + [(N / SR, plan["env"][-1][1])]))
    music = (music.T * db(np.interp(t, kt, kv))).T
    if TAIL:  # the ring-out past the cut fades over its last 3 s
        nf = int(min(3.0, TAIL) * SR)
        music[-nf:] *= (np.cos(np.linspace(0, np.pi / 2, nf)) ** 2)[:, None]
    if plan.get("rain_trim"):
        rt, rv = zip(*([(0.0, 0.0)] + [tuple(k) for k in plan["rain_trim"]]))
        rain = (rain.T * db(np.interp(t, rt, rv))).T

# ---------------------------------------------------------------- BUS
# stem peak control before the bus (sound-mix: tame loud hits on their stems, light voice compression ~3 dB)
vr = np.sqrt(np.mean(voice[np.abs(voice.mean(1)) > 0.003] ** 2))
_vc = HERE / "_vc.wav"
write(_vc, voice)
_thr = 20 * np.log10(vr) + 2.0  # light compression: only the loud syllables, about 3 dB at most
voice = np.frombuffer(subprocess.run(
    ["ffmpeg", "-v", "error", "-i", str(_vc), "-af", f"acompressor=threshold={_thr:.1f}dB:ratio=3:attack=4:release=90:knee=4",
     "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
_vc.unlink()
voice = peak_ctl(voice, vr * db(13.0), 0.002, 0.06)  # only the sharpest consonant peaks; the bus limiter does the rest
rain = peak_ctl(rain, vr * db(6.0), 0.002, 0.12)      # only the odd hard splat
SPEECH_GAIN = 0.0
if TAIL:
    rain[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None] ** 2  # the preview stops after the ring-out
mix = voice + rain + fx + music
mix[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]  # no click at the very start
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
sdir = HERE / ("stems" if MAIN else f"stems-{A.out}")
for name, x in [("voice", voice), ("rain", rain), ("fx", fx), ("music", music)]:
    write(sdir / f"{name}.wav", x)
pre = sdir / "_premix.wav"
write(pre, mix)

# loudness: lines land near -14 LUFS short-term; whole scene limited at -1.9 dBFS (4x oversampled)
o = subprocess.run(["ffmpeg", "-i", str(pre), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
pI = float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
pS = max(float(x) for x in re.findall(r" S:\s*(-?[\d.]+)", o) if float(x) > -70)
pk = 20 * np.log10(np.abs(mix).max())
gain = min(-14.0 - pI, -10.5 - pS, (-1.9 + 3.0) - pk)  # pre-limiter peak at most 3 dB over the ceiling
if A.out != "S1-mix" and (HERE / "timing.json").exists():  # alternates: same master gain as the main mix
    gain = json.loads((HERE / "timing.json").read_text()).get("master_gain_db", gain)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                f"aresample=48000", "-c:a", "pcm_s24le", str(HERE / f"{A.out}.wav")], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / f"{A.out}.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                str(HERE / f"{A.out}.mp3")], check=True)

real_beats = {k: ([round(T(x), 3) for x in v] if isinstance(v, list) else round(T(v), 3)) for k, v in BEATS.items()}
timing = {"scene": "Thoda Waqt S1", "total": round(END, 3), "file_length": round(N / SR, 3), "shift_after_his_line": D, "dialogue_gaps": [{"from": round(T(x), 3) if False else round(squeeze(x0), 3), "to": round(squeeze(x1), 3), "length": n} for (x0, x1, n), x in zip(GAPS, range(len(GAPS)))],
          "sample_rate": SR, "master_gain_db": round(gain, 2), "line": A.line, "cry": A.cry, "music": A.music,
          "lines": line_info, "beats": real_beats, "cuts": [{"id": c, "start": round(T(s), 3)} for c, s in CUTS],
          "note": "Real times in seconds from the scene start (after the round-2 shift). voice_on = first sound of the "
                  "words. total = the cut to Scene 2; the file runs on with the music ring-out (a preview of the carry "
                  "into Scene 2). Picture follows this."}
if MAIN:
    (HERE / "timing.json").write_text(json.dumps(timing, indent=1))
else:
    (sdir / "timing.json").write_text(json.dumps(timing, indent=1))
print(json.dumps(line_info, indent=1))
print("master gain", round(gain, 2), "dB")
