"""Reel 13 "Poora", second half sound (S456-SOUND-BRIEF.md, 2026-12-02): Scenes 4, 5, 6 as one piece on the lead's
clock (s456anim/timing-s456.json, 48.5 s), continuing the first half (media/half1, 81.0 s since fix 2) sample for sample.

Scene 4 0.0-21.43 classroom, day three, dry gold (fan, far chatter, sparrows and one far crow outside the window, no
rain), the third lid lift. Scene 5 21.43-30.5 dark kitchen before dawn, no words: the clock close, the knob click, the
gas whoosh and hiss, a soft sizzle, the flip, under the music's rise. Scene 6 30.5-48.5 classroom: his three lines over
a quiet room, the music carries the end; no end card, so the piece ends on the wide with a soft music tail.

Continuity with the first half:
- Music: the same read of "At Rest" (Kevin MacLeod, CC BY 4.0, PLACEHOLDER) from source 0.70 s, the same swell
  flattening and level maths as build_half1.py, computed over the whole reel, so half time 0.0 = reel 81.0 runs on
  sample for sample. The envelope starts at the first half's last value (-8.5 dB vs speech). Only lowerings, slow.
- Kitchen beds: the Scene 3 kitchen beds (rain through the wall and the door, the burner, the second sizzle) are
  rebuilt exactly as build_half1.py made them and run on past 81.0, fading out across the white dissolve (0.0-0.35).
- Levels: every line levelled to SPEECH (-20) and the whole half gained so speech lands at SPEECH_OUT (-11.2), as the
  first half; stems are post-gain (like HALF1 stems); one limiter, the same settings.

Writes media/half2/HALF2-mix.wav (48 kHz, 24-bit), HALF2-mix.mp3, stems/HALF2-{voice,fx,amb,music,premaster}.wav,
cues.json; media/full/FULL-mix.wav (+mp3) = HALF1 premaster + HALF2 premaster through one limiter.
Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy/sound/half2/build_half2.py
"""
import json, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

P = Path("projects/reel13-story-copy")
OUT = P / "media/half2"; ST = OUT / "stems"; ST.mkdir(parents=True, exist_ok=True)
FULL = P / "media/full"; FULL.mkdir(parents=True, exist_ok=True)
FS1 = P / "media/s1/src/freesound"; FS2 = P / "media/s2/src/freesound"; FS3 = P / "media/s3/src/freesound"
FSH = P / "media/half2/src/freesound"; MU = P / "media/s1/src/music"
SR = 48000
H1DUR = 81.0; DUR = 48.5; N = int(SR * DUR); NH1 = int(SR * H1DUR)
S4, S5, S6 = 0.0, 21.43, 30.5                     # scene starts (half time)
SPEECH = -20.0; HIT_PEAK = -2.5; SPEECH_OUT = -11.2
LIM = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000"
LAT = int(0.001 * SR)
TIMING = json.load(open(P / "s456anim/timing-s456.json"))
assert abs(TIMING["total"] - DUR) < 1e-6


# ---------- helpers (as build_half1.py) ----------
def load(f, ss=0.0, t=None, ch=2):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}"] + (["-t", f"{t:.4f}"] if t else []) + \
          ["-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    return x.reshape(-1, ch)


def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-ar", str(SR),
                        "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        y, _ = sf.read(f"{d}/o.wav", always_2d=True)
    y = y[:len(x)]
    return np.pad(y, ((0, len(x) - len(y)), (0, 0)))


def kw(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def lufs(x, gated=True):
    y = kw(x); blk, hop = int(0.4 * SR), int(0.1 * SR)
    ms = np.array([(y[i:i + blk] ** 2).mean(0).sum() for i in range(0, max(1, len(y) - blk + 1), hop)])
    l = -0.691 + 10 * np.log10(ms + 1e-12)
    if not gated: return float(-0.691 + 10 * np.log10(ms.mean() + 1e-12))
    ms = ms[l > -70]
    if not len(ms): return -99.0
    rel = -0.691 + 10 * np.log10(ms.mean()) - 10
    ms2 = ms[(-0.691 + 10 * np.log10(ms)) > rel]
    return float(-0.691 + 10 * np.log10(ms2.mean()))


def peak_t(x):
    m = np.abs(x).max(1); w = int(0.005 * SR)
    return int(np.argmax(np.convolve(m ** 2, np.ones(w), "same")))


def fades(x, fin, fout):
    x = x.copy(); a, b = int(fin * SR), int(fout * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a))[:, None] ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))[:, None] ** 2
    return x


def make_ir(rt, pre_ms, seed):
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for d, g in [(0.005, .5), (0.008, .4), (0.012, .3), (0.016, .25)]: ir[p + int(d * SR)] += g
    return ir / np.abs(ir).max() * 0.9


IR_CLASS = np.stack([make_ir(0.65, 7, 3), make_ir(0.65, 7, 5)], 1)      # the classroom (as build_s1.py)
IR_KITCH = np.stack([make_ir(0.40, 4, 7), make_ir(0.40, 4, 9)], 1)      # the kitchen (as build_s3.py)


def room(x, under_db, ir):
    m = x.mean(1)
    wet = np.stack([fftconvolve(m, ir[:, 0])[:len(m)], fftconvolve(m, ir[:, 1])[:len(m)]], 1)
    g = 10 ** ((lufs(x, False) - under_db - lufs(wet, False)) / 20) if np.abs(wet).max() > 0 else 0
    return x + wet * g


