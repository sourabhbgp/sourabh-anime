"""Reel 13 "Poora", Scene 3 sound (reference 0:54.4 to 1:36.0, 41.6 s): home, the dark kitchen, the cloudy eyes.

Built the same way as Scene 2 (sound/s2/build_s2.py): same helpers, same speech level and master maths, same limiter.
Scene 3 is a NEW place (home kitchen before dawn, one bulb, rain outside), so the classroom beds end in the white
flash (Scene 2's last 0.3 s) and the kitchen beds come in under it (0.3 s pre-roll, equal-power). The placeholder
music ("At Rest" by Kevin MacLeod, CC BY 4.0) runs on from Scene 2 sample for sample (one long read of the track for
Scene 1 + transition + Scene 2 + Scene 3, Scene 1's level maths), a little louder than at school, as the reference.

Writes media/s3/S3-mix.wav (48 kHz stereo) + S3-mix.mp3, S3-cues.json, stems in media/s3/stems/, and
media/s2s3-join.wav (Scene 2's last 6 s + Scene 3's first 6 s) plus media/preview/S1S2S3-join.wav (the joined audio
for the S1S2S3 preview). The joined audio is Scene 2's own premaster (its music's 0.15 s end fade put back, its
classroom beds faded out across the flash, the kitchen pre-roll added) followed by Scene 3's premaster, limited once:
so S3-mix.wav is exactly the Scene 3 part of the joined audio, and the joined audio equals S2-mix.wav up to the flash.
Shots (scene time): S3-01 wide 0-4.23 (door opens 2.5) | S3-02 over his shoulder 4.23-8.6 | S3-03 close on Maa
8.6-18.67 | S3-04 close on the boy 18.67-27.73 | S3-05 he takes the tiffin 27.73-31.67 | S3-06 her hand on his
cheek 31.67-37.37 | S3-07 from the doorway 37.37-41.6.
Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy/sound/s3/build_s3.py
"""
import json, os, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

P = Path("projects/reel13-story-copy")
OUT = P / "media/s3"; ST = OUT / "stems"; ST.mkdir(parents=True, exist_ok=True)
FS1 = P / "media/s1/src/freesound"; FS3 = P / "media/s3/src/freesound"; MU = P / "media/s1/src/music"
SR = 48000; DUR = 41.6; N = int(SR * DUR)
S1DUR, TR, S2DUR = 28.0, 1.0, 26.5
N1, NT, N2 = int(SR * S1DUR), int(SR * TR), int(SR * S2DUR)
PRE = 0.3; NP = int(SR * PRE)            # the white flash: Scene 2's last 0.3 s, where the kitchen comes in
SPEECH = -20.0          # every spoken line levelled to this before the master gain (as Scenes 1 and 2)
HIT_PEAK = -2.5         # dBFS after the master gain, for foley peaks (pre-limiter peak rule)
SPEECH_OUT = -11.2      # speech loudness after the master gain (Scenes 1 and 2)
LIM = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000"
LAT = int(0.001 * SR)
CUTS = [("S3-01a", 0.0), ("S3-01b", 2.5), ("S3-02a", 4.23), ("S3-03a", 8.6), ("S3-03b", 13.7), ("S3-04a", 18.67),
        ("S3-04b", 23.2), ("S3-05a", 27.73), ("S3-06a", 31.67), ("S3-07a", 37.37)]


# ---------- helpers (as Scenes 1 and 2) ----------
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


def kw(x):  # BS.1770 K-weighting at 48 kHz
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


def onset_rms(x, thr_db=-30):
    """First 10 ms window over thr_db RMS: the first word, not a breath before it."""
    m = x.mean(1); w = int(0.01 * SR)
    r = np.array([np.sqrt((m[i:i + w] ** 2).mean()) for i in range(0, len(m) - w, w)])
    return int(np.argmax(20 * np.log10(r + 1e-12) > thr_db)) * w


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


# the home kitchen: small, mud plaster walls, low ceiling, steel pots on open shelves: RT60 0.4 s, early reflections close
IR = np.stack([make_ir(0.40, 4, 7), make_ir(0.40, 4, 9)], 1)


def room(x, under_db):
    m = x.mean(1)
    wet = np.stack([fftconvolve(m, IR[:, 0])[:len(m)], fftconvolve(m, IR[:, 1])[:len(m)]], 1)
    g = 10 ** ((lufs(x, False) - under_db - lufs(wet, False)) / 20) if np.abs(wet).max() > 0 else 0
    return x + wet * g


