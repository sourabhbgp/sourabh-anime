#!/usr/bin/env python3
"""Scene 4 on the new short timeline (40.5 s; film 42.1 to 82.6 after the P5 Scenes 1+2), 2026-11-09.
Same world as audio-s4-s5/mix_s4s5.py (helpers copied: voice chain, synthesized bedroom IR, wet under dry, A = -13.4 levels,
the S4S5v9 levels for every piece that is reused). Only existing files: no new ElevenLabs.
Room: fan (media/sfx/s4-s5/fan-air-s4s5.wav, A-33) + night outside (audio-s4-s5/amb-night-S4S5v6.wav, A-41), fading in over the
time-pass 0.0-2.5, 2 dB dimmer from 37.5 ("much later").
Music: In This Moment runs on from the P5-A mix (track 0:43.2 at 0.0), equal-power crossfade 10.0-13.0 into Wounded
(track 1:47.2 at 10.0, inside the range no other scene uses: S6 to 47.9, S7 0-9.8 and 140.8+), ridden to momentary targets
(see TGT): low through the time-pass, 11 dB under the call and low through the silence after it, under the cry, one soft swell to
about -11.5 after "...ta" (36.4-37.4), settles under her last breath; still sounding at 40.5 (a 3 s fade tail is written as a stem
for Scene 5's top, as in FINAL3).
Bus: J2's (limiter -2.4 dBFS 4x, makeup, limiter 0.75 4x) with P5-A's makeup, nudged to -15 LUFS.
Out (this folder): scene4-mix.wav, stems/*.wav, timing.json, joined-S1S2S4.wav, listen.html.
Run: .venv-parler/bin/python -I audio-s4-new/build_scene4.py"""
import json, os, subprocess, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy import signal

SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
DUR = 40.5; N = int(DUR * SR); T = np.arange(N) / SR; A = -13.4
FILM0 = 42.1
def rd(path):
    x, sr = sf.read(os.path.join(PROJ, path), dtype="float64", always_2d=True)
    if sr != SR:
        g_ = np.gcd(SR, sr); x = signal.resample_poly(x, SR // g_, sr // g_, axis=0)[:int(round(len(x) * SR / sr))]
    return x
def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        y, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
    y = y[:len(x)] if len(y) >= len(x) else np.pad(y, ((0, len(x) - len(y)), (0, 0)))
    return y[:, 0] if x.ndim == 1 else y
def decode(path, ss, dur):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", os.path.join(PROJ, path), "-vn", "-ac", "2", "-ar", str(SR), "-c:a", "pcm_f32le", f"{d}/m.wav"], check=True)
        x, _ = sf.read(f"{d}/m.wav", dtype="float64", always_2d=True)
    return x
def butter(x, f, kind, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0)
def make_ir(rt, pre_ms, seed):
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for dd, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(dd * SR)] += g
    return ir / np.abs(ir).max() * 0.9
IR = np.stack([make_ir(0.4, 6, 7), make_ir(0.4, 6, 11)], 1)
def pan(m, p): th = (p + 1) * np.pi / 4; return np.stack([m * np.cos(th), m * np.sin(th)], 1)
def width(st, w): m = (st[:, 0] + st[:, 1]) / 2; s = (st[:, 0] - st[:, 1]) / 2 * w; return np.stack([m + s, m - s], 1)
def place(x, t, n=N):
    i = int(round(t * SR)); y = np.zeros((n,) + x.shape[1:]); a, b = max(i, 0), min(i + len(x), n)
    if b > a: y[a:b] = x[a - i:b - i]
    return y
def edge(x, f=0.005):
    x = x.copy(); a = int(f * SR); r = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x[:a] *= r; x[-a:] *= r[::-1]; return x
def envt(knots, tt):
    k = sorted(map(tuple, knots)); y = np.full(len(tt), float(k[0][1]))
    for (t0, d0), (t1, d1) in zip(k, k[1:]):
        m = (tt >= t0) & (tt < t1)
        if m.any(): y[m] = d0 + (d1 - d0) * (1 - np.cos(np.pi * (tt[m] - t0) / (t1 - t0))) / 2
    y[tt >= k[-1][0]] = k[-1][1]; return y
def db2(g): return 10 ** (np.asarray(g) / 20)
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kpow(x):
    x = x if x.ndim > 1 else x[:, None]
    return (signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x, axis=0), axis=0) ** 2).sum(1)