def pan(x, p):
    m = x.mean(1); a = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1) * np.sqrt(2)


def width(x, w):
    mid = x.mean(1, keepdims=True); return mid + (x - mid) * w


def env_from(points, n, t0=0.0):
    t = t0 + np.arange(n) / SR; ts, ds = zip(*points)
    return 10 ** (np.interp(t, ts, ds) / 20)[:, None]


def phrase_ride(x, tol=1.5, maxc=4.0):
    m = np.abs(x).max(1); act = np.convolve(m > 10 ** (-40 / 20), np.ones(int(0.15 * SR)), "same") > 0
    edges = np.flatnonzero(np.diff(np.r_[0, act.astype(int), 0])); ph = list(zip(edges[::2], edges[1::2]))
    ph = [(a, b) for a, b in ph if b - a > 0.25 * SR]
    if len(ph) < 2: return x, []
    lv = [lufs(x[a:b], False) for a, b in ph]; ref = float(np.median(lv)); envg = np.ones(len(x)); out = []
    for (a, b), l in zip(ph, lv):
        d = l - ref; c = float(np.clip(-(d - np.sign(d) * tol), -maxc, maxc)) if abs(d) > tol else 0.0
        out.append((round(a / SR, 2), round(b / SR, 2), round(l, 1), round(c, 1)))
        if c:
            r = int(0.025 * SR); g = 10 ** (c / 20); envg[a:b] = g
            envg[max(0, a - r):a] = np.linspace(1, g, a - max(0, a - r)); envg[b:b + r] = np.linspace(g, 1, len(envg[b:b + r]))
    return x * envg[:, None], out


def xfade_env(n, t_out0, t_out1, t_in0, t_in1, t0=0.0):
    """equal-power: a gain that is 1 before t_out0, falls to 0 by t_out1 (or rises 0 to 1 from t_in0 to t_in1)."""
    t = t0 + np.arange(n) / SR; g = np.ones(n)
    if t_out0 is not None:
        u = np.clip((t - t_out0) / (t_out1 - t_out0), 0, 1); g *= np.cos(u * np.pi / 2) ** 2
    if t_in0 is not None:
        u = np.clip((t - t_in0) / (t_in1 - t_in0), 0, 1); g *= np.sin(u * np.pi / 2) ** 2
    return g[:, None]


bus = {k: np.zeros((N, 2)) for k in ["voice", "fx", "amb"]}
cues = []


def place(stem, x, t0, cue):
    a = int(round(t0 * SR));
    if a < 0: x = x[-a:]; a = 0
    b = min(N, a + len(x))
    bus[stem][a:b] += x[:b - a]
    cue.update(stem=stem, start=round(a / SR, 3), end=round(b / SR, 3)); cues.append(cue)


# ================= 1. voices (the approved takes, at the lead's voice-guide times) =================
VCHAIN = "highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=2:release=80:knee=6:makeup=1"
VOICES = [
    # id, file, file start (half time; cross-correlated to s456anim/voice-guide.wav, corr 1.000), pan, wet under, ride, note
    ("s4_bully", "voice/s456/takes/s4bully-e.mp3", 0.76, +0.25, 17, False,
     'BULLY "Chal, dekhte hain aaj ka..." S4-01 two-shot, he is on the right: pan +0.25, a little roomier (two-shot). '
     'No phrase ride: the trail-off on "ka..." is the performance'),
    ("s4_boy", "voice/s456/takes/s4boy-e.mp3", 17.54, -0.10, 19, True,
     'BOY "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai." S4-04 close over the bully\'s shoulder (right): '
     'boy centre-left -0.10, close'),
    ("s6_l1", "voice/s456/s6v3/takes/s6l1-v3h.mp3", 32.36, -0.10, 21, True,
     'BOY "Ab jala hua nahi lagta..." S6-01 close, sad: close and dry (wet 21 dB under)'),
    ("s6_l2", "voice/s456/s6v3/takes/s6l2-v3b.mp3", 35.32, -0.10, 21, True, 'BOY "Thank you, Mummy." S6-01 close'),
    ("s6_l3", "voice/s456/s6v3/takes/s6l3-v3a.mp3", 37.83, -0.10, 21, True,
     'BOY "Aapko dikhta bhi nahi... phir bhi aap itni koshish karti ho." S6-01 close, tears'),
]
speech = []; VGAIN = {}
for vid, f, t0, pp, wet, ride, note in VOICES:
    x = np.repeat(load(P / f, ch=1), 2, 1)
    x = fades(x, 0.005, 0.06)
    x = ff(x, VCHAIN)
    m = np.abs(x).max(1); act = np.flatnonzero(np.convolve(m > 10 ** (-40 / 20), np.ones(int(0.01 * SR)), "same") > 0)
    on, off = act[0] / SR, act[-1] / SR
    rides = []
    if ride: x, rides = phrase_ride(x)
    g = SPEECH - lufs(x); x *= 10 ** (g / 20); VGAIN[vid] = g
    x = room(np.concatenate([x, np.zeros((int(0.7 * SR), 2))]), wet, IR_CLASS)
    x = pan(x, pp) * 0.85 + x * 0.15
    place("voice", x, t0, dict(id=vid, file=f, file_start=t0, gain_db=round(float(g), 2), phrase_rides=rides,
                               chain=f"{VCHAIN}, classroom IR wet -{wet} dB, pan {pp:+.2f}", note=note,
                               words=[round(t0 + on, 2), round(t0 + off, 2)]))
    speech.append((t0 + on, t0 + off))