def pan(x, p):  # p -1..1, equal power from mono (mono-safe)
    m = x.mean(1); a = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1) * np.sqrt(2)


def width(x, w):
    mid = x.mean(1, keepdims=True); return mid + (x - mid) * w


def env_from(points, n=N, t0=0.0):
    t = t0 + np.arange(n) / SR; ts, ds = zip(*points)
    return 10 ** (np.interp(t, ts, ds) / 20)[:, None]


bus = {k: np.zeros((N, 2)) for k in ["voice", "fx", "amb", "music"]}
prebus = np.zeros((NP, 2))          # the kitchen beds' 0.3 s pre-roll under the white flash (join only)
cues = []


def place(stem, x, t0, cue):
    a = int(round(t0 * SR)); b = min(N, a + len(x))
    if a < 0: x = x[-a:]; a = 0; b = min(N, len(x))
    bus[stem][a:b] += x[:b - a]
    cue.update(stem=stem, start=round(a / SR, 3), end=round(b / SR, 3)); cues.append(cue)


def phrase_ride(x, tol=1.5, maxc=4.0):  # as Scenes 1 and 2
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


# ---------- 1. voices (the approved QA set, voice/s3/QA-v2.md) ----------
V = P / "voice/s3/v2"
VCHAIN = "highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=2:release=80:knee=6:makeup=1"
speech_regions = []


def voice_line(vid, fname, pieces, pan_p, wet_under, tail_from, note, off=0.0):
    """pieces: (take in, take out, scene time of the piece's first word). The pieces of one take are set on their
    reference starts (cut in the middle of the take's own pauses), then levelled together as one line. The tail after
    `tail_from` (take time: a breath after the last word) keeps its natural level."""
    src = load(V / fname, ch=1)
    t_first = pieces[0][2]; parts = []; tail_k = None
    for i, (s0, s1, at) in enumerate(pieces):
        seg = np.repeat(src[int(s0 * SR):int(s1 * SR)], 2, 1)
        on = onset_rms(seg) / SR
        seg = fades(seg, 0.01 if i == 0 else 0.03, 0.12 if i == len(pieces) - 1 else 0.03)
        rel = at - on - t_first                     # the piece's start, relative to the line's first word
        parts.append((rel, seg))
        if tail_from is not None and s0 <= tail_from < s1: tail_k = (rel, int((tail_from - s0) * SR))
    t0 = t_first + min(r for r, _ in parts)
    L = max(int(round((r - min(r for r, _ in parts)) * SR)) + len(s) for r, s in parts)
    line = np.zeros((L, 2))
    for r, s in parts:
        a = int(round((r - min(rr for rr, _ in parts)) * SR)); line[a:a + len(s)] += s
    line = ff(line, VCHAIN)
    k = len(line) if tail_k is None else int(round((tail_k[0] - min(rr for rr, _ in parts)) * SR)) + tail_k[1]
    words, rides = phrase_ride(line[:k])
    g = SPEECH + off - lufs(words)
    line = np.concatenate([words, line[k:]]) * 10 ** (g / 20)
    line = room(line, wet_under)
    line = pan(line, pan_p)
    line = fades(line, 0.0, 0.05)
    place("voice", line, t0, dict(id=vid, file=f"voice/s3/v2/{fname}", pieces=pieces, gain_db=round(float(g), 2),
                                  chain=f"{VCHAIN}, kitchen IR wet -{wet_under} dB, pan {pan_p:+.2f}",
                                  phrase_rides=rides, line_lufs_after_gain_db=None, note=note))
    m = np.abs(words).max(1); act = np.flatnonzero(m > 10 ** (-45 / 20))
    speech_regions.append((t0 + act[0] / SR, t0 + act[-1] / SR))
    return t0


# reference line starts (S3-PLAN.md) minus 54.4 s. Each speaker placed where they are on screen; the listener is the
# camera: close shots close and nearly dry, the two-shots a little wider and to the speaker's side.
voice_line("maa1", "maa1-maa-c.mp3", [(0.0, 2.03, 6.9)], 0.25, 18, None,
           'MAA "Le beta, tera tiffin." (ref 61.3 "Here\'s your lunch, son."), over his shoulder, she is right of frame')
