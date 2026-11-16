"""Thoda Waqt, Scene 2 (next morning with Mother): the complete scene audio, versions A and B, and the joins.

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2.py
Out:  S2-FINAL-A.wav/.mp3 (Scene 1's music ring-out only), S2-FINAL-B.wav/.mp3 (the same track continued softly, a
      small swell on his head to her shoulder), S1S2-join-A.mp3 / -B.mp3 (Scene 1's last 8 s into Scene 2),
      stems-A/, stems-B/, timing.json (the timing master for the picture).

The scene (brief AUDIO-BRIEF-S2.md, Sourabh's additions): 6 to 7 am, hours after the breakup; the rain is ALMOST
over: thin drizzle and drips heard through the window (picture left), soft day life far away. HARD match cut in:
Scene 1's night rain stops on the cut (the join has only a 10 ms de-click), the morning room starts on the cut; only
the music ring-out carries across. Sad mode: small, close sounds; nothing new in the cleared beats (no answer, the
two-second silence, the settled hold). Every time below is seconds from the cut; timing.json follows this file.
Levels: every source is first levelled to speech loudness (SPEECH_LUFS), gains are dB vs speech. The same master
gain and limiter as Scene 1 (audio/S1/timing.json master_gain_db), so speech is level across the join.
Sources and licences: CREDITS.md. Sound sheet: SOUND.md.
"""
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "S1"
SRC = HERE / "sfx" / "src"
SR = 48000
SPEECH_LUFS = -18.0
MASTER_DB = json.loads((S1 / "timing.json").read_text())["master_gain_db"]  # 11.42, Scene 1's
S1_CUT = json.loads((S1 / "timing.json").read_text())["total"]  # 34.67
TAKE = "takes/mummy-D.wav"  # Mother's line (takes.json: why D)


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
    return np.stack([m * np.cos(a), m * np.sin(a)], 1)