# fix 1 (TECH #8): the shaky in-breath in the line 3 gap. His lips part 40.03-40.17 (S6-01), the take is silent there:
# a real in-breath of the same voice and session (s6l3-v3b, before its first word, file 0.02-0.27), at line 3's gain,
# the same close dry chain. Not counted as speech (no carve, no level ride).
BR_AT = 39.98
br = np.repeat(load(P / "voice/s456/s6v3/takes/s6l3-v3b.mp3", 0.02, 0.25, ch=1), 2, 1)
br = ff(fades(br, 0.04, 0.08), VCHAIN) * 10 ** (VGAIN["s6_l3"] / 20)
br = room(np.concatenate([br, np.zeros((int(0.5 * SR), 2))]), 21, IR_CLASS)
br = pan(br, -0.10) * 0.85 + br * 0.15
place("voice", br, BR_AT, dict(id="s6_inbreath", file="voice/s456/s6v3/takes/s6l3-v3b.mp3 @0.02-0.27", file_start=BR_AT,
                               gain_db=round(float(VGAIN["s6_l3"]), 2), note="in-breath in the line 3 gap under his parted lips (fix 1)"))
S = lufs(bus["voice"])


# ================= 2. foley and specifics =================
def hit(cid, src, w0, w1, at, rel_db, chain, note, ir, fin=0.004, fout=0.12, wid=0.4, pan_p=None, wet=16, tame=True,
        align="peak"):
    x = load(src, w0, w1 - w0); x = ff(x, chain)
    pk = peak_t(x) / SR if align == "peak" else 0.0
    x = fades(x, fin, fout); x = width(x, wid)
    if tame: x = ff(x, "acompressor=threshold=0.03:ratio=6:attack=0.2:release=80:knee=4:detection=peak:makeup=1")
    g = S + rel_db - lufs(x, False)
    cap = HIT_PEAK - (SPEECH_OUT - S) - 20 * np.log10(np.abs(x).max())
    g = min(g, cap); x *= 10 ** (g / 20)
    x = np.concatenate([x, np.zeros((int(0.5 * SR), 2))]); x = room(x, wet, ir)
    if pan_p is not None: x = pan(x, pan_p) * 0.8 + x * 0.2
    place("fx", x, at - pk, dict(id=cid, file=str(Path(src).relative_to(P)), src_in=w0, src_out=w1, gain_db=round(float(g), 2),
                                 at=round(at, 3), align=align, chain=f"{chain}, IR -{wet} dB", note=note))


TIF = FS1 / "fs-739413_6617261-hq.mp3"; CHEW = FS2 / "fs-708220_15366717-hq.mp3"; CLOTH = FS3 / "fs-481075_6652872-hq.mp3"
CROW = FSH / "fs-249567_2474372-hq.mp3"; KNOB = FSH / "fs-740092_14631530-hq.mp3"; TONGS = FSH / "fs-640672_2397507-hq.mp3"
TURN = FSH / "fs-660703_11519060-hq.mp3"

# Scene 4
hit("crow_far", CROW, 0.58, 0.98, 0.06, -22, "highpass=f=400,lowpass=f=5000",
    "one far crow (two caws, 0.19 and 0.34) outside the barred window (left) as the room comes in through the white dissolve; done before "
    "'Chal' (0.84)", IR_CLASS, fin=0.03, fout=0.12, wid=0.3, pan_p=-0.6, wet=12, tame=False, align="start")
hit("lid_crack", TIF, 5.90, 6.08, 7.50, -17, "highpass=f=300,lowpass=f=9000",
    "fingers tighten (7.3), the lid rises a crack (S4-01c 7.5): only the seal letting go, in the quiet", IR_CLASS,
    fin=0.003, fout=0.06, wid=0.2, pan_p=-0.15, wet=16)
hit("lid_lift", TIF, 5.90, 6.45, 8.50, -4, "highpass=f=150,lowpass=f=13000",
    "the third lid lift (S4-02 top view, lid a third up 8.4, two thirds 8.6): the same steel lid sound as Scenes 1 and 2",
    IR_CLASS, fout=0.25, wid=0.4, pan_p=0.0, wet=16)
hit("bully_sits_back", CLOTH, 1.75, 2.75, 12.95, -25, "highpass=f=250,lowpass=f=8000",
    "the bully's shirt as he sits back up and turns away (S4-03 13.0 to 13.33)", IR_CLASS,
    fin=0.06, fout=0.3, wid=0.3, pan_p=0.35, wet=14, align="start")
hit("chew_s4", CHEW, 2.0, 3.1, 16.45, -23, "highpass=f=250,lowpass=f=7000",
    "he chews the good bite (S4-04 16.5 to 17.4): small, close; done before 'Lagta' (17.74)", IR_CLASS,
    fin=0.05, fout=0.25, wid=0.0, pan_p=-0.1, wet=22, tame=False, align="start")
# Scene 5 (the kitchen)
hit("knob_click", KNOB, 0.42, 0.75, 21.88, -13, "highpass=f=300,lowpass=f=11000",
    "her right hand turns the red-banded knob (21.8 to 22.0): the knob's click, close, right", IR_KITCH,
    fin=0.003, fout=0.1, wid=0.2, pan_p=0.35, wet=18)