voice_line("maa2", "maa2-maa-c.mp3", [(0.0, 1.79, 8.8), (1.79, 3.355, 10.2), (3.355, 4.495, 14.2), (4.495, 5.99, 16.1)],
           0.0, 20, None,
           'MAA "Maaf karna beta... kal bhi jal gaya tha na? ... Meri aankhein... ab theek se dikhta nahi." '
           '(ref 63.2 / 64.6 / 68.6 / 70.5): the take cut in the middle of its own pauses (as qa-v2/join.sh), close, centre')
voice_line("boy3", "boy3-single-f.mp3", [(0.0, 3.44, 23.9)], -0.05, 20, None,
           'BOY "Koi baat nahi, Mummy. Achha tha. Sach mein." (ref 78.3), close on him, centre')
voice_line("boy4", "boy4-single-e.mp3", [(0.0, 1.68, 30.1)], -0.2, 18, 1.26,
           'BOY "Thank you, Mummy." (ref 84.5); he is left of frame. Quiet in-breath before and out-breath after kept '
           '(QA: both outside the words); the word onset (not the breath) is on 30.1')
voice_line("maa5", "maa5-maa-a.mp3", [(0.0, 1.5, 34.0)], 0.2, 18, None,
           'MAA "Thank you, beta." (ref 88.4), her hand on his cheek, she is right of frame')

S = lufs(bus["voice"])

# ---------- 2. foley ----------
TIF = FS1 / "fs-739413_6617261-hq.mp3"


def hit(cid, src, w0, w1, at, rel_db, chain, note, fin=0.004, fout=0.12, wid=0.4, pan_p=None, wet=16, tame=True, align="peak"):
    """align="peak": the transient lands on `at`; align="start": the sound starts at `at`."""
    x = load(src, w0, w1 - w0)
    x = ff(x, chain)
    pk = peak_t(x) / SR if align == "peak" else 0.0
    x = fades(x, fin, fout)
    x = width(x, wid)
    if tame:
        x = ff(x, "acompressor=threshold=0.03:ratio=6:attack=0.2:release=80:knee=4:detection=peak:makeup=1")
    g = S + rel_db - lufs(x, False)
    cap = HIT_PEAK - (SPEECH_OUT - S) - 20 * np.log10(np.abs(x).max())
    g = min(g, cap); x *= 10 ** (g / 20)
    x = np.concatenate([x, np.zeros((int(0.5 * SR), 2))])     # room for the room tail
    x = room(x, wet)
    if pan_p is not None: x = pan(x, pan_p) * 0.8 + x * 0.2
    place("fx", x, at - pk, dict(id=cid, file=str(src.relative_to(P)), src_in=w0, src_out=w1, gain_db=round(float(g), 2),
                                 transient_at=round(at, 3), chain=f"{chain}, kitchen IR -{wet} dB", note=note))


# S3-01: the door across the room (left) opens and he is in the doorway (ref: door light at 56.6 to 56.9 = 2.2 to 2.5)
hit("door_open", FS3 / "fs-814857_17582677-hq.mp3", 3.6, 5.3, 2.5, -12, "highpass=f=150,lowpass=f=7000",
    "old wooden door: one slow hinge squeak as it opens across the room (left); the squeak peaks on the cut to S3-01b",
    fin=0.08, fout=0.3, wid=0.3, pan_p=-0.45, wet=8)
# S3-02: she turns and holds the tied tiffin out (cotton cloth moving in her hands)
hit("cloth_hold_out", FS3 / "fs-481075_6652872-hq.mp3", 1.75, 3.05, 4.55, -22, "highpass=f=250,lowpass=f=9000",
    "the gamchha bundle rustles as she turns and holds it out (S3-02 4.23 on)", fin=0.08, fout=0.3, wid=0.3,
    pan_p=0.25, wet=16, align="start")
# S3-05: he takes the bundle with both hands: the knot of cloth pulls tight in his grip, the steel box inside settles
hit("cloth_take", FS3 / "fs-712585_365075-hq.mp3", 0.0, 1.15, 28.25, -19, "highpass=f=200,lowpass=f=4500",
    "both his hands close on the knot: a short cloth rustle (S3-05); the file's sharp cloth snap at 1.3 s is left out "
    "(AST read it as Whip/Whoosh: too cartoon for this scene)", fin=0.05, fout=0.3, wid=0.2, pan_p=-0.1, wet=18, align="start")
