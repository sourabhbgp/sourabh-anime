"""Reel 13 "Poora", first half sound (Sourabh's notes 2026-12-02, HALF1-SOUND-BRIEF.md):
Scene 1 (28.0) + day-two transition (1.0) + Scene 2 (26.5) + Scene 3 RETIMED (24.5) = 80.0 s, one mix, limited once.

1. Scene 3 pauses tightened: 0.45 to 0.8 s between speakers, short breaths inside Maa's line 2, one held beat
   (0.9 s, his wet eyes, the forced smile) before "Achha tha". New cut and line times: S3_CUTS / S3 voice pieces below,
   written to s3anim/timing-s3.json (old one kept as timing-s3-ref.json) and S3-PLAN.md.
2. One continuous music bed ("At Rest", Kevin MacLeod, CC BY 4.0, PLACEHOLDER), one read of the track from 0.70 s for
   the whole 80 s, no fade-out or restart anywhere: Scene 1's end fade, the transition's silence-and-return, Scene 2's
   26 dB dip and Scene 3's near-silent dips are replaced by gentle lowerings (2 to 3 s ramps, at most a few dB under the
   running level). The only near-silence left is the hook (0 to 1.7 s), where the music has not yet entered (rule:
   no music in the hook).
Scenes 1 and 2 (and the transition): voice, fx and amb are their approved stems as they are (every time unchanged);
only the music stem is new. The classroom beds fade out across the white flash, the kitchen beds come in under it
(as build_s3.py). Approved files under media/s1, media/s2, media/s3 are not touched.

Writes media/half1/HALF1-mix.wav (48 kHz, 24-bit), HALF1-mix.mp3, stems/HALF1-{voice,fx,amb,music,premaster}.wav,
S3-mix.wav (Scene 3 part of the limited half, retimed), stems/S3-*.wav, cues.json, checks.json.
Fix 2 (2026-12-02, HALF1-FIX2-BRIEF.md): Scene 3 is 25.5 s: shot 06 holds 1.0 s longer on his closed eyes under her hand
(cut to 07 at 22.5, was 21.5); everything of shot 07 (sizzle back, burner up, the door leaving squeak, the beds' rises)
moves +1.0; every voice and every earlier SFX keeps its time. The music runs on under the hold (no drop) and only rises
from the cut. The placeholder's own two rests in Scene 3 (half 68.0 to 68.5 and 75.5 to 76.05: the old chord decays to
-60 / -40 dB before the next) are bridged with a held copy of the chord that sounds just before each rest (its averaged
spectrum, resynthesised as a soft pad), crossfaded in under the decay and out under the next chord (TECH #6).
Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy/sound/half1/build_half1.py
"""
import json, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

P = Path("projects/reel13-story-copy")
OUT = P / "media/half1"; ST = OUT / "stems"; ST.mkdir(parents=True, exist_ok=True)
FS1 = P / "media/s1/src/freesound"; FS3 = P / "media/s3/src/freesound"; MU = P / "media/s1/src/music"
SR = 48000
S1DUR, TR, S2DUR, S3DUR = 28.0, 1.0, 26.5, 25.5
N1, NT, N2, N3 = (int(SR * d) for d in (S1DUR, TR, S2DUR, S3DUR))
A2 = N1 + NT; A3 = A2 + N2; NH = A3 + N3; HDUR = NH / SR          # Scene 2 starts 29.0, Scene 3 55.5, end 80.0
T3 = A3 / SR
PRE = 0.3; NP = int(SR * PRE)            # the white flash: Scene 2's last 0.3 s
SPEECH = -20.0; HIT_PEAK = -2.5; SPEECH_OUT = -11.2
LIM = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000"
LAT = int(0.001 * SR)

# ---------- Scene 3 new timing (scene time) ----------
S3_CUTS = [("S3-01a", 0.0), ("S3-01b", 2.5), ("S3-02a", 3.7), ("S3-03a", 6.75), ("S3-03b", 10.1), ("S3-04a", 13.1),
           ("S3-04b", 14.85), ("S3-05a", 17.25), ("S3-06a", 19.05), ("S3-07a", 22.5)]