hit("chimta_pinch", TONGS, 1.33, 1.56, 28.50, -18, "highpass=f=500,lowpass=f=10000",
    "the chimta pinches the paratha's edge (28.5)", IR_KITCH, fin=0.003, fout=0.08, wid=0.2, pan_p=0.05, wet=18)
hit("paratha_lands", TURN, 2.36, 2.70, 29.65, -16, "highpass=f=120,lowpass=f=4500",
    "the paratha lands golden side up on the tawa (29.65): a soft flop (a pancake turned on a griddle)", IR_KITCH,
    fin=0.004, fout=0.15, wid=0.2, pan_p=0.05, wet=18)
# Scene 6
hit("chew_s6", CHEW, 2.0, 3.1, 30.75, -26, "highpass=f=250,lowpass=f=7000",
    "he chews, eyes down, dry (S6-01a 30.5 to 32.2), softer than Scene 4; done before line 1", IR_CLASS,
    fin=0.05, fout=0.3, wid=0.0, pan_p=-0.1, wet=22, tame=False, align="start")


# ================= 3. beds =================
def bed(f, ss, dur, ch=2):
    x = load(f, ss, dur + 0.05, ch=ch)
    if ch == 1: x = np.repeat(x, 2, 1)
    return np.pad(x, ((0, max(0, int(dur * SR) - len(x))), (0, 0)))[:int(dur * SR)]


def lay(cid, x, t0, shape, src, chain, gate=None):
    """x already filtered; level: x normalised to speech S, then the dB-under-speech shape (half time)."""
    ref = lufs(x[np.abs(x).max(1) > 1e-7], False)
    y = x * 10 ** ((S - ref) / 20) * env_from(shape, len(x), t0)
    if gate is not None: y = y * gate
    place("amb", y, t0, dict(id=cid, file=src, level_vs_speech_db=shape, chain=chain))


# --- 3a. the Scene 3 kitchen beds run on past 81.0 (rebuilt as build_half1.py, then extended) and fade out in the dissolve
H1C = json.load(open(P / "media/half1/cues.json"))
S3S = H1C["s3_speech_premaster_lufs"]; G3 = H1C["s3_master_gain_db"]
S3DUR, PRE = 25.5, 0.3                           # Scene 3 is 25.5 s since HALF1 fix 2 (the +1.0 s hold)
NB = int(SR * PRE) + int(SR * S3DUR); EXT = int(0.6 * SR); NBX = NB + EXT; TB = -PRE


def bed_read3(f, ss, ch=2):
    x = load(f, ss, (NBX / SR) + 0.1, ch=ch)
    if ch == 1: x = np.repeat(x, 2, 1)
    return np.pad(x, ((0, max(0, NBX - len(x))), (0, 0)))[:NBX]


RAIN = FS3 / "fs-557376_6652872-hq.mp3"
rain = bed_read3(RAIN, 60.0)
rain_wall = width(ff(rain, "highpass=f=200,lowpass=f=2600,equalizer=f=1200:t=q:w=1.2:g=-2"), 0.6)
rain_door = width(ff(rain, "highpass=f=300,lowpass=f=9000"), 0.8); rain_door = pan(rain_door, -0.35) * 0.7 + rain_door * 0.3
TAME = "acompressor=threshold=0.2:ratio=8:attack=0.1:release=40:knee=3:detection=peak:makeup=1"
burner3 = bed_read3(FS3 / "fs-450798_612689-hq.mp3", 3.0)
burner3 = ff(burner3, "highpass=f=250,lowpass=f=9000"); burner3 = pan(burner3, 0.1) * 0.7 + burner3 * 0.3
SIZ = FS3 / "fs-538705_10740496-hq.mp3"; SIZB_AT = 22.1
siz = np.zeros((NBX, 2)); sa = load(SIZ, 3.0, 19.0, ch=2); siz[:len(sa)] = sa[:NBX]
sb = load(SIZ, 15.2, 5.0, ch=2); b0 = int((SIZB_AT - TB) * SR); sizb = np.zeros((NBX, 2)); sizb[b0:b0 + len(sb)] = sb[:NBX - b0]
siz = ff(siz, "highpass=f=400,lowpass=f=10000," + TAME); sizb = ff(sizb, "highpass=f=400,lowpass=f=10000," + TAME)
sizb *= 10 ** ((lufs(siz[:int(15 * SR)], False) - lufs(sb, False)) / 20)
sizb = pan(sizb, 0.1) * 0.6 + sizb * 0.4
shape3 = {"rain_wall": [(-0.3, -27), (22.5, -26), (S3DUR + 1, -26)],
          "rain_door": [(-0.3, -60), (22.5, -34), (23.2, -31), (24.4, -21), (S3DUR, -20), (S3DUR + 1, -20)],
          "burner": [(-0.3, -24), (22.5, -33), (23.1, -28), (S3DUR, -28), (S3DUR + 1, -28)],
          "sizzle_b": [(-0.3, -70), (SIZB_AT, -70), (22.5, -32), (23.3, -25), (S3DUR, -25), (S3DUR + 1, -25)]}
# (only the end of each shape matters here; each equals build_half1.py's bed_shape from 22.5 s on, fix 2 layout)
tails = {}
for cid, x in {"rain_wall": rain_wall, "rain_door": rain_door, "burner": burner3, "sizzle_b": sizb}.items():
    ref = lufs(x[:NB][np.abs(x[:NB]).max(1) > 1e-7], False)          # the same reference as build_half1.py (NB samples)
    tails[cid] = x * 10 ** ((S3S - ref) / 20) * env_from(shape3[cid], NBX, TB) * 10 ** (G3 / 20)
