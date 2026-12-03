"""Reel 13 "Poora", Scene 2 sound (reference 0:27.9 to 0:54.4, 26.5 s): day two, the public shaming.

Built the same way as Scene 1 (sound/s1/build_s1.py): same classroom impulse response, same rain beds and murmur
(read from the same files, continuing exactly where Scene 1 stops), same speech level and master, same placeholder
music ("At Rest" by Kevin MacLeod, CC BY 4.0) continuing from Scene 1's last sample with the same level maths.

Writes media/s2/S2-mix.wav (48 kHz stereo), S2-mix.mp3, S2-cues.json, stems in media/s2/stems/, the 1.0 s day-two
transition audio media/s2/day2-transition.wav (Scene 1's beds running on, the music coming back, a far Indian school
bell; picture: s1anim/day2_transition.py, plan director/DAY2-TRANSITION.md), and the joined audio
media/preview/S1S2-join.wav = Scene 1's own S1-mix.wav (unchanged) + the transition + S2-mix.wav, sample exact.
Every layer that continues from Scene 1 reads from Scene 1's offset + 28 s + 1.0 s (the transition in between).
Shots (scene time): 1 lid 0-2.2 | 2 bully 2.2-4.93 | 3 KID2 4.93-7.2 | 4 high wide 7.2-15.27 | 5 eats, shuts lid
15.27-19.53 | 6 window 19.53-26.2 | 7 white flash 26.2-26.5.
Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy/sound/s2/build_s2.py
"""
import json, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

P = Path("projects/reel13-story-copy")
OUT = P / "media/s2"; ST = OUT / "stems"; ST.mkdir(parents=True, exist_ok=True)
FS1 = P / "media/s1/src/freesound"; FS2 = P / "media/s2/src/freesound"; MU = P / "media/s1/src/music"
SR = 48000; DUR = 26.5; N = int(SR * DUR)
S1DUR = 28.0; N1 = int(SR * S1DUR)          # Scene 1 length: every continuing layer is read from S1's offset + 28 s
TR = 1.0; NT = int(SR * TR)                 # the day-two transition between the scenes (director/DAY2-TRANSITION.md)
SPEECH = -20.0          # every spoken line levelled to this before the master gain (as Scene 1)
HIT_PEAK = -2.5         # dBFS after the master gain, for tiffin hits (pre-limiter peak rule)
SPEECH_OUT = -11.2      # speech loudness after the master gain (Scene 1's value: S1-mix measured -14.4 LUFS)
LIM = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000"
LAT = int(0.001 * SR)   # limiter lookahead, removed so the picture stays sample exact


# ---------- helpers (as Scene 1) ----------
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


def onset(x, thr_db=-40):
    m = np.abs(x).max(1); return int(np.argmax(m > 10 ** (thr_db / 20)))


def fades(x, fin, fout):
    x = x.copy(); a, b = int(fin * SR), int(fout * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a))[:, None] ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))[:, None] ** 2
    return x


def make_ir(rt, pre_ms, seed):
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for d, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(d * SR)] += g
    return ir / np.abs(ir).max() * 0.9


IR = np.stack([make_ir(0.65, 7, 3), make_ir(0.65, 7, 5)], 1)   # the same classroom as Scene 1 (RT60 0.65 s)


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


def env_from(points, n=N):
    t = np.arange(n) / SR; ts, ds = zip(*points)
    return 10 ** (np.interp(t, ts, ds) / 20)[:, None]


bus = {k: np.zeros((N, 2)) for k in ["voice", "fx", "amb", "music"]}
cues = []


def place(stem, x, t0, cue):
    a = int(round(t0 * SR)); b = min(N, a + len(x))
    if a < 0: x = x[-a:]; a = 0; b = min(N, len(x))
    bus[stem][a:b] += x[:b - a]
    cue.update(stem=stem, start=round(a / SR, 3), end=round(b / SR, 3)); cues.append(cue)


def phrase_ride(x, tol=1.5, maxc=4.0):  # as Scene 1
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


# ---------- 1. voices ----------
V = P / "voice/s2"
VCHAIN = "highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=2:release=80:knee=6:makeup=1"
speech_regions = []