S3_SHOTS = [("01", 0.0, 3.7), ("02", 3.7, 6.75), ("03", 6.75, 13.1), ("04", 13.1, 17.25), ("05", 17.25, 19.05),
            ("06", 19.05, 22.5), ("07", 22.5, S3DUR)]
OLD_CUTS = {"S3-01a": 0.0, "S3-01b": 2.5, "S3-02a": 4.23, "S3-03a": 8.6, "S3-03b": 13.7, "S3-04a": 18.67,
            "S3-04b": 23.2, "S3-05a": 27.73, "S3-06a": 31.67, "S3-07a": 37.37}


# ---------- helpers (as build_s1/2/3) ----------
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


IR = np.stack([make_ir(0.40, 4, 7), make_ir(0.40, 4, 9)], 1)     # the kitchen (as build_s3.py)


def room(x, under_db):
    m = x.mean(1)
    wet = np.stack([fftconvolve(m, IR[:, 0])[:len(m)], fftconvolve(m, IR[:, 1])[:len(m)]], 1)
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


def rd(f):
    x, sr = sf.read(P / "media" / f, always_2d=True); assert sr == SR; return x


# ================= Scene 3, retimed (scene time; the bus is Scene 3 only) =================
N = N3
bus = {k: np.zeros((N, 2)) for k in ["voice", "fx", "amb"]}
prebus = np.zeros((NP, 2))
cues3 = []


def place(stem, x, t0, cue):
    a = int(round(t0 * SR)); b = min(N, a + len(x))
    if a < 0: x = x[-a:]; a = 0; b = min(N, len(x))
    bus[stem][a:b] += x[:b - a]
    cue.update(stem=stem, start=round(a / SR, 3), end=round(b / SR, 3)); cues3.append(cue)


V = P / "voice/s3/v2"
VCHAIN = "highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=2:release=80:knee=6:makeup=1"
speech3 = []


def voice_line(vid, fname, pieces, pan_p, wet_under, tail_from, note, words_take):
    """pieces: (take in, take out, shift) with scene time = take time + shift. The take is cut in the middle of its own
    pauses; only the shifts close or open them. words_take: (take start, take end) of each phrase (-40 dB), for the
    timing table. The tail after `tail_from` (take time) keeps its natural level (as build_s3.py)."""
    src = load(V / fname, ch=1)
    t0 = pieces[0][0] + pieces[0][2]
    L = int(round((pieces[-1][1] + pieces[-1][2] - t0) * SR)) + 1
    line = np.zeros((L, 2)); tail_k = None
    for i, (s0, s1, sh) in enumerate(pieces):
        seg = np.repeat(src[int(round(s0 * SR)):int(round(s1 * SR))], 2, 1)
        seg = fades(seg, 0.01 if i == 0 else 0.03, 0.12 if i == len(pieces) - 1 else 0.03)
        a = int(round((s0 + sh - t0) * SR)); line[a:a + len(seg)] += seg[:L - a]
        if tail_from is not None and s0 <= tail_from < s1: tail_k = int(round((tail_from + sh - t0) * SR))
    line = ff(line, VCHAIN)
    k = len(line) if tail_k is None else tail_k
    words, rides = phrase_ride(line[:k])
    g = SPEECH - lufs(words)
    line = np.concatenate([words, line[k:]]) * 10 ** (g / 20)
    line = room(line, wet_under); line = pan(line, pan_p); line = fades(line, 0.0, 0.05)
    shift_of = lambda tt: next(sh for s0, s1, sh in pieces if s0 <= tt < s1)
    phrases = [(round(a + shift_of(a), 2), round(b + shift_of(a), 2)) for a, b in words_take]
    place("voice", line, t0, dict(id=vid, file=f"voice/s3/v2/{fname}", pieces=pieces, gain_db=round(float(g), 2),
                                  chain=f"{VCHAIN}, kitchen IR wet -{wet_under} dB, pan {pan_p:+.2f}",
                                  phrase_rides=rides, phrases_scene=phrases, note=note))
    speech3.append((phrases[0][0], phrases[-1][1]))
    return phrases