k3 = sum(tails.values())
# verify against the first half's amb stem (its last 0.5 s = these four beds plus the faint glue)
h1amb, _ = sf.read(P / "media/half1/stems/HALF1-amb.wav", always_2d=True)
seg_mine = k3[NB - int(0.5 * SR):NB]; seg_h1 = h1amb[-int(0.5 * SR):]
tail_err_db = float(20 * np.log10(np.sqrt(((seg_mine - seg_h1) ** 2).mean()) / np.sqrt((seg_h1 ** 2).mean())))
KTAIL = k3[NB:]                                                   # 0.6 s past 81.0, post-gain
DISS = 0.35
KTAIL = KTAIL * xfade_env(len(KTAIL), 0.0, DISS, None, None)
# (written into the post-gain amb after the master gain, see section 6)

# --- 3b. the classroom, day three (Scene 4 and Scene 6): dry, gold, fan, far chatter, sparrows outside
FAN = FSH / "fs-455671_612689-hq.mp3"; SPAR = FSH / "fs-383160_4298084-hq.mp3"; MURM = FS1 / "fs-684933_1661766-hq.mp3"
x4 = 21.43 + 0.1; C6 = 30.40; x6 = DUR - C6       # Scene 6 class beds start where their crossfade starts
# crossfades on the dissolves: into class 0.0-0.35 (white dissolve), class -> kitchen 21.33-21.53, kitchen -> class 30.4-30.6
CL4_IN, CL4_OUT = (0.0, 0.35), (21.33, 21.53)
CL6_IN = (30.40, 30.60); KI_IN, KI_OUT = (21.33, 21.53), (30.40, 30.60)
gate4 = lambda n, t0: xfade_env(n, CL4_OUT[0], CL4_OUT[1], CL4_IN[0], CL4_IN[1], t0)
gate6 = lambda n, t0: xfade_env(n, None, None, CL6_IN[0], CL6_IN[1], t0)
gatek = lambda n, t0: xfade_env(n, KI_OUT[0], KI_OUT[1], KI_IN[0], KI_IN[1], t0)

fan4 = ff(bed(FAN, 4.0, x4), "highpass=f=180,lowpass=f=5000,equalizer=f=900:t=q:w=1:g=-2"); fan4 = width(fan4, 0.3)
fan6 = ff(bed(FAN, 27.0, x6), "highpass=f=180,lowpass=f=5000,equalizer=f=900:t=q:w=1:g=-2"); fan6 = width(fan6, 0.3)
mur4 = ff(bed(MURM, 207.0, x4), "highpass=f=180,lowpass=f=2200,equalizer=f=1800:t=q:w=1.5:g=-3"); mur4 = width(mur4, 0.7)
mur6 = ff(bed(MURM, 255.0, x6), "highpass=f=180,lowpass=f=2200,equalizer=f=1800:t=q:w=1.5:g=-3"); mur6 = width(mur6, 0.7)
spa4 = ff(bed(SPAR, 2.0, x4, ch=1), "highpass=f=1500,lowpass=f=7500"); spa4 = pan(room(spa4, 12, IR_CLASS), -0.55)
spa6 = ff(bed(SPAR, 32.0, x6, ch=1), "highpass=f=1500,lowpass=f=7500"); spa6 = pan(room(spa6, 12, IR_CLASS), -0.55)
rng = np.random.default_rng(16)


def glue_of(n, seed):
    r = np.random.default_rng(seed)
    g0 = np.cumsum(r.standard_normal((n, 2)), 0); g0 -= np.convolve(g0[:, 0], np.ones(4800) / 4800, "same")[:, None]
    g0 = sosfilt(butter(2, [60, 900], "bandpass", fs=SR, output="sos"), g0, axis=0)
    return g0 * 10 ** ((np.convolve(r.standard_normal(n), np.ones(SR) / SR, "same") * 40) / 20)[:, None]