hit("tiffin_inside", TIF, 5.90, 6.20, 28.95, -26, "highpass=f=200,lowpass=f=2400",
    "the steel tiffin settles inside the cloth as the weight goes into his hands: tiny, muffled by the cloth",
    fin=0.005, fout=0.12, wid=0.0, pan_p=-0.1, wet=18)
# S3-06: she reaches out to find his cheek: her glass bangles touch once
hit("bangle", FS3 / "fs-646777_11830391-hq.mp3", 0.0, 0.84, 32.15, -24, "highpass=f=600,lowpass=f=11000",
    "her glass bangles touch as her hand comes up to his face (S3-06); one soft clink", fin=0.003, fout=0.25,
    wid=0.2, pan_p=0.25, wet=18, tame=False)
# S3-07: from the doorway: he pulls the door wider to go, the old wood creaks close to us (rain comes in, below)
hit("door_leave", FS3 / "fs-814857_17582677-hq.mp3", 3.6, 5.3, 38.6, -11, "highpass=f=150,lowpass=f=9000",
    "the same door's hinge squeak (it is the same door), now close to the camera as he pulls it to leave (S3-07); "
    "fs-402464's creak was tried and AST read it as Domestic animals", fin=0.08, fout=0.3, wid=0.3, pan_p=-0.2, wet=13)

# ---------- 3. kitchen beds (new place), 0.3 s pre-roll under the white flash ----------
NB = NP + N; TB = -PRE     # bed arrays start at scene -0.3 s


def bed_read(f, ss, ch=2):
    x = load(f, ss, (NB / SR) + 0.1, ch=ch)
    if ch == 1: x = np.repeat(x, 2, 1)
    return np.pad(x, ((0, max(0, NB - len(x))), (0, 0)))[:NB]


RAIN = FS3 / "fs-557376_6652872-hq.mp3"; RAIN_IN = 60.0   # 60 to 102 s: rain only (AST Rain/Raindrop 0.2 to 0.8),
rain = bed_read(RAIN, RAIN_IN)                             # its thunder-band stretches removed by the high-pass
rain_wall = ff(rain, "highpass=f=200,lowpass=f=2600,equalizer=f=1200:t=q:w=1.2:g=-2")   # through the wall and shut window
rain_wall = width(rain_wall, 0.6)
rain_door = ff(rain, "highpass=f=300,lowpass=f=9000")                                   # the same rain, through the open door
rain_door = width(rain_door, 0.8); rain_door = pan(rain_door, -0.35) * 0.7 + rain_door * 0.3
TAME = "acompressor=threshold=0.2:ratio=8:attack=0.1:release=40:knee=3:detection=peak:makeup=1"   # only the big pops (lower squashed the crackle into "Water")
BURN = FS3 / "fs-450798_612689-hq.mp3"
# the burner recording has the ignition in its first 3 s and a voice at 33 to 36 s: stretch A (3.0 s on) carries the
# scene to 28.4 s, then an equal-power crossfade (28.4 to 29.4) to stretch B (39.0 s on)
ba = bed_read(BURN, 3.0); bb = load(BURN, 39.0, 13.5, ch=2)
bx0, bx1 = int((28.4 - TB) * SR), int((29.4 - TB) * SR)
burner = ba.copy(); xt = np.linspace(0, np.pi / 2, bx1 - bx0)[:, None]
bbf = np.zeros((NB, 2)); bbf[bx0:] = bb[:NB - bx0]
bbf *= 10 ** ((lufs(ba[int(20 * SR):bx0], False) - lufs(bb, False)) / 20)
burner[bx0:bx1] = ba[bx0:bx1] * np.cos(xt) + bbf[bx0:bx1] * np.sin(xt); burner[bx1:] = bbf[bx1:]
burner = ff(burner, "highpass=f=250,lowpass=f=9000"); burner = pan(burner, 0.1) * 0.7 + burner * 0.3
SIZ = FS3 / "fs-538705_10740496-hq.mp3"
# pan on the high flame: stretch A (3.0 s on, Frying 0.6) to the boy's close-up; stretch B (15.2 s on) for S3-07
siz = np.zeros((NB, 2)); sa = load(SIZ, 3.0, 19.0, ch=2); siz[:len(sa)] = sa[:NB]
sb = load(SIZ, 15.2, 5.0, ch=2); b0 = int((37.0 - TB) * SR); sizb = np.zeros((NB, 2)); sizb[b0:b0 + len(sb)] = sb[:NB - b0]
siz = ff(siz, "highpass=f=400,lowpass=f=10000," + TAME); sizb = ff(sizb, "highpass=f=400,lowpass=f=10000," + TAME)
sizb *= 10 ** ((lufs(siz[:int(15 * SR)], False) - lufs(sb, False)) / 20)
siz = pan(siz, 0.1) * 0.6 + siz * 0.4; sizb = pan(sizb, 0.1) * 0.6 + sizb * 0.4
rng = np.random.default_rng(15)
g0 = np.cumsum(rng.standard_normal((NB, 2)), 0); g0 -= np.convolve(g0[:, 0], np.ones(4800) / 4800, "same")[:, None]
g0 = sosfilt(butter(2, [60, 900], "bandpass", fs=SR, output="sos"), g0, axis=0)
glue = g0 * 10 ** ((np.convolve(rng.standard_normal(NB), np.ones(SR) / SR, "same") * 40) / 20)[:, None]