def voice_line(vid, fname, s0, s1, at, off, pan_p, wet_under, extra_chain, laugh_from, note):
    """One take: words s0..laugh_from levelled to SPEECH+off (phrase ride); the laugh after keeps its natural level."""
    src = load(V / fname, ch=1)
    seg = fades(np.repeat(src[int(s0 * SR):int(s1 * SR)], 2, 1), 0.01, 0.12)
    on = onset(seg, -40) / SR
    t0 = at - on
    seg = ff(seg, VCHAIN + ("," + extra_chain if extra_chain else ""))
    k = int((laugh_from - s0) * SR)
    words, rides = phrase_ride(seg[:k])
    g = SPEECH + off - lufs(words)
    seg = np.concatenate([words, seg[k:]]) * 10 ** (g / 20)
    seg = room(seg, wet_under)
    seg = pan(seg, pan_p)
    seg = fades(seg, 0.0, 0.05)
    place("voice", seg, t0, dict(id=vid, file=f"voice/s2/{fname}", src_in=s0, src_out=s1, gain_db=round(float(g), 2),
                                 chain=f"{VCHAIN}{', ' + extra_chain if extra_chain else ''}, classroom IR wet -{wet_under} dB, pan {pan_p:+.2f}",
                                 phrase_rides=rides, speech_onset=round(at, 3), note=note))
    m = np.abs(words).max(1); act = np.flatnonzero(m > 10 ** (-45 / 20))
    speech_regions.append((t0 + act[0] / SR, t0 + act[-1] / SR))                      # the words
    lm = np.abs(seg[k:]).max(1); la = np.flatnonzero(lm > 10 ** (-45 / 20) * np.abs(seg).max())
    if len(la): speech_regions.append((t0 + (k + la[0]) / SR, t0 + (k + la[-1]) / SR))  # the laugh
    return t0


# BULLY take 2: words 0.1 to 3.0 s, a snort-laugh 3.25 to 3.9 s. Close, right of centre (he sits on the RIGHT).
# Onset 2.15: the reference bully speaks 30.0 to 32.3 (Whisper) = scene 2.1; our line is 0.5 s longer, so "diya?"
# ends right at KID2's start and his snort falls into KID2's pause after "Oye".
voice_line("bully", "bully-t2.mp3", 0.0, 4.25, 2.15, 0.0, 0.30, 19, "", 3.15,
           'Abey, teri mummy ne phir koyla bhej diya? + snort (ref "Did your mom pack you burnt food again?" 30.0)')
# KID2 take 1: "Oye" 0-0.3, "sab dekho" 0.7-1.3, "iska khaana phir jal gaya" 1.7-3.4, laugh 3.6-4.3. Mid-distance,
# standing right of centre behind the desks: a little lower, a touch darker, more classroom.
voice_line("kid2", "kid2-t1.mp3", 0.0, 4.6, 5.05, -1.0, 0.30, 12, "highshelf=f=6000:g=-2.5", 3.5,
           'Oye, sab dekho! Iska khaana phir jal gaya! + laugh (ref "Guys, look at his lunch!" from 32.9 = scene 5.0)')

S = lufs(bus["voice"])

# ---------- 2. foley ----------
TIF = FS1 / "fs-739413_6617261-hq.mp3"


def hit(cid, src, w0, w1, at, rel_db, chain, note, fin=0.004, fout=0.12, wid=0.4, pan_p=None, wet=16, tame=True, align="peak"):
    """align="peak": the transient lands on `at`; align="start": the sound starts at `at` (rising sounds such as a scrape)."""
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
    x = room(x, wet)
    if pan_p is not None: x = pan(x, pan_p) * 0.8 + x * 0.2
    place("fx", x, at - pk, dict(id=cid, file=str(src.relative_to(P)), src_in=w0, src_out=w1, gain_db=round(float(g), 2),
                                 transient_at=round(at, 3), chain=f"{chain}, classroom IR -{wet} dB", note=note))