# shapes (dB under speech, half time). Lines: beds down; gaps and wides up; the still hesitation (5.4-7.3): the fan
# (on screen, turning) a touch up, chatter and birds down: the room holds its breath.
SH = {
    "fan_s4": [(0.0, -31), (5.0, -31), (5.6, -29.5), (7.3, -29.5), (8.2, -31), (21.53, -31)],
    "chatter_s4": [(0.0, -26), (0.7, -28), (3.9, -28), (5.2, -32), (7.4, -32), (9.0, -27), (15.4, -27), (17.5, -30), (21.53, -30)],
    "sparrows_s4": [(0.0, -29), (0.7, -32), (3.9, -32), (5.2, -35), (7.4, -35), (9.0, -30), (15.4, -30), (17.5, -33), (21.53, -33)],
    "fan_s6": [(30.4, -32), (42.6, -32), (44.7, -30.5), (DUR, -30.5)],
    "chatter_s6": [(30.4, -29), (32.2, -31), (42.3, -31), (44.7, -27), (DUR, -27)],
    "sparrows_s6": [(30.4, -33), (32.2, -37), (42.3, -37), (44.7, -32), (DUR, -32)],
    "glue_class": [(0.0, -40), (DUR, -40)],
}
lay("fan_s4", fan4, 0.0, SH["fan_s4"], "media/half2/src/freesound/fs-455671_612689-hq.mp3 @4.0", "hp180 lp5000, width 0.3 (overhead, centre)", gate4(len(fan4), 0.0))
lay("chatter_s4", mur4, 0.0, SH["chatter_s4"], "media/s1/src/freesound/fs-684933_1661766-hq.mp3 @207.0", "hp180 lp2200 eq -3 dB 1.8 kHz, width 0.7 (far)", gate4(len(mur4), 0.0))
lay("sparrows_s4", spa4, 0.0, SH["sparrows_s4"], "media/half2/src/freesound/fs-383160_4298084-hq.mp3 @2.0", "hp1500 lp7500, classroom IR -12, pan -0.55 (outside the window, left)", gate4(len(spa4), 0.0))
lay("fan_s6", fan6, C6, SH["fan_s6"], "media/half2/src/freesound/fs-455671_612689-hq.mp3 @27.0", "as Scene 4", gate6(len(fan6), C6))
lay("chatter_s6", mur6, C6, SH["chatter_s6"], "media/s1/src/freesound/fs-684933_1661766-hq.mp3 @255.0", "as Scene 4", gate6(len(mur6), C6))
lay("sparrows_s6", spa6, C6, SH["sparrows_s6"], "media/half2/src/freesound/fs-383160_4298084-hq.mp3 @32.0", "as Scene 4", gate6(len(spa6), C6))
gl = glue_of(N, 16); gl_gate = np.maximum(gate4(N, 0.0), gate6(N, 0.0))
lay("glue_class", gl, 0.0, SH["glue_class"], "synthesized (seed 16, 60-900 Hz, slow drift)", "classroom room glue", gl_gate)

# --- 3c. the kitchen before dawn (Scene 5): no rain; the clock, the burner, the soft sizzle, the room glue
t5 = KI_IN[0]; d5 = KI_OUT[1] - t5
CLOCK = FSH / "fs-432062_7455632-hq.mp3"; BURN = FS3 / "fs-450798_612689-hq.mp3"
clk = ff(bed(CLOCK, 20.0, d5, ch=1), "highpass=f=500,lowpass=f=12000")
clk = room(clk, 16, IR_KITCH)
# pan by shot: S5-01 the clock in her left hand, picture left (-0.3); S5-02 her face, the clock off the picture's left
# edge (-0.5, lower); S5-03 the clock in the lower left foreground (-0.35)
pan_t = np.interp(t5 + np.arange(len(clk)) / SR, [21.43, 23.70, 23.85, 26.40, 26.55, 30.6], [-0.3, -0.3, -0.5, -0.5, -0.35, -0.35])
m = clk.mean(1); a = (pan_t + 1) * np.pi / 4; clk = np.stack([m * np.cos(a), m * np.sin(a)], 1) * np.sqrt(2)
lay("clock", clk, t5, [(21.33, -15), (23.70, -15), (24.1, -21), (26.4, -21), (26.8, -17), (30.6, -17)],
    "media/half2/src/freesound/fs-432062_7455632-hq.mp3 @20.0", "hp500 lp12000, kitchen IR -16, pan by shot", gatek(len(clk), t5))
# the burner (fix 1, TECH #11): a small flame already burns in S5-01, so no valve and no igniter. The steady flame of the
# take (from file 2.6, after its ignition), low from the dissolve, turned up on 22.0 with her hand: a 0.25 s swell
# (+10 dB) that reads as the gas turn-up whoosh, then the flame.
BIGN = KI_IN[0]
burn = ff(bed(BURN, 2.6, KI_OUT[1] - BIGN), "highpass=f=200,lowpass=f=9000"); burn = pan(burn, 0.35) * 0.7 + burn * 0.3
lay("burner", burn, BIGN, [(21.33, -38), (21.95, -38), (22.08, -30), (22.2, -27), (22.5, -25), (23.7, -25),
                           (24.1, -23), (26.4, -23), (26.8, -25), (30.6, -25)],
    "media/s3/src/freesound/fs-450798_612689-hq.mp3 @2.6 (the steady flame after its ignition; turn-up swell on 22.0)",
    "hp200 lp9000, pan +0.35 (the flame top right)", gatek(len(burn), BIGN))
siz5 = ff(bed(SIZ, 6.0, d5), "highpass=f=500,lowpass=f=8000," + TAME); siz5 = pan(siz5, 0.05) * 0.6 + siz5 * 0.4
lay("sizzle", siz5, t5, [(21.33, -70), (23.6, -70), (24.6, -31), (26.4, -30), (26.8, -28), (29.55, -28), (29.7, -21),
                         (30.2, -26), (30.6, -26)],
    "media/s3/src/freesound/fs-538705_10740496-hq.mp3 @6.0 (file is 22.1 s; Scene 3 heard it 37 s earlier, very low)", "hp500 lp8000, tamed; a soft dry sizzle that wakes as "
    "the tawa heats, swells as the paratha lands (29.65)", gatek(len(siz5), t5))
glk = glue_of(int(d5 * SR), 17)
lay("glue_kitchen", glk, t5, [(21.33, -38), (30.6, -38)], "synthesized (seed 17)", "kitchen room glue", gatek(len(glk), t5))