# levels vs speech (dB), scene time. The stove is the cause: it comes in under the flash a little lower and swells as
# her hand on the knob turns the flame up (1.1 s, no jump at the join), loud (flame high, the pan frying), turned down as
# the door opens (ref flame dims at 56.4), thinning to almost nothing on the close faces, back in the doorway wide.
bed_shape = {
    "rain_wall": [(-0.3, -27), (6.4, -27), (8.6, -28), (17.4, -28), (18.9, -25), (23.4, -27.5), (27.2, -26), (29.8, -27.5),
                  (31.3, -27.5), (37.4, -26), (DUR, -26)],
    "rain_door": [(-0.3, -60), (2.1, -60), (2.9, -23), (4.2, -25), (6.4, -31), (8.6, -34), (37.4, -34), (38.3, -31),
                  (39.3, -21), (DUR, -20)],
    "burner": [(-0.3, -24), (0.0, -23), (1.1, -18), (2.0, -18), (2.9, -23), (4.2, -28), (6.4, -32), (8.6, -36), (27.7, -36), (28.1, -33),
               (37.4, -33), (38.0, -28), (DUR, -28)],
    "sizzle": [(-0.3, -20), (0.0, -19), (1.1, -14), (2.0, -14), (2.9, -21), (4.2, -24), (6.4, -30), (8.6, -36), (17.0, -38), (18.6, -70), (DUR, -70)],
    "sizzle_b": [(-0.3, -70), (37.0, -70), (37.4, -32), (38.2, -25), (DUR, -25)],
    "room_glue": [(-0.3, -40), (DUR, -40)],
}
beds = {"rain_wall": (rain_wall, f"media/s3/src/freesound/{RAIN.name}", RAIN_IN + PRE, "hp200 lp2600 eq -2 dB 1.2 kHz, width 0.6 (through the wall and shut window)"),
        "rain_door": (rain_door, f"media/s3/src/freesound/{RAIN.name}", RAIN_IN + PRE, "the same rain, hp300 lp9000, width 0.8, pan -0.35 (the open door, left)"),
        "burner": (burner, f"media/s3/src/freesound/{BURN.name}", 3.0 + PRE, "file 3.0 s on, crossfade 28.4 to 29.4 to file 39.0 s on; hp250 (below that AST read the roar as Vehicle/Engine) lp9000, no compressor (it pumped: AST Idling/Helicopter), pan +0.1"),
        "sizzle": (siz, f"media/s3/src/freesound/{SIZ.name}", 3.0 + PRE, "hp400 lp10000, pan +0.1"),
        "sizzle_b": (sizb, f"media/s3/src/freesound/{SIZ.name}", 15.2, "file 15.2 to 20.2 s from scene 37.0, level-matched"),
        "room_glue": (glue, "synthesized (seeded noise seed 15, band 60-900 Hz, slow drift)", 0.0, "")}
fin_pre = np.sin(np.linspace(0, np.pi / 2, NP))[:, None] ** 2      # equal-power fade in across the flash
for cid, (x, src, ss, chain) in beds.items():
    ref = lufs(x[np.abs(x).max(1) > 1e-7], False)     # level of the active part only (the sizzle stretches stop)
    y = x * 10 ** ((S - ref) / 20) * env_from(bed_shape[cid], NB, TB)
    prebus[:] += y[:NP] * fin_pre
    if os.environ.get("S3_DUMP"): sf.write(f"{os.environ['S3_DUMP']}/bed-{cid}.wav", y, SR, subtype="FLOAT")
    place("amb", y[NP:], 0.0, dict(id=cid, file=src, src_in=ss, src_out=None, gain_db=None,
                                   level_vs_speech_db=bed_shape[cid], chain=chain,
                                   note="0.3 s pre-roll (fade in) under Scene 2's white flash, in the joined audio only"))