def lufs_m(x):   # max momentary
    p = kpow(x); c = np.concatenate([[0], np.cumsum(p)]); w = int(0.4 * SR)
    if len(p) <= w: return -0.691 + 10 * np.log10(p.mean() + 1e-30)
    return float(-0.691 + 10 * np.log10(((c[w:] - c[:-w]) / w).max() + 1e-30))
mt = pyln.Meter(SR)
def lufs_i(x): return mt.integrated_loudness(x) if len(x) > 0.5 * SR else lufs_m(x)
def wet(m): return np.stack([signal.fftconvolve(m, IR[:, c])[:len(m)] for c in (0, 1)], 1)
def span(x):
    e = np.abs(x).max(1); i = np.nonzero(e > db2(-60) * e.max())[0]; return i[0], i[-1] + 1
def room(m, p, under, mode="int"):
    d = pan(m, p); w = wet(m); a, b = span(d); a2, b2 = span(w)
    f = lufs_i if mode == "int" and (b - a) / SR >= 0.45 else lufs_m
    return d + w * db2(f(d[a:b]) - under - f(w[a2:b2]))
def mchain(m): return butter(ff(m, "treble=g=2:f=1200:t=s:w=0.7"), 100, "high")
def onset(m, rel=-20): e = np.abs(m); return int(np.nonzero(e > db2(rel) * e.max())[0][0])
timing = dict(note="Scene 4 times in seconds from the start of Scene 4 (film = +42.1 after the P5 Scenes 1+2). Measured, nobody has heard this yet.",
              film_offset=FILM0, length=DUR, events=[])
def ev(t, layer, what, **k): timing["events"].append(dict(t=round(float(t), 3), film=round(float(t) + FILM0, 3), layer=layer, what=what, **k))

# ------------------------------------------------------------------ voices
vbus = np.zeros((N, 2)); stems = {}
def line(file, start, level, under, cal=None, gain_from=None, what=""):
    m = mchain(edge(rd(file)[:, 0], 0.01)); y = room(place(m, start), -0.1, under)
    if gain_from is not None: g = gain_from
    else:
        a, b = (int((start + cal[0]) * SR), int((start + cal[1]) * SR)) if cal else (int(start * SR), int((start + len(m) / SR) * SR))
        g = A + level - lufs_i(y[a:b])
    return y * db2(g), g, len(m) / SR
# the call, as in the film (S4S5v9 line "call": level -3, wet 14 under)
y, _, L = line("media/voice/s4/picks/mummy-s4-call.wav", 18.5, -3.0, 14); vbus += y
ev(18.5, "voice", "her call to the dark door: \"Be.. be..\" (mummy-s4-call)", until=round(18.5 + L, 2))
# the peak: the slower take, levelled exactly as the old peak-test-A was in the film (level -2 over its cry part 0 to 3.14)
_, gpk, _ = line("media/voice/s4/word-v2/peak-test-A.wav", 27.0, -2.0, 16, cal=(0.0, 3.14))
y, _, L = line("media/voice/s4/v3-fix2/peak-slower.wav", 27.0, 0, 16, gain_from=gpk); vbus += y
PK = 27.0
for t_, w_ in ((0.15, "cry 1"), (1.05, "cry 2"), (1.80, "cry 3"), (2.60, "cry 4, the longest"), (3.50, "breath (sob-2) in the gap"),
               (3.85, "stutter start 1 (P1)"), (4.25, "breath (sob-4)"), (4.45, "stutter start 2 (P2)"), (4.85, "breath (smile-breath-8)"),
               (5.00, "stutter start 3 (P4)"), (5.35, "breath (smile-breath-2)"), (5.73, "word \"Be\" onset"), (6.65, "she cries on after Be"),
               (7.70, "sob peak"), (8.70, "\"...ta\" onset"), (9.32, "peak take ends")):
    ev(PK + t_, "voice", "peak (v3-fix2 peak-slower): " + w_)