# shot 1: the same close shot as Scene 1, so the same three tiffin sounds (a repeat that reads as "again")
hit("clip_left", TIF, 4.02, 4.55, 0.22, -7, "highpass=f=180,lowpass=f=12000", "left side clip flicks open (same cue as Scene 1)")
hit("clip_right", TIF, 10.36, 10.78, 0.55, -8, "highpass=f=180,lowpass=f=12000", "right side clip flicks open")
hit("lid_lift", TIF, 5.90, 6.45, 1.05, -3, "highpass=f=150,lowpass=f=13000",
    "steel lid lifts off on the cut to the lid-up frame (ref lid rises 28.9 to 29.1)", fout=0.25)
# shot 3: KID2's bench scrapes back on the concrete as he stands (mid-distance, right). Short, under the cut.
hit("bench_scrape", FS2 / "fs-455673_612689-hq.mp3", 6.45, 6.95, 4.93, -15, "highpass=f=220,lowpass=f=5000",
    "KID2's wooden bench pushed back on concrete as he stands (seen rising at the cut 4.93)", fin=0.03, fout=0.18,
    wid=0.3, pan_p=0.3, wet=9, align="start")
# shot 5: a small dry chew of the burnt bite (close, centre, dry), then the lid lowered and pressed shut
hit("chew", FS2 / "fs-708220_15366717-hq.mp3", 2.0, 3.7, 15.9, -19, "highpass=f=250,lowpass=f=7000",
    "he chews the burnt bite: small, dry, close (shot 5, 15.27 to 17.45)", fin=0.05, fout=0.3, wid=0.0, wet=22, tame=False)
hit("lid_shut", TIF, 8.85, 9.35, 18.22, -7, "highpass=f=200,lowpass=f=9000",
    "both hands press the lid shut: soft steel seat (ref: lid down 45.85, pressed and its sound at 46.15 = scene 18.25)",
    fin=0.03, fout=0.2)

# ---------- 3. beds: Scene 1's rain, roof rain, murmur continue sample for sample ----------
LONG = S1DUR + TR + DUR
tbus = {k: np.zeros((NT, 2)) for k in ["fx", "amb", "music"]}   # the transition's own buses
tcues = []


def cont(f, ss, ch, chain, mono_to_st=False):
    """Read from Scene 1's offset for both scenes and the transition between them, filter once,
    return (scene-1 part, transition part, scene-2 part)."""
    x = load(f, ss, LONG, ch=ch)
    if mono_to_st: x = np.repeat(x, 2, 1)
    x = ff(x, chain)
    if len(x) < N1 + NT + N: x = np.pad(x, ((0, N1 + NT + N - len(x)), (0, 0)))
    return x[:N1], x[N1:N1 + NT], x[N1 + NT:N1 + NT + N]