def lufs(x):
    tmp = HERE / "_lvl.wav"
    write(tmp, x if x.ndim == 2 else np.stack([x, x], 1))
    o = subprocess.run(["ffmpeg", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    tmp.unlink()
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def to_speech(x):
    """Level a clip to speech loudness (integrated), so a gain reads as dB vs speech."""
    return x * db(SPEECH_LUFS - lufs(x))


def active_rms(m):
    a = np.abs(m)
    return np.sqrt(np.mean(m[a > a.max() * 0.05] ** 2)) + 1e-9


def make_ir(rt60=0.4, seed=7, tone=5000):
    """The bedroom: small, soft (bed, curtains), RT60 about 0.4 s, a few early reflections."""
    rng = np.random.default_rng(seed)
    n = int(rt60 * SR)
    ir = rng.standard_normal(n) * np.exp(-6.91 * np.arange(n) / n)
    ir = filt(ir, "lowpass", tone)
    ir = np.r_[np.zeros(int(0.006 * SR)), ir]
    for d, g in [(0.009, 0.45), (0.014, 0.3), (0.023, 0.22)]:
        ir[int(d * SR)] += g
    return (ir / np.sqrt(np.sum(ir ** 2))).astype(np.float32)


IR = make_ir()


def room(m, wet_db, p, dry_db=0.0):
    """A mono close sound into the bedroom: dry + the same small room on everything (one space)."""
    wet = signal.fftconvolve(m, IR)[: len(m)].astype(np.float32) * db(wet_db)
    return pan(m * db(dry_db), p) + pan(wet, -p * 0.4)


# ================================================================ Mother's line: its length sets the clock
line = load(HERE / TAKE, mono=True)
thr = np.abs(line).max() * 0.02
L_ON = np.argmax(np.abs(line) > thr) / SR
L_OFF = (len(line) - np.argmax(np.abs(line[::-1]) > thr)) / SR
VOICE_ON = 5.70                      # her first word (brief ~5.7)
LINE_END = VOICE_ON + (L_OFF - L_ON)  # audible end
NO_ANSWER = 0.85                     # rain only, nothing moves (S2-SECTIONS: 0.8 s)
TURN = round(LINE_END + NO_ANSWER, 3)  # cloth as he turns = the cut to S2-12 (cut on action)
D = TURN - 8.2                       # everything after the turn moves by the line's real length (brief clock)


def S(t):
    """Brief clock to real clock: times after his turn move by D."""
    return round(t + D if t >= 8.2 else t, 3)


BEATS = {
    "match_cut": 0.0, "far_crow": 0.95, "her_steps_outside": [2.40, 2.85, 3.28, 3.70], "steps_stop_outside": 3.70,
    "latch": 4.40, "door_half_hinge": [4.52, 5.30], "her_line": VOICE_ON, "her_line_end": round(LINE_END, 3),
    "no_answer": [round(LINE_END, 3), TURN], "his_turn": TURN, "his_breath_held": S(10.2), "her_face": S(12.8),
    "door_full_open": S(14.1), "door_full_bangle": S(14.32), "her_first_step_in": S(14.6),
    "her_steps_in": [S(14.6), S(15.15), S(15.68), S(16.18)], "she_sits": S(16.7),
    "silence": [S(17.1), S(19.1)], "hand_lifts": S(19.1), "fingers_let_go": S(20.1),
    "s2_15_breath": S(21.45), "swallow": S(22.55), "head_to_shoulder": S(24.3),
    "catch_1": S(24.95), "catch_2": S(25.75), "her_breath": S(26.5), "settled_hold": [S(26.4), S(30.6)],
    "scene_end": S(30.6),
}
CUTS = [("S2-11", 0.0), ("S2-12", TURN), ("S2-13", S(12.8)), ("S2-14", S(15.9)), ("S2-15", S(21.1)),
        ("S2-16", S(23.9))]
END = BEATS["scene_end"]
N = int(round(END * SR))
t = np.arange(N) / SR
B = BEATS


def place(buf, x, at, gain_db=0.0, p=None):
    x = x * db(gain_db)
    if x.ndim == 1:
        x = pan(x, p or 0.0)
    i = int(round(at * SR))
    j = min(N, i + len(x))
    if j > i:
        buf[i:j] += x[: j - i]


def env(points, smooth=0.0):
    ts, ds = zip(*points)
    g = db(np.interp(t, ts, ds))
    if smooth:
        k = int(smooth * SR)
        g = np.convolve(g, np.ones(k) / k, mode="same")
    return g


def drift(seed, depth_db=1.5, period=6.0):
    rng = np.random.default_rng(seed)
    kt = np.arange(0, END + period, period / 3)
    return db(np.interp(t, kt, rng.uniform(-depth_db, depth_db, len(kt))))


# ================================================================ VOICES (her line; his breaths, swallow, catches)
voice = np.zeros((N, 2), np.float32)
# Mother from the doorway (picture right), a little off-mic: a touch darker, the room's small echo louder than close
m = filt(line, "highpass", 90)
m = filt(m, "lowpass", 7500)
m = to_speech(m)
SPEECH_RMS = active_rms(m * db(-2.5))  # the reference 'speech' level (Scene 1's close lines sit here)
LINE_TRIM = -4.5  # measured: at the reference she was 3 dB over Scene 1's lines; from the doorway she sits ~1.5 dB under them
place(voice, room(m, -13.0, 0.35, dry_db=-2.5 + LINE_TRIM), VOICE_ON - L_ON)

BR = HERE / "breath"


def nonverbal(path, a, b, lp=None, hp=90, fi=0.03, fo=0.12):
    x = load(path, mono=True)[int(a * SR):int(b * SR)]
    x = filt(x, "highpass", hp)
    if lp:
        x = filt(x, "lowpass", lp)
    x = fade(x, fi, fo)
    return x * (SPEECH_RMS / active_rms(x))  # active part at speech RMS: gain = dB vs speech


# his one breath in through the nose, held (S2-12): in1.mp3 first piece (0.0 to 0.6 s, AST: snort/gasp = nasal in)
br_in = nonverbal(BR / "in1.mp3", 0.0, 0.62, lp=6000, fi=0.05, fo=0.1)
place(voice, room(br_in, -22, -0.05), B["his_breath_held"], -24)
# S2-15: a smaller held breath and one swallow (sw1.mp3 0.0 to 0.32 s: the throat click, not the sigh after it)
place(voice, room(br_in * db(-2), -22, -0.05), B["s2_15_breath"], -28)
sw = nonverbal(BR / "sw1.mp3", 0.0, 0.32, lp=4000, fi=0.01, fo=0.08)
place(voice, room(sw, -24, -0.05), B["swallow"], -20)
# S2-16: one or two small held-in catches muffled into her shoulder: Scene 1's approved cry take (same voice),
# the same two catches Scene 1 used, darker (lowpass 1500: his mouth is in her sari) and short
cry = HERE.parent / "S1" / "voice" / "cry.wav"
c1 = nonverbal(cry, 0.15, 0.58, lp=1500, fi=0.02, fo=0.12)
c2 = nonverbal(cry, 0.95, 1.50, lp=1400, fi=0.02, fo=0.15)
place(voice, room(c1, -24, 0.0), B["catch_1"], -20)
place(voice, room(c2, -24, 0.0), B["catch_2"], -22)
# her one slow, calm breath out over him (mum-exhale1 0.35 to 1.35 s), very soft
mb = nonverbal(BR / "mum-exhale1.mp3", 0.35, 1.35, lp=5000, fi=0.08, fo=0.3)
place(voice, room(mb, -20, 0.15), B["her_breath"], -27)

# ================================================================ THE MORNING (nothing loops; every bed one stretch)
# DRIZZLE: the light shower dwindled to drips, recorded from inside a bedroom with the window open (844678, 148 s on)
drz = load(SRC / "fs-844678_12896641.mp3", start=148.0, dur=END + 1)[:N]
drz = to_speech(filt(drz, "highpass", 120))
drz = filt(drz, "lowpass", 6500)
drz = (drz.T * drift(5, 1.2, 6.0)).T * np.array([db(0), db(-5)], np.float32)  # the window is picture left
# DRIPS: eaves and roof drips after rain, faint birds far in it (637774, 2 s on): the interesting layer, left of centre
drp = load(SRC / "fs-637774_612689.mp3", start=2.0, dur=END + 1)[:N]
drp = to_speech(filt(drp, "highpass", 200))
drp = filt(drp, "lowpass", 5500)  # through the window: a light top cut, never muffled
drp = (drp.T * drift(9, 2.0, 4.5)).T * np.array([db(0), db(-7)], np.float32)
# ROOM: the faint air of a quiet room (seeded, dark, never a hum: slow random level)
rng = np.random.default_rng(3)
air = filt(rng.standard_normal((N, 2)).astype(np.float32), "lowpass", 900)
air = filt(air, "highpass", 60)
air = to_speech(air)

ROOM_REL = 0.0  # one knob for the whole morning vs speech
amb = (drz.T * (db(-32) * env([(0, 0), (END, 0)]))).T + (drp.T * db(-26.5)).T + (air.T * (db(-46) * drift(13, 2, 5))).T
# the bed swells a touch in the long wordless stretches and thins a little under her line (slow, never a step)
amb = (amb.T * env([(0, 0.0), (4.9, 0.0), (5.5, -3.0), (LINE_END + 0.3, -3.0), (LINE_END + 1.0, 0.0), (END, 0.0)],
                   0.3)).T * db(ROOM_REL)
# one far crow on the cut: "it is morning" lands at once (Jaipur balcony morning, 508976 at 63 s), far and small
crow = load(SRC / "fs-508976_3662372.mp3", start=63.0, dur=1.0, mono=True)
crow = fade(filt(filt(crow, "highpass", 700), "lowpass", 3200), 0.05, 0.25)
crow = crow * (SPEECH_RMS / active_rms(crow))
place(amb, crow, B["far_crow"], -33, -0.55)
# the cut itself: the room is there from the first sample (the join file carries the 10 ms de-click)

# ================================================================ FOLEY (filled in once the clips are chosen)
fx = np.zeros((N, 2), np.float32)
exec((HERE / "foley.py").read_text())  # places her steps, bangles, latch, hinge, bed, cloth (needs B, place, ...)

# ================================================================ MUSIC
# Scene 1's music stem (pre-master, same scale) past the cut: its ring-out, already faded to silence by 5.0 s
s1m = load(S1 / "stems-music-06-ref-snehithane-PRIVATE-trim" / "music.wav", start=S1_CUT)
ring = np.zeros((N, 2), np.float32)
ring[:min(N, len(s1m))] = s1m[:N]
TRACK = S1 / "music-cands" / "11-ref-harrykehl-PRIVATE.wav"
# B: the same track re-enters softly from its opening as she comes in; its own swell (track 9.5 s) lands on his head
# going to her shoulder, its own fall and drop-out (track 10 to 15.5 s) fall on the settled hold
T0 = round(B["head_to_shoulder"] - 9.45, 3)
mus = load(TRACK, start=0.0, dur=END - T0)
mus = fade(mus, 3.0, 0.5)
mB = np.zeros((N, 2), np.float32)
mB[int(T0 * SR):int(T0 * SR) + len(mus)] = mus[:N - int(T0 * SR)]
mB = to_speech(mB)
mB = (mB.T * env([(0, -90), (T0, -90), (T0 + 0.01, -24), (B["she_sits"], -23.5), (B["hand_lifts"], -22),
                   (B["head_to_shoulder"] - 1.5, -20), (B["head_to_shoulder"] + 0.3, -18.5), (END, -18.5)], 0.4)).T
# make room for his catches in the music's 900 to 2400 Hz (as Scene 1)
band = filt(filt(mB, "highpass", 900), "lowpass", 2400)
w = np.zeros(N)
for a in (B["catch_1"], B["catch_2"]):
    w[int((a - 0.1) * SR):int((a + 0.6) * SR)] = 1.0
w = np.convolve(w, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
mB = mB - (band.T * w * (1 - db(-8))).T
music = {"A": ring, "B": ring + mB}


# ================================================================ BUS (Scene 1's chain and master gain)
def peak_ctl(x, ceil, att=0.002, rel=0.08):
    from scipy.ndimage import maximum_filter1d
    a = np.abs(x).max(1)
    pk = maximum_filter1d(a, int(att * SR) * 2 + 1)
    g = np.minimum(1.0, ceil / (pk + 1e-9))
    k = np.exp(-1 / (rel * SR))
    out = np.empty_like(g)
    cur = 1.0
    for i in range(len(g)):
        cur = g[i] if g[i] < cur else g[i] + (cur - g[i]) * k
        out[i] = cur
    return (x.T * out).T


fx = peak_ctl(fx, SPEECH_RMS * db(6.0))
timing_out = {}
for ver in ["A", "B"]:
    mix = voice + amb + fx + music[ver]
    mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    sd = HERE / f"stems-{ver}"
    for name, x in [("voice", voice), ("room", amb), ("fx", fx), ("music", music[ver])]:
        write(sd / f"{name}.wav", x)
    pre = sd / "_premix.wav"
    write(pre, mix)
    out = HERE / f"S2-FINAL-{ver}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                    "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
    pre.unlink()
    # the join: Scene 1's final up to its cut, then Scene 2 (10 ms equal-power de-click at the cut, no audible fade)
    s1 = load(S1 / "S1-FINAL-snehithane.wav")
    c = int(round(S1_CUT * SR))
    n = int(0.010 * SR)
    s1 = s1[c - int(8.0 * SR) - n // 2:c + n // 2]  # 8 s before the cut, plus 5 ms past it
    s2 = load(out)
    s2 = np.concatenate([s2[:n // 2][::-1] * 0, s2])  # Scene 2 starts 5 ms before the cut (its first 5 ms ramp in)
    u = np.linspace(0, 1, n)[:, None]
    j = np.concatenate([s1[:-n], s1[-n:] * np.cos(u * np.pi / 2) + s2[:n] * np.sin(u * np.pi / 2), s2[n:]])
    write(HERE / "_join.wav", j)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "_join.wav"), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(HERE / f"S1S2-join-{ver}.mp3")], check=True)
    (HERE / "_join.wav").unlink()
    # the scene alone starts mid-note (the ring-out): a 5 ms ramp so the file never clicks when played on its own
    s2 = load(out)
    s2[:240] *= np.linspace(0, 1, 240)[:, None]
    write(out, s2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(out.with_suffix(".mp3"))], check=True)

timing = {
    "scene": "Thoda Waqt S2", "total": round(END, 3), "sample_rate": SR, "master_gain_db": MASTER_DB,
    "join": f"Scene 1 cuts at {S1_CUT} s (audio/S1/timing.json); Scene 2 time 0.0 = that cut",
    "lines": [{"id": "01-mummy", "speaker": "MUMMY", "text": "Raat bhar soya nahi?", "file": TAKE,
               "voice_on": VOICE_ON, "end": round(LINE_END, 3)}],
    "beats": B, "cuts": [{"id": c, "start": round(s, 3)} for c, s in CUTS],
    "music": {"A": "Scene 1's ring-out only, silent from 5.0 s",
              "B": f"ring-out to 5.0 s; the same track from its opening at {T0} s, swell on head_to_shoulder, its own "
                   "drop-out on the settled hold"},
    "note": "Real seconds from the match cut. Picture follows this. Brief clock + "
            f"{round(D, 3)} s after his turn (her line's real length).",
}
(HERE / "timing.json").write_text(json.dumps(timing, indent=1))
print(json.dumps({"END": END, "line": [VOICE_ON, round(LINE_END, 3)], "turn": TURN, "D": round(D, 3), "T0": T0}))