# phrase bounds in each take (-40 dB, 10 ms RMS, gaps under 0.12 s merged)
PH = {}
PH["maa1"] = voice_line("maa1", "maa1-maa-c.mp3", [(0.0, 2.03, 4.82)], 0.25, 18, None,
                        'MAA "Le beta, tera tiffin." first word 5.00 (was 6.90)', [(0.18, 1.79)])
PH["maa2"] = voice_line("maa2", "maa2-maa-c.mp3",
                        [(0.0, 1.79, 6.63), (1.79, 3.355, 6.67), (3.355, 4.495, 7.00), (4.495, 5.99, 7.10)], 0.0, 20, None,
                        'MAA "Maaf karna beta... / kal bhi jal gaya tha na? / Meri aankhein... / ab theek se dikhta nahi." '
                        'on 7.10 / 8.65 / 10.55 / 11.90 (was 8.8 / 10.2 / 14.2 / 16.1): breaths 0.45 / 0.75 / 0.55 s '
                        '(the take itself has 0.41 / 0.42 / 0.45)',
                        [(0.47, 1.57), (1.98, 3.13), (3.55, 4.35), (4.80, 5.85)])
PH["boy3"] = voice_line("boy3", "boy3-single-f.mp3", [(0.0, 1.44, 13.55), (1.44, 3.44, 13.95)], -0.05, 20, None,
                        'BOY "Koi baat nahi, Mummy. / Achha tha. Sach mein." on 13.70 / 15.64 (was 23.9): the one held '
                        'beat, 0.90 s, before "Achha tha" (the take has 0.50), his wet eyes and the forced smile',
                        [(0.15, 1.19), (1.69, 2.23), (2.69, 3.15)])
PH["boy4"] = voice_line("boy4", "boy4-single-e.mp3", [(0.0, 1.68, 17.64)], -0.2, 18, 1.26,
                        'BOY "Thank you, Mummy." word on 17.90 (was 30.1), in-breath before and out-breath after kept',
                        [(0.26, 1.26)])
PH["maa5"] = voice_line("maa5", "maa5-maa-a.mp3", [(0.0, 1.5, 19.14)], 0.2, 18, None,
                        'MAA "Thank you, beta." word on 19.60 (was 34.0)', [(0.46, 1.12)])
S = lufs(bus["voice"])

TIF = FS1 / "fs-739413_6617261-hq.mp3"


def hit(cid, src, w0, w1, at, rel_db, chain, note, fin=0.004, fout=0.12, wid=0.4, pan_p=None, wet=16, tame=True, align="peak"):
    x = load(src, w0, w1 - w0); x = ff(x, chain)
    pk = peak_t(x) / SR if align == "peak" else 0.0
    x = fades(x, fin, fout); x = width(x, wid)
    if tame: x = ff(x, "acompressor=threshold=0.03:ratio=6:attack=0.2:release=80:knee=4:detection=peak:makeup=1")
    g = S + rel_db - lufs(x, False)
    cap = HIT_PEAK - (SPEECH_OUT - S) - 20 * np.log10(np.abs(x).max())
    g = min(g, cap); x *= 10 ** (g / 20)
    x = np.concatenate([x, np.zeros((int(0.5 * SR), 2))]); x = room(x, wet)
    if pan_p is not None: x = pan(x, pan_p) * 0.8 + x * 0.2
    place("fx", x, at - pk, dict(id=cid, file=str(src.relative_to(P)), src_in=w0, src_out=w1, gain_db=round(float(g), 2),
                                 at=round(at, 3), align=align, chain=f"{chain}, kitchen IR -{wet} dB", note=note))


# the same sounds as build_s3.py, at the new picture times
hit("door_open", FS3 / "fs-814857_17582677-hq.mp3", 3.6, 5.3, 2.5, -12, "highpass=f=150,lowpass=f=7000",
    "hinge squeak across the room (left), peak on the cut to S3-01b (2.5, unchanged)", fin=0.08, fout=0.3, wid=0.3, pan_p=-0.45, wet=8)
hit("cloth_hold_out", FS3 / "fs-481075_6652872-hq.mp3", 1.75, 3.05, 3.95, -22, "highpass=f=250,lowpass=f=9000",
    "gamchha rustle as she turns and holds it out (S3-02 from 3.7; was 4.55)", fin=0.08, fout=0.3, wid=0.3, pan_p=0.25, wet=16, align="start")