rw1, rwt, rw = cont(FS1 / "fs-810879_13973196-hq.mp3", 6.0, 1, "highpass=f=200,lowpass=f=9000,equalizer=f=2500:t=q:w=1.5:g=-3", True)
# Scene 1's "Interior Rain" turns mechanical from source 46 s (AST: Gears, Mechanisms, Tick-tock, Clip-clop), which
# this scene reaches at 11 s (12 s before the 1.0 s transition). It runs on sample for sample until the laughter peak,
# then an equal-power crossfade (9.2 to 10.6 s, masked by the class laughing) hands the window bed to a clean stretch of the open-window rain
# (source 68 s on, AST Rain 0.27 to 0.32), same filter, level-matched.
XF0, XF1, RWB_IN = 9.2, 10.6, 68.0
rwb = load(FS2 / "fs-392304_5902878-hq.mp3", RWB_IN - 0.5, DUR - XF0 + 0.5, ch=1)
rwb = ff(np.repeat(rwb, 2, 1), "highpass=f=200,lowpass=f=9000,equalizer=f=2500:t=q:w=1.5:g=-3")[int(0.5 * SR):]
rwb *= 10 ** ((lufs(rw[:int(XF0 * SR)], False) - lufs(rwb, False)) / 20)
xa, xb = int(round(XF0 * SR)), int(round(XF1 * SR)); xt = np.linspace(0, np.pi / 2, xb - xa)[:, None]
rwb_full = np.zeros((N, 2)); rwb_full[xa:] = rwb[:N - xa]
rw[xa:xb] = rw[xa:xb] * np.cos(xt) + rwb_full[xa:xb] * np.sin(xt); rw[xb:] = rwb_full[xb:]
rw1 = pan(rw1, -0.35) * 0.9 + rw1 * 0.1; rw = pan(rw, -0.35) * 0.9 + rw * 0.1; rwt = pan(rwt, -0.35) * 0.9 + rwt * 0.1
rr1, rrt, rr = cont(FS1 / "fs-451152_612689-hq.mp3", 3.0, 2, "highpass=f=120,lowpass=f=5000")
mm1, mmt, mm = cont(FS1 / "fs-684933_1661766-hq.mp3", 150.0, 2, "highpass=f=180,lowpass=f=2200,equalizer=f=1800:t=q:w=1.5:g=-3")
mm1 = width(mm1, 0.7); mm = width(mm, 0.7); mmt = width(mmt, 0.7)
# the roof-rain file ends 15.0 s into this scene (source 47.0 s): fade it out under the wide, the window rain takes over
rr = rr * env_from([(0, 0), (12.6, 0), (14.85, -60), (DUR, -60)])
# new: rain right at the open barred window (shot 6), close and bright, on the window side (left)
WC_IN = 41.0   # 41 to 48.5 s: clean rain (AST Rain 0.23 to 0.36); 23.5 s on has a pigeon, 29 s on reads as a clock
wcs = load(FS2 / "fs-392304_5902878-hq.mp3", WC_IN, DUR - 19.0 + 0.5, ch=2)
wcs = ff(wcs, "highpass=f=250,lowpass=f=11000")
wcs = width(wcs, 0.8); wcs = pan(wcs, -0.25) * 0.6 + wcs * 0.4
wc = np.zeros((N, 2)); a = int(19.0 * SR); wc[a:a + len(wcs)] = wcs[:N - a]
# glue: faint seeded noise, slow drift (new seed for this scene)
rng = np.random.default_rng(14); NG = NT + N   # one stretch for the transition and this scene
g0 = np.cumsum(rng.standard_normal((NG, 2)), 0); g0 -= np.convolve(g0[:, 0], np.ones(4800) / 4800, "same")[:, None]
g0 = sosfilt(butter(2, [60, 900], "bandpass", fs=SR, output="sos"), g0, axis=0)
gl = g0 * 10 ** ((np.convolve(rng.standard_normal(NG), np.ones(SR) / SR, "same") * 40) / 20)[:, None]
glt, gl = gl[:NT], gl[NT:]

# levels vs speech (dB). Scene 1 ends at window -24, roof -29, murmur -31, glue -40: every bed starts there.
bed_shape = {
    "rain_window": [(0, -24), (1.9, -24), (2.3, -26), (8.6, -26), (10.0, -25), (13.0, -23), (15.2, -22), (17.5, -23),
                    (19.0, -22), (19.9, -31), (DUR, -31)],   # source 53 s on has drips that read as hooves: under the close rain
    "rain_roof": [(0, -29), (2.1, -31), (8.6, -31), (13.0, -28), (DUR, -28)],
    "murmur": [(0, -31), (2.0, -33), (7.2, -33), (7.7, -27), (8.7, -22), (10.5, -23), (12.0, -27), (13.6, -34),
               (15.0, -42), (DUR, -42)],
    "rain_window_close": [(0, -60), (19.15, -60), (19.75, -20.5), (DUR, -20.5)],
    "room_glue": [(0, -40), (DUR, -40)],
}
# the transition (1.0 s, the empty classroom in the morning): rain runs on at Scene 1's end level; the murmur dips
# (no children yet) and is back at its level as the lid shot starts
tbed_shape = {"rain_window": [(0, -24), (TR, -24)], "rain_roof": [(0, -29), (TR, -29)],
              "murmur": [(0, -31), (0.35, -42), (0.7, -42), (TR, -31)], "room_glue": [(0, -40), (TR, -40)]}