# ---------- 4. music (placeholder) runs on from Scene 2 ----------
MF = MU / "km-At Rest.mp3"
LONG = S1DUR + TR + S2DUR + DUR
m1 = load(MF, 0.70, S1DUR, ch=2); ref1 = lufs(m1, False)
yk = kw(m1); w = 2 * SR; pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flat1 = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
m1f = m1 * 10 ** (flat1 / 20)[:, None]; ref2 = lufs(m1f, False)
# one long read of the track for all three scenes; the swell flattening on it equals Scene 2's (Scene 2 read 2 s past
# its end, longer than the 1.5 s the windows reach), so Scene 2's tail and Scene 3 come from the same curve
ml = load(MF, 0.70, LONG + 2.0, ch=2)
yk = kw(ml); pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flatl = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
MUS_POST = 10 ** ((SPEECH_OUT - ref2) / 20)       # music level after the master gain (independent of each scene's S)
a3 = N1 + NT + N2
mus_raw = ml[a3:a3 + N] * 10 ** (flatl[a3:a3 + N] / 20)[:, None]
# Scene 2's tail, recomputed with Scene 2's shape (it ends at -8.5 under speech), without its 0.15 s end fade
S2_MUS_SHAPE = [(0, -21), (0.45, -18), (1.7, -18), (2.05, -17), (8.7, -17), (10.0, -16), (12.3, -13.5), (13.8, -9.5),
                (15.4, -9.5), (16.8, -13.5), (18.1, -16), (18.6, -26), (19.3, -26), (20.4, -11.5), (25.3, -11.5),
                (26.2, -8.5), (S2DUR, -8.5)]
a2 = N1 + NT
s2mus_nofade = ml[a2:a2 + N2] * 10 ** (flatl[a2:a2 + N2] / 20)[:, None] * MUS_POST * env_from(S2_MUS_SHAPE, N2)
# Scene 3 (vs speech). Louder than school (reference: music 4 to 10 dB under the lines here, 9 to 13 at school).
# Carries on at Scene 2's -8.5 through the flash; down a little for the burner; under line 1; near silence on the cut
# to her cloudy eyes (ref 62 to 64, 27 to 33 dB down); rises through "Meri aankhein" (ref 65 to 70); swells over the
# boy's held face (ref 71 to 78); under his lines; almost out while she finds his cheek (ref 85 to 90, -29 to -35);
# back up for the doorway wide and on into Scene 4.
mus_shape = [(0, -8.5), (1.0, -8.5), (2.5, -10), (4.2, -10), (6.5, -14.5), (8.5, -15), (8.75, -18), (10.0, -18.5),
             (12.6, -18), (13.9, -15), (14.2, -14), (17.4, -13.5), (18.8, -8.5), (23.4, -8), (23.7, -14.5), (27.0, -14.5),
             (27.9, -10.5), (29.7, -10.5), (30.0, -14.5), (31.2, -15.5), (32.2, -22), (36.0, -24), (37.4, -11),
             (38.4, -8.5), (DUR, -8)]
mus = mus_raw * MUS_POST * 10 ** (-(SPEECH_OUT - S) / 20) * env_from(mus_shape)   # premaster level
place("music", mus, 0.0, dict(id="music_placeholder", file="media/s1/src/music/km-At Rest.mp3",
                              src_in=round(0.70 + S1DUR + TR + S2DUR, 3), src_out=round(0.70 + LONG, 3), gain_db=None,
                              level_vs_speech_db=mus_shape,
                              note='PLACEHOLDER: "At Rest" by Kevin MacLeod (incompetech.com), CC BY 4.0. Runs on from '
                                   'Scene 2 sample for sample (source 56.20 s), louder in the kitchen than at school; '
                                   'dips on the cloudy-eyes cut and while she finds his cheek, as the reference'))

# carve 2.5 dB at 1-4 kHz from music and beds while people speak (as Scenes 1 and 2)
carve = np.zeros(N)
for a, e in speech_regions: carve[int(max(0, a - 0.15) * SR):int(min(DUR, e + 0.2) * SR)] = 1
carve = np.convolve(carve, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same")[:, None]
for k in ["music", "amb"]:
    x = bus[k]; band = sosfilt(butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), x, axis=0)
    bus[k] = x - band * (1 - 10 ** (-2.5 / 20)) * carve