hit("cloth_take", FS3 / "fs-712585_365075-hq.mp3", 0.0, 1.15, 17.30, -19, "highpass=f=200,lowpass=f=4500",
    "both his hands close on the knot (S3-05 from 17.25; was 28.25)", fin=0.05, fout=0.3, wid=0.2, pan_p=-0.1, wet=18, align="start")
hit("tiffin_inside", TIF, 5.90, 6.20, 17.70, -26, "highpass=f=200,lowpass=f=2400",
    "the steel box settles inside the cloth (was 28.95)", fin=0.005, fout=0.12, wid=0.0, pan_p=-0.1, wet=18)
hit("bangle", FS3 / "fs-646777_11830391-hq.mp3", 0.0, 0.84, 19.30, -24, "highpass=f=600,lowpass=f=11000",
    "her bangles as her hand comes up to his face (S3-06 from 19.05; was 32.15)", fin=0.003, fout=0.25, wid=0.2, pan_p=0.25, wet=18, tame=False)
hit("door_leave", FS3 / "fs-814857_17582677-hq.mp3", 3.6, 5.3, 23.7, -11, "highpass=f=150,lowpass=f=9000",
    "the same door, close, as he pulls it to leave (S3-07 from 22.5 after the fix-2 hold; was 22.7, 38.6)", fin=0.08, fout=0.3, wid=0.3, pan_p=-0.2, wet=13)

# kitchen beds with the 0.3 s pre-roll under the white flash
NB = NP + N; TB = -PRE


def bed_read(f, ss, ch=2):
    x = load(f, ss, (NB / SR) + 0.1, ch=ch)
    if ch == 1: x = np.repeat(x, 2, 1)
    return np.pad(x, ((0, max(0, NB - len(x))), (0, 0)))[:NB]


RAIN = FS3 / "fs-557376_6652872-hq.mp3"; RAIN_IN = 60.0
rain = bed_read(RAIN, RAIN_IN)
rain_wall = width(ff(rain, "highpass=f=200,lowpass=f=2600,equalizer=f=1200:t=q:w=1.2:g=-2"), 0.6)
rain_door = width(ff(rain, "highpass=f=300,lowpass=f=9000"), 0.8); rain_door = pan(rain_door, -0.35) * 0.7 + rain_door * 0.3
TAME = "acompressor=threshold=0.2:ratio=8:attack=0.1:release=40:knee=3:detection=peak:makeup=1"
BURN = FS3 / "fs-450798_612689-hq.mp3"
burner = bed_read(BURN, 3.0)     # 3.0 to 27.8 s of the file: ends before its voice at 33 s, so no crossfade is needed now
burner = ff(burner, "highpass=f=250,lowpass=f=9000"); burner = pan(burner, 0.1) * 0.7 + burner * 0.3
SIZ = FS3 / "fs-538705_10740496-hq.mp3"
SIZB_AT = 22.1
siz = np.zeros((NB, 2)); sa = load(SIZ, 3.0, 19.0, ch=2); siz[:len(sa)] = sa[:NB]
sb = load(SIZ, 15.2, 5.0, ch=2); b0 = int((SIZB_AT - TB) * SR); sizb = np.zeros((NB, 2)); sizb[b0:b0 + len(sb)] = sb[:NB - b0]
siz = ff(siz, "highpass=f=400,lowpass=f=10000," + TAME); sizb = ff(sizb, "highpass=f=400,lowpass=f=10000," + TAME)
sizb *= 10 ** ((lufs(siz[:int(15 * SR)], False) - lufs(sb, False)) / 20)
siz = pan(siz, 0.1) * 0.6 + siz * 0.4; sizb = pan(sizb, 0.1) * 0.6 + sizb * 0.4
rng = np.random.default_rng(15)
g0 = np.cumsum(rng.standard_normal((NB, 2)), 0); g0 -= np.convolve(g0[:, 0], np.ones(4800) / 4800, "same")[:, None]
g0 = sosfilt(butter(2, [60, 900], "bandpass", fs=SR, output="sos"), g0, axis=0)
glue = g0 * 10 ** ((np.convolve(rng.standard_normal(NB), np.ones(SR) / SR, "same") * 40) / 20)[:, None]