tbeds = {"rain_window": rwt, "rain_roof": rrt, "murmur": mmt, "room_glue": glt}
for cid, x, x1, src, ss, chain in [
        ("rain_window", rw, rw1, "media/s1/src/freesound/fs-810879_13973196-hq.mp3 (to 10.6 s), then media/s2/src/freesound/fs-392304_5902878-hq.mp3 @68.0", 6.0 + S1DUR + TR,
         "hp200 lp9000 eq -3 dB 2.5 kHz, pan -0.35; equal-power crossfade 9.2 to 10.6 s to the open-window rain (level-matched)"),
        ("rain_roof", rr, rr1, "media/s1/src/freesound/fs-451152_612689-hq.mp3", 3.0 + S1DUR + TR, "hp120 lp5000, file ends at 15.0: faded 12.6 to 14.85"),
        ("murmur", mm, mm1, "media/s1/src/freesound/fs-684933_1661766-hq.mp3", 150.0 + S1DUR + TR, "hp180 lp2200 eq -3 dB 1.8 kHz, width 0.7"),
        ("rain_window_close", wc, None, "media/s2/src/freesound/fs-392304_5902878-hq.mp3", WC_IN, "hp250 lp11000, width 0.8, pan -0.25 (window side)"),
        ("room_glue", gl, None, "synthesized (seeded noise, band 60-900 Hz, slow drift)", 0.0, "")]:
    # normalise on Scene 1's stretch of the same file (exactly Scene 1's reference), so the level runs on with no step
    ref = lufs(x1, False) if x1 is not None else lufs(x[np.abs(x).max(1) > 0] if cid == "rain_window_close" else x, False)
    y = x * 10 ** ((S - ref) / 20) * env_from(bed_shape[cid])
    if cid in tbeds:
        tbus["amb"] += tbeds[cid] * 10 ** ((S - ref) / 20) * env_from(tbed_shape[cid], NT)
        tcues.append(dict(id=cid, stem="amb", start=0.0, end=TR, level_vs_speech_db=tbed_shape[cid],
                          note="continues sample for sample from Scene 1 into this scene"))
    place("amb", y, 0.0, dict(id=cid, file=src, src_in=ss, src_out=None, gain_db=None,
                              level_vs_speech_db=bed_shape[cid], chain=chain))

# ---------- 4. the class laughs at him (shot 4): far, many kids, mean, thinning to rain ----------
# a group of children laughing and jeering (source 1.7 s on: snickers, then it decays by itself), far and dark
jl = load(FS2 / "fs-188212_1480854-hq.mp3", 1.7, 7.0, ch=2)
jl = ff(jl, "highpass=f=220,lowpass=f=4200,equalizer=f=2500:t=q:w=1:g=-2")
jl = fades(jl, 0.35, 2.2) * env_from([(0, 0), (3.0, 0), (5.0, -4), (7.0, -8)], len(jl))
g = S - 8 - lufs(jl, False); jl *= 10 ** (g / 20)
jl = room(jl, 7); jl = width(jl, 0.9); jl = pan(jl, 0.15) * 0.4 + jl * 0.6
place("fx", jl, 8.3, dict(id="class_jeer", file="media/s2/src/freesound/fs-188212_1480854-hq.mp3", src_in=1.7, src_out=8.7,
                         gain_db=round(float(g), 2), chain="hp220 lp4200 (words unreadable), fade in 0.35 out 2.2, IR -7 dB",
                         note="the class laughs at him (ref 35.1 to 43: roar, then snickers); 8 dB under speech, thins out by 15"))
# a second, nearer cluster across the room (left), so the laugh comes from many desks, not one recording
cl = load(FS2 / "fs-807751_4094595-hq.mp3", 0.0, 2.3, ch=2)
cl = ff(cl, "highpass=f=250,lowpass=f=5000")
cl = fades(cl, 0.12, 0.9); g = S - 12 - lufs(cl, False); cl *= 10 ** (g / 20)
cl = room(cl, 8); cl = pan(cl, -0.4)
place("fx", cl, 9.1, dict(id="class_laugh_left", file="media/s2/src/freesound/fs-807751_4094595-hq.mp3", src_in=0.0, src_out=2.3,
                         gain_db=round(float(g), 2), chain="hp250 lp5000, IR -8 dB, pan -0.4",
                         note="kids on the left side laugh too (12 dB under speech)"))