# ---------- 5. master (Scene 2's master: speech-anchored gain, same limiter) ----------
gain = SPEECH_OUT - S
k = 10 ** ((gain - 1.8) / 20)
vl = ff(bus["voice"] * k, "aresample=192000,alimiter=limit=0.891:attack=1:release=60:asc=1:level=0,aresample=48000") / k
bus["voice"] = np.concatenate([vl[LAT:], np.zeros((LAT, 2))])
mix_g = sum(bus.values()) * 10 ** (gain / 20)
pre = 20 * np.log10(np.abs(mix_g).max())
for kk, x in bus.items(): sf.write(ST / f"S3-{kk}.wav", x * 10 ** (gain / 20), SR, subtype="FLOAT")
sf.write(ST / "S3-premaster.wav", mix_g, SR, subtype="FLOAT")
pre_amb = prebus * 10 ** (gain / 20)
sf.write(ST / "S3-preroll-amb.wav", pre_amb, SR, subtype="FLOAT")


def limit(x):
    y = ff(x, LIM); return np.concatenate([y[LAT:], np.zeros((LAT, 2))])


# ---------- 6. the join: Scene 2's premaster -> white flash -> Scene 3, limited once ----------
s2pre, _ = sf.read(P / "media/s2/stems/S2-premaster.wav", always_2d=True)
s2amb, _ = sf.read(P / "media/s2/stems/S2-amb.wav", always_2d=True)
s2musst, _ = sf.read(P / "media/s2/stems/S2-music.wav", always_2d=True)
s2mix, _ = sf.read(P / "media/s2/S2-mix.wav", always_2d=True)
# check the recomputed Scene 2 music against its own stem before its end fade (20 to 26.3 s; no carve there)
i0, i1 = int(20.0 * SR), int(26.3 * SR)
recon_err_db = 20 * np.log10(np.abs(s2mus_nofade[i0:i1] - s2musst[i0:i1]).max() / np.abs(s2musst[i0:i1]).max() + 1e-15)
s2j = s2pre.copy()
TAIL = int(0.5 * SR)                                    # Scene 2's music without its 0.15 s end fade (last 0.5 s
s2mus_join = s2musst.copy(); s2mus_join[-TAIL:] = s2mus_nofade[-TAIL:]   # only, so its speech carve stays)
s2j += s2mus_join - s2musst
fout_flash = np.cos(np.linspace(0, np.pi / 2, NP))[:, None] ** 2
s2j[-NP:] -= s2amb[-NP:] * (1 - fout_flash)             # classroom beds out across the flash (equal power)
s2j[-NP:] += pre_amb                                    # kitchen beds in under the flash
joint = np.concatenate([s2j, mix_g])
joint = fades(joint, 0.0, 0.15)                         # Scene 3's file ends with a 0.15 s fade (runs on when joined)
yj = limit(joint)
y3 = yj[N2:]
sf.write(OUT / "S3-mix.wav", y3, SR, subtype="PCM_24")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "S3-mix.wav"), "-c:a", "libmp3lame", "-b:a", "256k",
                str(OUT / "S3-mix.mp3")], check=True)
sf.write(P / "media/s2s3-join.wav", yj[N2 - 6 * SR:N2 + 6 * SR], SR, subtype="PCM_24")
s12, _ = sf.read(P / "media/preview/S1S2-join.wav", always_2d=True)
s123 = np.concatenate([s12[:N1 + NT], yj])
sf.write(P / "media/preview/S1S2S3-join.wav", s123, SR, subtype="PCM_24")

# ---------- 7. join measurements ----------
def db(x): return round(float(20 * np.log10(x + 1e-15)), 2)


def rms_db(x): return db(np.sqrt((x ** 2).mean()))