# the same shapes as build_s3.py, moved to the new cuts (dB under speech)
bed_shape = {
    "rain_wall": [(-0.3, -27), (4.8, -27), (6.75, -28), (12.9, -28), (13.4, -26.5), (17.2, -27), (19.0, -27.5), (22.5, -26), (S3DUR, -26)],
    "rain_door": [(-0.3, -60), (2.1, -60), (2.9, -23), (3.7, -25), (4.8, -31), (6.75, -34), (22.5, -34), (23.2, -31),
                  (24.4, -21), (S3DUR, -20)],
    "burner": [(-0.3, -24), (0.0, -23), (1.1, -18), (2.0, -18), (2.9, -23), (3.7, -28), (4.8, -32), (6.75, -36), (17.25, -36),
               (17.6, -33), (22.5, -33), (23.1, -28), (S3DUR, -28)],
    "sizzle": [(-0.3, -20), (0.0, -19), (1.1, -14), (2.0, -14), (2.9, -21), (3.7, -24), (4.8, -30), (6.75, -36), (12.0, -38),
               (13.1, -70), (S3DUR, -70)],
    "sizzle_b": [(-0.3, -70), (SIZB_AT, -70), (22.5, -32), (23.3, -25), (S3DUR, -25)],
    "room_glue": [(-0.3, -40), (S3DUR, -40)],
}
beds = {"rain_wall": rain_wall, "rain_door": rain_door, "burner": burner, "sizzle": siz, "sizzle_b": sizb, "room_glue": glue}
fin_pre = np.sin(np.linspace(0, np.pi / 2, NP))[:, None] ** 2
for cid, x in beds.items():
    ref = lufs(x[np.abs(x).max(1) > 1e-7], False)
    y = x * 10 ** ((S - ref) / 20) * env_from(bed_shape[cid], NB, TB)
    prebus[:] += y[:NP] * fin_pre
    place("amb", y[NP:], 0.0, dict(id=cid, level_vs_speech_db=bed_shape[cid], note="0.3 s pre-roll under Scene 2's white flash"))

gain3 = SPEECH_OUT - S
# voice peak tamer, as build_s3.py
k = 10 ** ((gain3 - 1.8) / 20)
vl = ff(bus["voice"] * k, "aresample=192000,alimiter=limit=0.891:attack=1:release=60:asc=1:level=0,aresample=48000") / k
bus["voice"] = np.concatenate([vl[LAT:], np.zeros((LAT, 2))])
s3 = {kk: x * 10 ** (gain3 / 20) for kk, x in bus.items()}       # post-gain, like the approved stems
pre_amb = prebus * 10 ** (gain3 / 20)

# ================= the whole half: approved Scene 1, transition, Scene 2 stems + retimed Scene 3 =================
H = {kk: np.zeros((NH, 2)) for kk in ["voice", "fx", "amb", "music"]}
for kk in ["voice", "fx", "amb"]:
    H[kk][:N1] = rd(f"s1/stems/S1-{kk}.wav")[:N1]
    if kk != "voice": H[kk][N1:A2] = rd(f"s2/stems/T-{kk}.wav")[:NT]
    H[kk][A2:A3] = rd(f"s2/stems/S2-{kk}.wav")[:N2]
    H[kk][A3:] = s3[kk]
# the flash: classroom beds out (equal power), kitchen beds in
fout_flash = np.cos(np.linspace(0, np.pi / 2, NP))[:, None] ** 2
H["amb"][A3 - NP:A3] = H["amb"][A3 - NP:A3] * fout_flash + pre_amb

# ---------- one continuous music bed ----------
MF = MU / "km-At Rest.mp3"
m1 = load(MF, 0.70, S1DUR, ch=2); ref1 = lufs(m1, False)
w = 2 * SR
yk = kw(m1); pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flat1 = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
ref2 = lufs(m1 * 10 ** (flat1 / 20)[:, None], False)              # Scene 1's level reference (as build_s3.py)
ml = load(MF, 0.70, HDUR + 2.0, ch=2)
yk = kw(ml); pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flatl = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
MUS_POST = 10 ** ((SPEECH_OUT - ref2) / 20)
mraw = ml[:NH] * 10 ** (flatl[:NH] / 20)[:, None] * MUS_POST     # music at speech level (0 dB on the envelope = speech)