# ---------- 4b. the day-two bell (transition): an old-style Indian school bell struck outside, far ----------
# source strokes at 2.05, 2.30 and 2.78 s (then the ringing decays; the 3.30 s stroke is left out). Stroke one lands at
# transition 0.10 s, leading the picture's fade up; the tail runs 0.3 s into this scene, faded under the side clips.
BELL = FS2 / "fs-580573_4762007-hq.mp3"
B_IN, B_OUT, B_AT = 2.0, 3.25, 0.10
bl = load(BELL, B_IN, B_OUT - B_IN, ch=1); bl = np.repeat(bl, 2, 1)
bl = ff(bl, "highpass=f=300,lowpass=f=6000")
bl = fades(bl, 0.004, 0.35)
gb = S - 17 - lufs(bl, False); bl *= 10 ** (gb / 20)
bl = np.concatenate([bl, np.zeros((int(0.8 * SR), 2))])          # room for the room tail
bl = room(bl, 3); bl = width(bl, 0.5); bl = pan(bl, 0.25) * 0.5 + bl * 0.5
b0 = int(round((B_AT - (0.05 - 0.0)) * SR))                      # the file's first stroke is at 0.05 s of the window
bfull = np.zeros((NT + N, 2)); bfull[b0:b0 + len(bl)] = bl[:NT + N - b0]
bfull[NT + int(0.15 * SR):NT + int(0.55 * SR)] *= np.cos(np.linspace(0, np.pi / 2, int(0.4 * SR)))[:, None] ** 2
bfull[NT + int(0.55 * SR):] = 0
tbus["fx"] += bfull[:NT]
tcues.append(dict(id="school_bell", stem="fx", start=round(b0 / SR, 3), end=TR, file=str(BELL.relative_to(P)),
                  src_in=B_IN, src_out=B_OUT, gain_db=round(float(gb), 2),
                  chain="hp300 lp6000, fade out 0.35, classroom IR -3 dB (far, outside), width 0.5, pan +0.25",
                  note="three strokes at transition 0.10, 0.35, 0.83 s: the school day starting (17 LU under speech)"))
place("fx", bfull[NT:NT + int(0.6 * SR)], 0.0, dict(id="school_bell_tail", file=str(BELL.relative_to(P)),
      note="the transition's bell tail, faded out 0.15 to 0.55 s under the side clips"))

# ---------- 5. music (placeholder) continues from Scene 1's last sample ----------
MF = MU / "km-At Rest.mp3"
# Scene 1's maths, repeated exactly, so the two scenes share one level reference
m1 = load(MF, 0.70, S1DUR, ch=2); ref1 = lufs(m1, False)
yk = kw(m1); w = 2 * SR; pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flat1 = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
m1f = m1 * 10 ** (flat1 / 20)[:, None]; ref2 = lufs(m1f, False)
S1_MUS_SHAPE = [(0, -60), (1.7, -40), (3.2, -17), (6.3, -17), (6.9, -14.5), (7.7, -17), (9.6, -17), (10.2, -17),
                (11.7, -17), (12.1, -17), (17.0, -17), (18.2, -15), (20.0, -13), (22.8, -13), (24.4, -14), (25.2, -16),
                (26.2, -14), (27.5, -13), (28.0, -15)]
# both scenes read as one stretch of the track; the swell flattening is computed on it with Scene 1's target
ml = load(MF, 0.70, LONG + 2.0, ch=2)
yk = kw(ml); pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
flatl = np.convolve(np.clip(ref1 - (-0.691 + 10 * np.log10(pw + 1e-12)), -8, 8), np.ones(SR) / SR, "same")
# Scene 1's flattening ran on a file that ended at 28 s (edge effect at its end): glide from its last value to the
# long-read value over 3 s so the level at the join is identical
d0 = flat1[-1] - flatl[N1]
flat2 = flatl[N1:N1 + NT + N] + d0 * np.clip(1 - np.arange(NT + N) / (3 * SR), 0, 1)
must = ml[N1:N1 + NT + N] * 10 ** (flat2 / 20)[:, None] * 10 ** ((S - ref2) / 20)
# the transition: Scene 1's music faded out over its last 0.5 s; the same track comes back slowly under the empty
# room and the bell (silence to -21 over the second), then this scene's shape takes it on from -21
tmus_shape = [(0, -60), (0.15, -48), (0.6, -28), (TR, -21)]
tbus["music"] += must[:NT] * env_from(tmus_shape, NT)
tcues.append(dict(id="music_placeholder", stem="music", start=0.0, end=TR, src_in=round(0.70 + S1DUR, 3),
                  level_vs_speech_db=tmus_shape, note="the track runs on; slow return after Scene 1's end fade"))