# ================= 4. music: the same read as the first half, continued =================
MF = MU / "km-At Rest.mp3"
m1 = load(MF, 0.70, 28.0, ch=2); ref1 = lufs(m1, False)
w = 2 * SR
yk = kw(m1); pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flat1 = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
ref2 = lufs(m1 * 10 ** (flat1 / 20)[:, None], False)
TOT = H1DUR + DUR
ml = load(MF, 0.70, TOT + 2.0, ch=2)
yk = kw(ml); pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flatl = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
MUS_POST = 10 ** ((SPEECH_OUT - ref2) / 20)
mfull = ml[:NH1 + N] * 10 ** (flatl[:NH1 + N] / 20)[:, None] * MUS_POST       # post-gain domain, 0 dB env = speech


def held_chord(x, src, dur, seed, nfft=8192):
    """the chord sounding in x[src] held for dur s: its averaged magnitude spectrum, random phases, overlap-added
    (the same as build_half1.py fix 2)"""
    a, b = int(src[0] * SR), int(src[1] * SR)
    hop = nfft // 4; win = np.hanning(nfft); rng = np.random.default_rng(seed)
    n = int(dur * SR) + nfft; out = np.zeros((n, 2))
    for ch in range(2):
        seg = x[a:b, ch]
        mags = [np.abs(np.fft.rfft(seg[i:i + nfft] * win)) for i in range(0, len(seg) - nfft, hop // 2)]
        mag = np.mean(mags, 0)
        for i in range(0, n - nfft, hop):
            ph = np.exp(2j * np.pi * rng.random(len(mag)))
            out[i:i + nfft, ch] += np.fft.irfft(mag * ph, nfft) * win
    out = out[nfft // 2:nfft // 2 + int(dur * SR)]
    return out * np.sqrt((x[a:b] ** 2).mean()) / np.sqrt((out ** 2).mean() + 1e-12)


# fix 1 (TECH #4): the track's own rests in this half (on the 81.0 s read) bridged with a held copy of the chord that
# sounds just before each, 3 dB under it, in under the decay, out under the next chord. Half-2 time:
# (source window, in start, full, out start, out end, level dB vs the source)
BRIDGES2 = [((4.45, 5.0), 5.0, 5.35, 5.8, 5.95, -3.0),        # the hesitation (the planned lowering stays, the hole goes)
            ((15.55, 16.2), 16.75, 17.1, 17.75, 17.95, -3.0),  # under "Lagta hai aaj"
            ((19.9, 20.6), 20.7, 21.1, 22.15, 22.4, -3.0),     # into the kitchen cut, out under the new phrase (22.2)
            ((29.7, 30.4), 30.35, 30.65, 31.05, 31.2, -3.0),   # back to class, before line 1
            ((37.9, 38.7), 38.9, 39.3, 39.9, 40.05, -3.0)]     # the line 3 gap, before "phir bhi aap"
bridge_log2 = []
for k, (srcw, t0, t1, t2, t3, lvl) in enumerate(BRIDGES2):
    sw = (srcw[0] + H1DUR, srcw[1] + H1DUR)
    held = held_chord(mfull, sw, t3 - t0, 90 + k) * 10 ** (lvl / 20)
    tt = t0 + np.arange(len(held)) / SR
    g = np.sin(np.interp(tt, [t0, t1, t2, t3], [0, 1, 1, 0]) * np.pi / 2)[:, None] ** 2
    i0 = NH1 + int(t0 * SR); mfull[i0:i0 + len(held)] += held * g
    bridge_log2.append(dict(source_half2=srcw, fade_in=[t0, t1], fade_out=[t2, t3], level_db_vs_source=lvl))
# check: the first half's last second, rebuilt with its own envelope, against HALF1-music.wav
ENV1 = [tuple(p) for p in H1C["music"]["envelope_new_db_vs_speech_half_time"]]
h1mus, _ = sf.read(P / "media/half1/stems/HALF1-music.wav", always_2d=True)
a1 = NH1 - SR
mine1 = mfull[a1:NH1] * env_from(ENV1, SR, a1 / SR)
music_cont_err_db = float(20 * np.log10(np.sqrt(((mine1 - h1mus[a1:]) ** 2).mean()) / np.sqrt((h1mus[a1:] ** 2).mean())))

# the envelope (dB vs speech, half-2 time). Rules: only lowerings, slow ramps, never more than about 10 dB under the
# level it had before; the deepest is the hesitation before the third lid lift (ref 1:37 to 1:41).
TAIL = (45.6, DUR)              # the soft tail: an equal-power fade over the deep wide (ending planned separately)
ENV = [
    (0.0, -8.5),                 # = the first half's last value (Scene 3's doorway), music still up in the white dissolve
    (0.3, -9.0), (1.0, -13.5), (2.4, -16.5), (3.9, -17.0),          # under the bully's line, slowly
    (5.4, -18.5), (7.3, -18.5),  # the hesitation: the biggest lowering of the reel, 10 dB under where it came from
    (9.3, -11.0),                # back up with the lid lift (8.2 to 8.8), 2 s ramp
    (10.3, -10.5), (15.0, -10.5),  # the open tiffin, the bully's smirk drops (no words)
    (16.6, -14.0), (17.6, -16.0), (21.35, -16.0),                   # under "Lagta hai aaj Mummy ne..."
    (23.4, -7.5), (29.0, -7.0), (29.7, -6.5), (30.0, -7.0),          # Scene 5: the music's rise (no words)
    (32.2, -15.5),               # down for line 1 (2.2 s ramp, 8.5 dB)
    (34.3, -15.5), (34.9, -14.0), (35.3, -15.5),                    # a breath between lines 1 and 2
    (36.6, -15.5), (37.2, -13.5), (37.7, -15.5),                    # his eyes shut, first tear: the music carries it
    (42.2, -15.5),
    (42.7, -16.5), (43.6, -17.5),  # the reference's dip after the last line (ref 138-140): here only 2 dB, slow
    (45.2, -11.0), (45.6, -10.5),  # the wide: the music carries the end
    (DUR, -10.5),
]
music = mfull[NH1:] * env_from(ENV, N)
music *= xfade_env(N, TAIL[0], TAIL[1], None, None)


# ================= 5. carve 2.5 dB at 1 to 4 kHz in the music and the beds under speech =================
def carve_of(regions, n):
    c = np.zeros(n)
    for a, e in regions:
        i0, i1 = int(max(0, a - 0.15) * SR), int(min(n / SR, e + 0.2) * SR)
        if i1 > i0: c[i0:i1] = 1
    return np.convolve(c, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same")[:, None]


def carve(x, c):
    band = sosfilt(butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), x, axis=0)
    return x - band * (1 - 10 ** (-2.5 / 20)) * c


CV = carve_of(speech, N)
music = carve(music, CV); bus["amb"] = carve(bus["amb"], CV)

# ================= 6. master gain, voice peak tamer, stems, limiter =================
gain = SPEECH_OUT - S
k = 10 ** ((gain - 1.3) / 20)     # 0.5 dB tighter than build_s3.py (1.8): line 3 peaks near 39.06
vl = ff(bus["voice"] * k, "aresample=192000,alimiter=limit=0.891:attack=1:release=60:asc=1:level=0,aresample=48000") / k
bus["voice"] = np.concatenate([vl[LAT:], np.zeros((LAT, 2))])
Hs = {kk: x * 10 ** (gain / 20) for kk, x in bus.items()}
Hs["amb"][:len(KTAIL)] += KTAIL                                   # already post-gain (the first half's gain)
Hs["music"] = music                                               # already post-gain
mix = sum(Hs.values())
pre_peak = 20 * np.log10(np.abs(mix).max()); pre_peak_t = float(np.abs(mix).max(1).argmax() / SR)
for kk, x in Hs.items(): sf.write(ST / f"HALF2-{kk}.wav", x, SR, subtype="FLOAT")
sf.write(ST / "HALF2-premaster.wav", mix, SR, subtype="FLOAT")
y = ff(fades(mix, 0.0, 0.15), LIM); y = np.concatenate([y[LAT:], np.zeros((LAT, 2))])
sf.write(OUT / "HALF2-mix.wav", y, SR, subtype="PCM_24")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "HALF2-mix.wav"), "-c:a", "libmp3lame", "-b:a", "256k",
                str(OUT / "HALF2-mix.mp3")], check=True)