s2voice, _ = sf.read(P / "media/s2/stems/S2-voice.wav", always_2d=True)
mus_all = np.concatenate([s2mus_join, bus["music"] * 10 ** (gain / 20)])
amb_all = np.concatenate([np.concatenate([s2amb[:-NP], s2amb[-NP:] * fout_flash + pre_amb]), bus["amb"] * 10 ** (gain / 20)])
J = N2; ms = int(0.01 * SR)
same_as_s2 = db(np.abs(yj[:N2 - NP] - s2mix[:N2 - NP]).max())
qrt = lambda x, a: rms_db(x[J + int(a * SR):J + int((a + 0.25) * SR)])
join = dict(
    s2_music_recompute_error_db_rel_peak=round(float(recon_err_db), 1),
    joined_equals_S2_mix_until_flash_max_diff_dbfs=same_as_s2,
    joined_equals_S1S2_join_until_scene2=db(np.abs(s123[:N1 + NT] - s12[:N1 + NT]).max()),
    voice_lufs_S2_stem=round(lufs(s2voice), 2), voice_lufs_S3_stem=round(lufs(bus["voice"] * 10 ** (gain / 20)), 2),
    music_step_at_join=round(float(np.abs(mus_all[J] - mus_all[J - 1]).max()), 5),
    music_typical_step=round(float(np.median(np.abs(np.diff(mus_all[J - SR:J + SR], axis=0)).max(1))), 5),
    music_rms_db_quarter_seconds_around_join={f"{a:+.2f}": qrt(mus_all, a) for a in [-1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75]},
    # the music from the flash (Scene 2 26.2 s) to Scene 3 1.0 s, where both scenes hold -8.5 under speech, against
    # one uninterrupted read of the track: any jump, gap or offset at the join would show here
    music_vs_uninterrupted_read_max_diff_dbfs=db(np.abs(mus_all[J - NP:J + SR] - ml[a2 + N2 - NP:a2 + N2 + SR] *
        10 ** (flatl[a2 + N2 - NP:a2 + N2 + SR] / 20)[:, None] * MUS_POST * 10 ** (-8.5 / 20)).max()),
    amb_rms_db_s2_25_9_to_26_2=rms_db(amb_all[J - int(0.6 * SR):J - NP]),
    amb_rms_db_flash=rms_db(amb_all[J - NP:J]),
    amb_rms_db_s3_0_0_to_0_3=rms_db(amb_all[J:J + NP]),
    amb_rms_db_s3_0_3_to_0_6=rms_db(amb_all[J + NP:J + 2 * NP]),
    mix_max_step_within_10ms_of_join=round(float(np.abs(np.diff(yj[J - ms:J + ms], axis=0)).max()), 5),
    mix_max_step_within_10ms_of_flash_start=round(float(np.abs(np.diff(yj[J - NP - ms:J - NP + ms], axis=0)).max()), 5),
    mix_typical_step=round(float(np.median(np.abs(np.diff(yj[J - SR:J + SR], axis=0)).max(1))), 5),
    mix_p99_step_2s_around=round(float(np.percentile(np.abs(np.diff(yj[J - SR:J + SR], axis=0)).max(1), 99)), 5),
    # the largest sample step in every 20 ms window of Scene 3's first 3 s: the join window should not stand out
    mix_max_step_per_20ms_s3_0_to_3_median=round(float(np.median([np.abs(np.diff(yj[J + i:J + i + 960], axis=0)).max()
                                                                 for i in range(0, 3 * SR, 960)])), 5),
    mix_max_step_per_20ms_s3_0_to_3_p90=round(float(np.percentile([np.abs(np.diff(yj[J + i:J + i + 960], axis=0)).max()
                                                                  for i in range(0, 3 * SR, 960)], 90)), 5),
)
lines = {}
for c in cues:
    if c["stem"] == "voice":
        a, b = int(c["start"] * SR), int(c["end"] * SR)
        c["line_lufs_after_gain_db"] = round(lufs(bus["voice"][a:b] * 10 ** (gain / 20)), 2); lines[c["id"]] = c["line_lufs_after_gain_db"]
json.dump(dict(scene="S3", duration=DUR, sample_rate=SR, speech_level_lufs_premaster=round(S, 2),
               master_gain_db=round(gain, 2), premaster_peak_dbfs_after_gain=round(pre, 2), limiter=LIM,
               shots=CUTS, speech_regions=[(round(a, 2), round(e, 2)) for a, e in speech_regions], join_check=join,
               cues=sorted(cues, key=lambda c: c["start"])),
          open(OUT / "S3-cues.json", "w"), indent=1)
for kk, x in bus.items(): print(kk, "peak after gain", round(20 * np.log10(np.abs(x).max() + 1e-12) + gain, 1))
print(f"speech {S:.1f}  gain {gain:+.1f}  pre-limiter peak {pre:+.1f} dBFS  lines {lines}")
print("speech regions", [(round(a, 2), round(e, 2)) for a, e in speech_regions])
print(json.dumps(join, indent=1))