mus = must[NT:] / 10 ** ((S - ref2) / 20)
# like the reference: a dip under the lid, under the lines, a swell as the laughter dies (ref 41.2 to 43.2), falling
# through the bite, almost out after the lid is pressed (ref 46.6 to 47.3 near silent), then it carries the window
mus_shape = [(0, -21), (0.45, -18), (1.7, -18), (2.05, -17), (8.7, -17), (10.0, -16), (12.3, -13.5), (13.8, -9.5),
             (15.4, -9.5), (16.8, -13.5), (18.1, -16), (18.6, -26), (19.3, -26), (20.4, -11.5), (25.3, -11.5), (26.2, -8.5), (DUR, -8.5)]
mus = mus * 10 ** ((S - ref2) / 20) * env_from(mus_shape)
mus = fades(mus, 0.0, 0.15)
place("music", mus, 0.0, dict(id="music_placeholder", file="media/s1/src/music/km-At Rest.mp3", src_in=round(0.70 + S1DUR + TR, 3),
                              src_out=round(0.70 + LONG, 3), gain_db=None, level_vs_speech_db=mus_shape,
                              flatten_join_glide_db=round(float(d0), 2),
                              note='PLACEHOLDER: "At Rest" by Kevin MacLeod (incompetech.com), CC BY 4.0. Continues from '
                                   'Scene 1 and the transition (source 29.70 s). Dip 18.3 to 19.25 like the reference (music almost out '
                                   'as the lid shuts), carries shot 6, swell into the white flash where the reference '
                                   'has a sung line (placeholder only)'))

# carve 2.5 dB at 1-4 kHz from music and beds while people speak (as Scene 1)
carve = np.zeros(N)
for a, e in speech_regions: carve[int(max(0, a - 0.15) * SR):int(min(DUR, e + 0.2) * SR)] = 1
carve = np.convolve(carve, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same")[:, None]
for k in ["music", "amb"]:
    x = bus[k]; band = sosfilt(butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), x, axis=0)
    bus[k] = x - band * (1 - 10 ** (-2.5 / 20)) * carve

# ---------- 6. master (Scene 1's master: speech-anchored gain, same limiter) ----------
gain = SPEECH_OUT - S
# tame the shouted peaks on the voice stem itself (KID2's "Oye" sums with the bully's snort): at most +0.8 dBFS after
# the master gain, so the bus limiter only catches about 2.7 dB (pre-limiter peak rule: at most 3 dB over the ceiling)
k = 10 ** ((gain - 1.8) / 20)
vl = ff(bus["voice"] * k, "aresample=192000,alimiter=limit=0.891:attack=1:release=60:asc=1:level=0,aresample=48000") / k
bus["voice"] = np.concatenate([vl[LAT:], np.zeros((LAT, 2))])
mix = sum(bus.values())
mix_g = mix * 10 ** (gain / 20)
pre = 20 * np.log10(np.abs(mix_g).max())
for k, x in bus.items(): sf.write(ST / f"S2-{k}.wav", x * 10 ** (gain / 20), SR, subtype="FLOAT")
# the scene file ends on the white flash: a 0.15 s fade on the whole premaster so it does not click (runs on when joined)
pre_out = fades(mix_g, 0.0, 0.15)
sf.write(ST / "S2-premaster.wav", mix_g, SR, subtype="FLOAT")


def limit(x):
    y = ff(x, LIM); return np.concatenate([y[LAT:], np.zeros((LAT, 2))])


y = limit(pre_out)
sf.write(OUT / "S2-mix.wav", y, SR, subtype="PCM_24")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "S2-mix.wav"), "-c:a", "libmp3lame", "-b:a", "256k",
                str(OUT / "S2-mix.mp3")], check=True)