HITS = [  # (t, file, level vs A by max momentary, what, voice?, pitch, align onset, pan)
    (3.6, "media/sfx/s2-s3/fx2-arm-slack.wav", -40, "soft fabric rustle under the camera move", False, 0.97, False, 0.15),
    (7.45, "media/voice/s4/picks/mummy-s4-smile-breath-3.wav", -27, "her breath, low: she takes it in (empty glass)", True, 1, False, 0),
    (9.35, "media/sfx/s2-s3/fx2-arm-slack.wav", -36, "fingers close on the call button, tiny cloth", False, 1.06, False, 0.2),
    (9.8, "media/sfx/s4-s5/fx4-click-press-1.wav", -20, "press 1, dry plastic, no bell", False, 1, True, 0.2),
    (10.2, "media/sfx/s4-s5/fx4-click-rel-1.wav", -27, "release 1", False, 1, True, 0.2),
    (11.6, "media/sfx/s4-s5/fx4-click-press-2.wav", -16, "press 2, harder", False, 1, True, 0.2),
    (12.35, "media/sfx/s4-s5/fx4-click-rel-2.wav", -25, "release 2", False, 1, True, 0.2),
    (16.3, "media/voice/s3/picks/mummy-breath-1b-one-K1.wav", -22, "one dry breath: she understands (the plug)", True, 1, False, 0),
    (17.95, "media/voice/s4/picks/mummy-s4-smile-breath-2.wav", -18, "breath in before the call", True, 1, False, 0),
    (21.95, "media/sfx/s2-s3/fx2-arm-slack.wav", -36, "her hand goes to the steel bowl, tiny cloth", False, 0.94, False, 0.2),
    (22.4, "media/sfx/s2-s3/fx2-tablet-tick.wav", -26, "the tablet ticks against the steel bowl", False, 1.12, True, 0.2),
    (24.0, "media/voice/s4/picks/mummy-s4-swallow-4.wav", -15, "dry swallow", True, 1, False, 0),
    (24.68, "media/voice/s4/picks/mummy-s4-swallow-2.wav", -19, "throat click", True, 1, False, 0),
    (24.92, "media/voice/s4/picks/mummy-s4-swallow-3.wav", -16, "swallow, eyes shut", True, 1, False, 0),
    (26.0, "media/voice/s3/picks/mummy-breath-2-inhale-K1.wav", -12, "she breaks: one catching breath", True, 1, False, 0),
    (38.0, "media/voice/s4/picks/mummy-s4-sob-5.wav", -18, "a last soft breath out, she has stopped crying", True, 1, False, 0),
]
fbus = np.zeros((N, 2))
for t, f, lev, what, v, pitch, al, p in HITS:
    m = rd(f)[:, 0]
    if pitch != 1: m = signal.resample(m, int(len(m) / pitch))
    m = edge(m)
    if v: m = mchain(m)
    st = t - (onset(m) / SR if al else 0.0)
    y = room(place(m, st), -0.1 if v else p, 16 if v else 14, "max"); y = y * db2(A + lev - lufs_m(y))
    (vbus if v else fbus)[:] += y; ev(t, "voice" if v else "foley", what, file=f)