# the full reel check join: both premasters (post-gain, unlimited) through one limiter
h1pre, _ = sf.read(P / "media/half1/stems/HALF1-premaster.wav", always_2d=True)
full = np.concatenate([h1pre, mix])
yf = ff(fades(full, 0.0, 0.15), LIM); yf = np.concatenate([yf[LAT:], np.zeros((LAT, 2))])
sf.write(FULL / "FULL-mix.wav", yf, SR, subtype="PCM_24")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(FULL / "FULL-mix.wav"), "-c:a", "libmp3lame", "-b:a", "256k",
                str(FULL / "FULL-mix.mp3")], check=True)

json.dump(dict(
    duration=DUR, sample_rate=SR, half_starts_at_reel=H1DUR,
    layout=dict(S4=[S4, S5], S5=[S5, S6], S6=[S6, DUR]), shots=TIMING["shots"],
    speech_premaster_lufs=round(S, 2), master_gain_db=round(gain, 2), premaster_peak_dbfs=round(pre_peak, 2),
    premaster_peak_at=round(pre_peak_t, 3), limiter=LIM,
    continuity=dict(kitchen_tail_rebuild_error_db_vs_half1_amb=round(tail_err_db, 1),
                    music_rebuild_error_db_vs_half1_music_last_1s=round(music_cont_err_db, 1),
                    kitchen_tail_fade="equal power over the white dissolve, 0.0 to 0.35"),
    music=dict(file="media/s1/src/music/km-At Rest.mp3", src_in=round(0.70 + H1DUR, 2), src_out=round(0.70 + TOT, 2),
               note='PLACEHOLDER "At Rest" by Kevin MacLeod (incompetech.com), CC BY 4.0: the first half\'s read, continued',
               envelope_db_vs_speech_half2_time=ENV, tail_fade=TAIL, held_chord_bridges=bridge_log2),
    speech_regions=[(round(a, 2), round(b, 2)) for a, b in speech], bed_shapes=SH,
    crossfades=dict(class_in_s4=CL4_IN, class_out_s4=CL4_OUT, kitchen_in=KI_IN, kitchen_out=KI_OUT, class_in_s6=CL6_IN),
    cues=sorted(cues, key=lambda c: c["start"])), open(OUT / "cues.json", "w"), indent=1, default=float)
print(f"speech {S:.2f}  gain {gain:+.2f}  premaster peak {pre_peak:+.2f} dBFS at {pre_peak_t:.2f}")
print(f"kitchen tail rebuild error {tail_err_db:.1f} dB, music rebuild error {music_cont_err_db:.1f} dB")