# ---------- 7. the transition's master, and the joined audio: Scene 1 (its own file) + transition + Scene 2 ----------
tmix_g = sum(tbus.values()) * 10 ** (gain / 20)
for k, x in tbus.items(): sf.write(ST / f"T-{k}.wav", x * 10 ** (gain / 20), SR, subtype="FLOAT")
tpre = 20 * np.log10(np.abs(tmix_g).max())
# limited together with this scene's first 0.5 s so its last millisecond is real sound running into Scene 2
# (limit() pads its own last 1 ms with zeros), then cut to exactly 1.0 s
ty = limit(np.concatenate([tmix_g, mix_g[:SR // 2]]))[:NT]
sf.write(OUT / "day2-transition.wav", ty, SR, subtype="PCM_24")
s1mix, _ = sf.read(P / "media/s1/S1-mix.wav", always_2d=True)
s1cues = json.load(open(P / "media/s1/S1-cues.json"))
s2mix, _ = sf.read(OUT / "S2-mix.wav", always_2d=True)
joined = np.concatenate([s1mix[:N1], ty[:NT], s2mix[:N]])
(P / "media/preview").mkdir(parents=True, exist_ok=True)
sf.write(P / "media/preview/S1S2-join.wav", joined, SR, subtype="PCM_24")


# join checks: beds either side of both joins, and the sample step at each join (vs the typical step nearby)
def st_level(x, a, b): return lufs(x[int(a * SR):int(b * SR)], False)


s1amb, _ = sf.read(P / "media/s1/stems/S1-amb.wav", always_2d=True)
amb_t = tbus["amb"] * 10 ** (gain / 20); amb2 = bus["amb"] * 10 ** (gain / 20)
amb_all = np.concatenate([s1amb[:N1], amb_t, amb2])
J1, J2 = N1, N1 + NT
join = dict(
    amb_lufs_s1_27_5_to_28_0=round(st_level(amb_all, 27.5, 28.0), 2),
    amb_lufs_t_0_0_to_0_5=round(st_level(amb_all, 28.0, 28.5), 2),
    amb_lufs_t_0_5_to_1_0=round(st_level(amb_all, 28.5, 29.0), 2),
    amb_lufs_s2_0_0_to_0_5=round(st_level(amb_all, 29.0, 29.5), 2),
    amb_step_join1=round(float(np.abs(amb_all[J1] - amb_all[J1 - 1]).max()), 5),
    amb_step_join2=round(float(np.abs(amb_all[J2] - amb_all[J2 - 1]).max()), 5),
    amb_typical_step=round(float(np.median(np.abs(np.diff(amb_all[J1 - SR:J2 + SR], axis=0)).max(1))), 5),
    mix_step_join1=round(float(np.abs(joined[J1] - joined[J1 - 1]).max()), 5),
    mix_step_join2=round(float(np.abs(joined[J2] - joined[J2 - 1]).max()), 5),
    mix_typical_step=round(float(np.median(np.abs(np.diff(joined[J1 - SR:J2 + SR], axis=0)).max(1))), 5),
    transition_premaster_peak_dbfs=round(float(tpre), 2),
)
json.dump(dict(scene="S2", duration=DUR, sample_rate=SR, speech_level_lufs_premaster=round(S, 2),
               master_gain_db=round(gain, 2), premaster_peak_dbfs_after_gain=round(pre, 2), limiter=LIM,
               speech_regions=[(round(a, 2), round(e, 2)) for a, e in speech_regions], join_check=join,
               transition=dict(duration=TR, file="media/s2/day2-transition.wav", cues=tcues),
               cues=sorted(cues, key=lambda c: c["start"])),
          open(OUT / "S2-cues.json", "w"), indent=1)
for k, x in bus.items(): print(k, "peak after gain", round(20 * np.log10(np.abs(x).max() + 1e-12) + gain, 1))
print(f"speech {S:.1f}  gain {gain:+.1f}  pre-limiter peak {pre:+.1f} dBFS (S1 master gain {s1cues['master_gain_db']})")
print("speech regions", [(round(a, 2), round(e, 2)) for a, e in speech_regions])
print("join", join)