def held_chord(x, src, dur, seed, nfft=8192):
    """the chord sounding in x[src] held for dur s: its averaged magnitude spectrum, random phases, overlap-added"""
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


# (source window = the chord before the rest, bridge in, full, out start, out end, level vs the source in dB), half time
BRIDGES = [((65.85, 66.85), 67.2, 67.75, 68.62, 68.85, -3.0),    # "dikhta nahi" to the cut on his face (new chord 68.6)
           ((74.55, 75.30), 75.15, 75.55, 76.12, 76.35, -3.0)]   # her hand on his cheek after "Thank you, beta" (chord 76.1)
bridge_log = []
for k, (srcw, t0, t1, t2, t3, lvl) in enumerate(BRIDGES):
    held = held_chord(mraw, srcw, t3 - t0, 70 + k) * 10 ** (lvl / 20)
    tt = t0 + np.arange(len(held)) / SR
    g = np.interp(tt, [t0, t1, t2, t3], [0, 1, 1, 0])
    g = np.sin(g * np.pi / 2)[:, None] ** 2
    i0 = int(t0 * SR); mraw[i0:i0 + len(held)] += held * g
    bridge_log.append(dict(source=srcw, fade_in=[t0, t1], fade_out=[t2, t3], level_db_vs_source=lvl))

# the envelope (dB vs speech, half time). OLD = the approved scene shapes as they played in the S1S2S3 preview.
S1_SHAPE = [(0, -60), (1.7, -40), (3.2, -17), (6.3, -17), (6.9, -14.5), (7.7, -17), (9.6, -17), (10.2, -17), (11.7, -17),
            (12.1, -17), (17.0, -17), (18.2, -15), (20.0, -13), (22.8, -13), (24.4, -14), (25.2, -16), (26.2, -14), (27.5, -13)]
S2_OLD = [(0, -21), (0.45, -18), (1.7, -18), (2.05, -17), (8.7, -17), (10.0, -16), (12.3, -13.5), (13.8, -9.5), (15.4, -9.5),
          (16.8, -13.5), (18.1, -16), (18.6, -26), (19.3, -26), (20.4, -11.5), (25.3, -11.5), (26.2, -8.5), (26.5, -8.5)]
S3_OLD = [(0, -8.5), (1.0, -8.5), (2.5, -10), (4.2, -10), (6.5, -14.5), (8.5, -15), (8.75, -18), (10.0, -18.5), (12.6, -18),
          (13.9, -15), (14.2, -14), (17.4, -13.5), (18.8, -8.5), (23.4, -8), (23.7, -14.5), (27.0, -14.5), (27.9, -10.5),
          (29.7, -10.5), (30.0, -14.5), (31.2, -15.5), (32.2, -22), (36.0, -24), (37.4, -11), (38.4, -8.5), (41.6, -8)]
OLD_ENV = {"S1": S1_SHAPE + [(28.0, -15), ("fade", "0.5 s fade to silence on 27.5 to 28.0")],
           "T": [(0, -60), (0.15, -48), (0.6, -28), (1.0, -21)], "S2": S2_OLD, "S3": S3_OLD}
# NEW: Scene 1 as approved to 27.5; held through the transition (no fade, no silence); glides to the bully line's -17;
# Scene 2 as approved but the lid dip is a 4 dB lowering (2.0 s down, 1.6 s up, back over the close window rain by 20.2); Scene 3 reshaped on the new cuts.
S2_NEW = [(2.0, -17), (8.7, -17), (10.0, -16), (12.3, -13.5), (13.8, -9.5), (15.4, -9.5), (16.6, -13.5),
          (18.6, -17.5), (19.0, -17.5), (20.6, -11.5), (25.3, -11.5), (26.2, -8.5)]