# voice stem cap at -3.5 dBFS (her stop bursts), as S4S5v9
lim_v = 10 ** (-3.5 / 20); pk = np.abs(vbus).max()
if pk > lim_v:
    pad = np.pad(vbus, ((0, SR // 10), (0, 0)))
    post = ff(pad, f"aresample={SR*4},alimiter=limit={lim_v:.4f}:attack=1:release=40:asc=0:level=0,aresample={SR}")
    a = int(PK * SR); lag = int(np.argmax(signal.correlate(post[a:a + SR, 0], pad[a:a + SR, 0], "full", "fft")) - (SR - 1))
    vbus = post[max(lag, 0):max(lag, 0) + N]

# ------------------------------------------------------------------ room
fan = butter(rd("media/sfx/s4-s5/fan-air-s4s5.wav")[:N, 0], 5000, "low"); rng = np.random.default_rng(5)
k = []; t = 0.0
while t < DUR + 4: k.append((t, float(rng.uniform(-1, 1) * 1.2))); t += rng.uniform(2.5, 4.0)
fan = np.stack([fan, fan], 1) * db2(envt(k, T))[:, None]; fan = fan * db2(A - 33 - lufs_i(fan[int(5 * SR):int(35 * SR)]))
ng = rd("audio-s4-s5/amb-night-S4S5v6.wav")[:N]; ng = butter(butter(ng, 2500, "low"), 200, "high")
wn = wet(ng.mean(1)); ng = ng + wn * db2(lufs_i(ng[5 * SR:35 * SR]) - 12 - lufs_i(wn[5 * SR:35 * SR])); ng = ng * db2(A - 41 - lufs_i(ng[5 * SR:35 * SR]))
rbus = (fan + ng) * db2(envt([(0, -60), (2.5, 0), (37.5, 0), (39.0, -2)], T))[:, None]
ev(0.0, "room", "night room tone fades in over the time-pass (fan and night outside), 0.0 to 2.5")
ev(37.5, "room", "much later: the room 2 dB dimmer by 39.0")

# ------------------------------------------------------------------ music
TAIL = 3.0; NM = N + int(TAIL * SR); TM = np.arange(NM) / SR
ITM0, WD0, XA, XB = 43.2, 107.2, 10.0, 13.0
itm_all = width(decode("music/previous/in-this-moment.mp3", 17.1, 26.1 + XB + 0.5), 0.7)   # same decode as the P5-A mix (from 0:17.1), so the samples run on
PRE = int(0.5 * SR); itm = itm_all[int(round(26.1 * SR)):]; itm_pre = itm_all[int(round(26.1 * SR)) - PRE:int(round(26.1 * SR))]
wd = width(decode("music/v4/tracks/km-wounded.mp3", WD0, DUR + TAIL - XA + 0.5), 0.7)
a = place(itm, 0.0, NM); b = place(wd, XA, NM)
u = np.clip((TM - XA) / (XB - XA), 0, 1)[:, None]; raw = a * np.cos(u * np.pi / 2) + b * np.sin(u * np.pi / 2)
ev(0.0, "music", "In This Moment runs on from the Scenes 1+2 mix (track 0:43.2)")
ev(XA, "music", "equal-power crossfade into Wounded (track 1:47.2) to 13.0, under the presses")
TGT = [(0, -27), (2.5, -25), (3.0, -23), (9.0, -22), (13.0, -20.5), (16.0, -19.5), (18.0, -20), (18.4, -25.5), (22.0, -25.5), (22.6, -25),
       (26.0, -24), (26.6, -22), (27.0, -22), (30.4, -21), (31.0, -19.5), (33.0, -18.5), (33.6, -17.5), (35.4, -17.5), (35.7, -19.5),
       (36.1, -19.5), (36.45, -14), (36.7, -12.5), (37.4, -12.5), (37.8, -15), (38.5, -19), (40.5, -21), (40.5 + TAIL, -45)]
ev(36.45, "music", "the one soft swell after \"...ta\": about -11 to -12 LUFS momentary 36.7 to 37.4, settling under her last breath by 38.5")
HOP = SR // 20
def momentary(z):
    p = kpow(z); c = np.convolve(p, np.ones(int(0.4 * SR)) / (0.4 * SR), "same")[::HOP]; return -0.691 + 10 * np.log10(c + 1e-12)
rm = momentary(raw); nm = len(rm); tt = np.arange(nm) * HOP / SR
w = int(1.2 / (HOP / SR)); rs = np.maximum(10 * np.log10(np.convolve(10 ** (rm / 10), np.ones(w) / w, "same") + 1e-12), -45)
tgt = envt(TGT, tt)

lim = 10 ** (-2.4 / 20)
def bus(pre, mk):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.pad(pre, ((0, SR // 10), (0, 0))).astype(np.float32), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af",
                        f"aresample={SR*4},alimiter=limit={lim:.4f}:attack=1:release=150:asc=1:level=0,aresample={SR},"
                        f"volume={mk:.2f}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample={SR}",
                        "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", always_2d=True)[0][:len(pre)]
MK0 = -0.03; mk = MK0     # P5-A's makeup, so the join keeps one level
def music_for(mk):
    gdb = np.convolve(np.clip(tgt - mk - rs, -60, 30), np.ones(4) / 4, "same")
    return raw * db2(np.interp(np.arange(NM), np.arange(nm) * HOP, gdb))[:, None]
for _ in range(3):
    mus = music_for(mk); pre = vbus + fbus + rbus + mus[:N]
    for _ in range(2): mk = float(np.clip(mk - 15.0 - mt.integrated_loudness(bus(pre, mk)), MK0 - 2.0, MK0 + 2.0))
# pre-roll: the bus delays its output by the limiter look-ahead; P5-A's last sample is music from just before 0:43.2, so the bus
# here runs 0.5 s early on the music that P5-A played (same gain as Scene 4's first sample) and the output is cut at the pre-roll.
g0 = db2(np.convolve(np.clip(tgt - mk - rs, -60, 30), np.ones(4) / 4, "same")[0])
def bus_pr(pre, mk): return bus(np.concatenate([itm_pre * g0, pre]), mk)[PRE:PRE + N]
for _ in range(2): mk = float(np.clip(mk - 15.0 - mt.integrated_loudness(bus_pr(pre, mk)), MK0 - 2.0, MK0 + 2.0))
mus = music_for(mk); pre = vbus + fbus + rbus + mus[:N]; g0 = db2(np.convolve(np.clip(tgt - mk - rs, -60, 30), np.ones(4) / 4, "same")[0])
out = bus_pr(pre, mk)

os.makedirs(f"{HERE}/stems", exist_ok=True)
g_mk = db2(mk)
for n_, b_ in (("voices", vbus), ("foley", fbus), ("room", rbus), ("music", mus[:N]), ("nomusic", vbus + fbus + rbus), ("pre-bus", pre)):
    sf.write(f"{HERE}/stems/{n_}-prebus.wav", b_.astype(np.float32), SR, subtype="FLOAT")
mt_tail = mus[N:] * g_mk * np.linspace(1, 0, NM - N)[:, None] ** 2
sf.write(f"{HERE}/stems/music-tail-for-scene5.wav", mt_tail.astype(np.float32), SR, subtype="FLOAT")
sf.write(f"{HERE}/scene4-mix.wav", out, SR, subtype="PCM_24")

# joined preview: P5-A (Scenes 1+2) + Scene 4, plus the music tail faded over 3 s
p5, _ = sf.read(f"{PROJ}/audio-s1-test/mix-S1S2-P5-A-inthismoment.wav", always_2d=True)
tail = np.concatenate([out, np.zeros((NM - N, 2))]); tail[N:] += mt_tail
X = int(0.012 * SR); full_ = bus(np.concatenate([itm_pre * g0, pre]), mk); prv = full_[PRE - X:PRE]   # Scene 4's own render of P5-A's last 12 ms
cw = np.sin(np.linspace(0, np.pi / 2, X))[:, None]; p5 = p5.copy(); p5[-X:] = p5[-X:] * np.cos(np.linspace(0, np.pi / 2, X))[:, None] + prv * cw   # 12 ms equal-power join
j = np.concatenate([p5, tail]); sf.write(f"{HERE}/joined-S1S2S4.wav", j, SR, subtype="PCM_24")

def mom(z):
    return momentary(z)
fm = mom(out); vm = mom(vbus * g_mk); mm = mom(mus[:N] * g_mk)
def W(arr, a, b, fn=np.max): return round(float(fn(arr[int(a * 20):int(b * 20)])), 1)
def tp(x):
    y = signal.resample_poly(x, 4, 1, axis=0); return round(float(20 * np.log10(np.abs(y).max())), 2)
qa = dict(makeup_db=round(mk, 2), I_lufs=round(mt.integrated_loudness(out), 1), true_peak_dbtp=tp(out), joined_I=round(mt.integrated_loudness(j), 1),
          joined_tp=tp(j), music_momentary=dict(timepass=W(mm, 0, 3, np.mean), move=W(mm, 3, 9, np.mean), presses=W(mm, 9, 13, np.mean),
          call=W(mm, 18.5, 20.4, np.mean), silence_after=W(mm, 20.4, 22, np.mean), swallow=W(mm, 23.8, 25.5, np.mean), cry=W(mm, 27, 30, np.mean),
          after_be=W(mm, 33.6, 35.4, np.mean), swell_max=W(mm, 36.2, 37.8), settle=W(mm, 38.5, 40.5, np.mean)),
          voice_momentary_max=dict(call=W(vm, 18.5, 20.4), cry=W(vm, 27, 30), be=W(vm, 32.6, 33.3), ta=W(vm, 35.6, 36.2)),
          music_under_call_lu=round(W(vm, 18.5, 20.4) - W(mm, 18.5, 20.4, np.mean), 1),
          join_step_note="Scene 2 ends with its bed faded and the music at about -27; Scene 4 starts with music at -27 and the room fading in",
          music_track_at_end=dict(wounded=round(WD0 + DUR - XA, 2), wounded_after_tail=round(WD0 + DUR + TAIL - XA, 2)))
timing["qa"] = qa; timing["events"].sort(key=lambda e: e["t"])
timing["sections"] = [[0.0, 3.0, "time-pass"], [3.0, 7.0, "camera: eyes, tablet, glass empty"], [7.0, 9.0, "her face"], [9.0, 13.0, "presses"],
                      [13.0, 16.0, "cord to the plug"], [16.0, 18.0, "she understands"], [18.0, 22.0, "call, then silence"], [22.0, 26.0, "tablet, dry swallow"],
                      [26.0, 37.5, "the peak"], [37.5, 40.5, "much later, awake, looking at the door"]]
json.dump(timing, open(f"{HERE}/timing.json", "w"), indent=1)
print(json.dumps(qa, indent=1))