S3_NEW = [(0.0, -8.5), (1.0, -8.5), (2.5, -10), (3.7, -11), (4.8, -14.5), (6.6, -14.5), (8.4, -16.5), (10.4, -16.5),
          (12.9, -14.5), (17.2, -14.5), (19.5, -18), (20.4, -18), (21.2, -16.5), (22.5, -13.5), (23.6, -9.5),
          (S3DUR, -8.5)]                                  # fix 2: the hold on his closed eyes 21.1 to 22.5
ENV = S1_SHAPE + [(28.0, -13), (29.0, -13.5)] + [(29.0 + t, d) for t, d in S2_NEW] + [(T3 + t, d) for t, d in S3_NEW]
ENV = sorted(dict(ENV).items())
music = mraw * env_from(ENV, NH)

# carve 2.5 dB at 1 to 4 kHz in music and the new Scene 3 beds while people speak (Scenes 1 and 2 beds already carry it)
S1C = json.load(open(P / "media/s1/S1-cues.json")); S2C = json.load(open(P / "media/s2/S2-cues.json"))
speech = [(c["start"], c["end"]) for c in S1C["cues"] if c["stem"] == "voice"] + \
         [(29.0 + a, 29.0 + b) for a, b in S2C["speech_regions"]] + [(T3 + a, T3 + b) for a, b in speech3]


def carve_of(regions, n, t0=0.0):
    c = np.zeros(n)
    for a, e in regions:
        i0, i1 = int(max(0, a - 0.15 - t0) * SR), int(min(n / SR, e + 0.2 - t0) * SR)
        if i1 > i0: c[i0:i1] = 1
    return np.convolve(c, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same")[:, None]


def carve(x, c):
    band = sosfilt(butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), x, axis=0)
    return x - band * (1 - 10 ** (-2.5 / 20)) * c


H["music"] = carve(music, carve_of(speech, NH))
H["amb"][A3:] = carve(H["amb"][A3:], carve_of(speech3, N3))

# ---------- master: one limiter over the whole half ----------
mix = sum(H.values())
pre_peak = 20 * np.log10(np.abs(mix).max())
for kk, x in H.items(): sf.write(ST / f"HALF1-{kk}.wav", x, SR, subtype="FLOAT")
sf.write(ST / "HALF1-premaster.wav", mix, SR, subtype="FLOAT")
y = ff(fades(mix, 0.0, 0.15), LIM)          # 0.15 s fade at the very end of the file only (Scene 4 runs on)
y = np.concatenate([y[LAT:], np.zeros((LAT, 2))])
sf.write(OUT / "HALF1-mix.wav", y, SR, subtype="PCM_24")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "HALF1-mix.wav"), "-c:a", "libmp3lame", "-b:a", "256k",
                str(OUT / "HALF1-mix.mp3")], check=True)
sf.write(OUT / "S3-mix.wav", y[A3:], SR, subtype="PCM_24")
for kk, x in H.items(): sf.write(ST / f"S3-{kk}.wav", x[A3:], SR, subtype="FLOAT")

json.dump(dict(
    duration=HDUR, sample_rate=SR, layout=dict(S1=[0.0, 28.0], transition=[28.0, 29.0], S2=[29.0, 55.5], S3=[55.5, HDUR]),
    s3_speech_premaster_lufs=round(S, 2), s3_master_gain_db=round(gain3, 2), premaster_peak_dbfs=round(pre_peak, 2), limiter=LIM,
    music=dict(file="media/s1/src/music/km-At Rest.mp3", src_in=0.70, src_out=round(0.70 + HDUR, 2), held_chord_bridges=bridge_log,
               note='PLACEHOLDER "At Rest" by Kevin MacLeod (incompetech.com), CC BY 4.0: one read, no restart',
               envelope_new_db_vs_speech_half_time=ENV, envelope_old_db_vs_speech_scene_time=OLD_ENV),
    s3_cuts_new=S3_CUTS, s3_cuts_old=OLD_CUTS, s3_shots=S3_SHOTS, s3_phrases=PH, speech_regions_half=speech,
    s3_cues=sorted(cues3, key=lambda c: c["start"])), open(OUT / "cues.json", "w"), indent=1)
print(f"S3 speech {S:.2f}  gain {gain3:+.2f}  premaster peak {pre_peak:+.2f} dBFS")
print("phrases", PH)
