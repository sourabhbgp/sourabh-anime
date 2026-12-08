"""Reel 14 Darwaza r12 reel mix (BUILD-R12-BRIEF.md, 2026-12-08; mix_r11.py untouched). The r11 mix's own stems
(sound/r11/stems: voice, scene, music at the r11 master gain) with the fixes of reviews/r11/qa-audio.md and the brief,
on the r11 clock, then cut to the r12 clock (the hook's white-out 0.533 s shorter: two 0.267 s windows, before and
after the scene 2 bell's first ding, so the ding stays on the white peak), then glue, limiter and the -14 LUFS loop as r11.
Scene stem fixes (r11 s):
- #4 the cab honk leaves her "Beta" (19.08): the exact honk (s3/mix_s3_r12.py, honk alone) is subtracted there and
  added at 21.55, in the gap after her line, on the same 01a shot.
- #9 (his rule, the brief): the hook's slipper slap at 0.80 s and its echo at 68.63 s are replaced by the room/bell a
  bell-period earlier (phase-matched, 15 ms joins); the toe catch after it (the cause of the fall) stays.
- #1 scene 9, her shot: her evening home room (fan + hall tone) under 97.10-99.95, 30 dB under her line, 0.4 s
  equal-power crossfades on both place cuts (no digital hole, no 10 ms snap).
- #3 scene 9's office: a new unlooped bed (the room-tone file read INSIDE its 108.9 s: r10 read it from 150 s on,
  past its end, which is why it was dead and looped), 30 dB under his lines, 3.5 dB thinner after "Rakhti hoon"
  (110.7), out on the hard cut to the gate.
- #2 scene 8 opens with its room: from the hard cut (82.40) at the level the room has after 85.15 (same file, read
  inside it), crossfading into the existing room at 85.15 (no 12 dB step).
- New sound leads for the new hard cuts: the second shoe's thud 2 frames before the hug > shoes cut (13.67); her
  keypad ringtone (far, then near) into the S3 > S4 cut (41.20, 41.70); the trunk hinge creak and a cloth into the
  S7 > S8 cut (82.0, 82.2); dusk birds and a far cab door 0.5 s before the office > gate cut (113.13).
Music: score v9 (sound/score/build_score_v9.py: #5 #6 #7 #8 and the soft drone through the doorway), already on the
r12 clock and at the final gain.
Run (repo root): .venv-voice/bin/python projects/reel14-darwaza/sound/r12/mix_r12.py
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

P = Path("projects/reel14-darwaza/sound")
D = P / "r12"; (D / "stems").mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(P / "../video/r11")); import edl11 as E  # noqa: E402
sys.path.insert(0, str(P / "r10")); import lib10 as LB  # noqa: E402
SR, FPS = 48000, 30
J11 = json.load(open(P / "r11/reel-r11.json")); J10 = json.load(open(P / "r10/reel-r10.json"))
G11, G10, HOOK_GAIN = J11["master_gain_db"], 4.60, J11["hook_gain_db"]
SPEECH = J11["speech_rms_db"]
LINES = {l["line"]: l for l in J11["lines"]}


def db(g): return 10 ** (np.asarray(g, float) / 20)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
def rd(p):
    x, sr = sf.read(p, always_2d=True); assert sr == SR, p
    return x
def st(x, pan=0.0):
    a = (pan + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)], 1) * np.sqrt(2)
def put(bus, x, t0):
    i = int(round(t0 * SR)); n = min(len(x), len(bus) - i)
    if n > 0:
        bus[i:i + n] += x[:n]


voice = rd(P / "r11/stems/voice.wav"); scene = rd(P / "r11/stems/scene.wav")
N11 = len(scene); t = np.arange(N11) / SR
HS, S3S, S4S = str(P / "hook/src") + "/", str(P / "s3/src") + "/", str(P / "s4/src") + "/"
log = {}

# ---------------- #4 the honk off "Beta" ----------------
hk = rd(P / "s3/stems/r12/honk.wav")
hj = json.load(open(P / "s3/stems/r12/honk.json"))
nz = np.where(np.abs(hk).max(1) > 1e-7)[0]; h0, h1 = nz[0], nz[-1] + 1
seg = hk[h0:h1]
# find it in the r11 scene stem by correlation (17.5-22.5 s) and fit its gain per channel (least squares)
w0 = int(17.5 * SR); x = scene[w0:int(22.5 * SR)].mean(1); sm = seg.mean(1)
c = fftconvolve(x, sm[::-1], "valid"); b0 = w0 + int(np.argmax(np.abs(c)))
gfit = np.array([np.dot(scene[b0:b0 + len(seg), ch], seg[:, ch]) / np.dot(seg[:, ch], seg[:, ch]) for ch in (0, 1)])
seg = seg * gfit[None, :]
before = rdb(scene[b0:b0 + len(seg)])
scene[b0:b0 + len(seg)] -= seg
log["honk"] = dict(old_s=round(b0 / SR, 3), new_s=round(21.55 - 0.1, 3), gain_fit=[round(float(g_), 3) for g_ in gfit],
                   region_db_before=round(before, 1), region_db_after=round(rdb(scene[b0:b0 + len(seg)]), 1),
                   honk_db=round(rdb(seg), 1))
put(scene, seg, 21.45)                                           # its peak lands at 21.55


# ---------------- #9 the hook's slipper slap (and its echo) ----------------
def deslap(t_guess, name):
    w0, w1 = int((t_guess - 0.08) * SR), int((t_guess + 0.10) * SR)
    m = scene[w0:w1].mean(1)
    e = np.convolve(np.abs(np.diff(m)), np.ones(96) / 96, "same")
    on = w0 + int(np.argmax(e)) - int(0.012 * SR)
    a, b = on - int(0.010 * SR), on + int(0.105 * SR)              # the slap and the sole (the catch starts ~0.11 s on)
    best = None
    ref = scene[a - int(0.03 * SR):a].mean(1)
    for d in range(int(0.12 * SR), int(0.30 * SR), 24):            # the same ring a bell period earlier
        c = scene[a - d - len(ref):a - d].mean(1)
        cc = np.dot(ref, c) / (np.linalg.norm(ref) * np.linalg.norm(c) + 1e-12)
        if best is None or cc > best[0]:
            best = (cc, d)
    d = best[1]
    rep = scene[a - d:b - d].copy()
    j = int(0.015 * SR); u = np.linspace(0, np.pi / 2, j)[:, None]
    rep[:j] = scene[a:a + j] * np.cos(u) + rep[:j] * np.sin(u)
    rep[-j:] = rep[-j:] * np.cos(u) + scene[b - j:b] * np.sin(u)
    pk0 = rdb(scene[a:b]); scene[a:b] = rep
    log[name] = dict(at_s=round(a / SR, 3), len_s=round((b - a) / SR, 3), source_back_s=round(d / SR, 3),
                     corr=round(float(best[0]), 3), rms_before=round(pk0, 1), rms_after=round(rdb(rep), 1))


deslap(0.80, "slap_hook")
deslap(0.80 + (LINES["s6 hook"]["at"] - LINES["hook"]["at"]), "slap_echo")


# ---------------- beds ----------------
def bed(path, start, dur, lo, hi, seed):
    x = LB.load(path, start, dur)
    x = LB.lp(LB.hp(x, lo), hi)
    return x * LB.drift(len(x), 1.5, 2.5, seed)


def level(x, target_db):
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-12) * db(target_db)


def eqp(n, inn=True):
    u = np.linspace(0, np.pi / 2, n)
    return np.sin(u) if inn else np.cos(u)


# #1 her home room under her S9 shot (97.10-99.95)
lm = LINES["s9 mummy"]
A, B_ = 97.17, 99.87
n = int((B_ - A + 0.8) * SR)
fan = bed(S4S + "fs-803447_15375955.mp3", 5.0, B_ - A + 0.9, 90, 5000, 21)[:n]
room = bed(HS + "fs-635732_612689.mp3", 60.0, B_ - A + 0.9, 90, 6000, 22)[:n]
home = level(fan, 0) * 0.7 + level(room, 0) * 0.7
home = level(home, lm["voice_db"] - 30.0)
g = np.ones(n); x4 = int(0.4 * SR)
g[:x4] = eqp(x4); g[-x4:] = eqp(x4, False)
put(scene, st(home * g, 0.1), A - 0.4)
# #3 the office bed, unlooped (94.40 .. the gate cut 113.633), out under her shot
lb = [LINES[k]["voice_db"] for k in ("s9 beta", "s9 beta2")]
T0, T1 = 94.40, 113.633
off = bed(HS + "fs-635732_612689.mp3", 30.0, T1 - T0 + 0.5, 80, 900, 23)
off2 = bed(HS + "fs-635732_612689.mp3", 52.0, T1 - T0 + 0.5, 80, 900, 24)
n = int((T1 - T0) * SR)
off = np.stack([off[:n], off2[:n]], 1)
off = off / (np.sqrt(np.mean(off ** 2)) + 1e-12) * db(np.mean(lb) - 30.0)
tt = T0 + np.arange(n) / SR
gg = np.clip((tt - T0) / 0.6, 0, 1)                                # in under the cold dip
gg *= np.clip(1 - (tt - (A - 0.2)) / 0.4, 0, 1) + np.clip((tt - (B_ - 0.2)) / 0.4, 0, 1)   # out for her shot
gg = np.clip(gg, 0, 1)
gg = np.sin(gg * np.pi / 2)
gg *= db(-3.5 * np.clip((tt - 110.7) / 0.8, 0, 1))
gg *= np.clip((T1 - tt) / 0.03, 0, 1)                              # the hard cut
put(scene, off * gg[:, None], T0)
# #2 scene 8's room from the cut (82.40), into the existing room at 85.15
ref = scene[int(85.4 * SR):int(86.4 * SR)]
r8 = bed(HS + "fs-635732_612689.mp3", 75.0, 3.4, 90, 6000, 25)
r8b = bed(HS + "fs-635732_612689.mp3", 88.0, 3.4, 90, 6000, 26)
n = int((85.35 - 82.40) * SR)
r8 = np.stack([r8[:n], r8b[:n]], 1)
r8 = r8 / (np.sqrt(np.mean(r8 ** 2)) + 1e-12) * db(rdb(ref))
tt = 82.40 + np.arange(n) / SR
g8 = np.clip((tt - 82.38) / 0.06, 0, 1) * np.cos(np.clip((tt - 85.05) / 0.30, 0, 1) * np.pi / 2)
put(scene, r8 * g8[:, None], 82.40)
log["beds"] = dict(s9_home_db=round(lm["voice_db"] - 30, 1), s9_office_db=round(float(np.mean(lb)) - 30, 1),
                   s8_room_db=round(rdb(ref), 1))


# ---------------- sound leads for the new hard cuts ----------------
def hit(x, t0, peak_db, pan=0.0, rev=None):
    x = x / (np.abs(x).max() + 1e-12) * db(peak_db)
    if rev is not None:
        x = x + LB.wet(x, rev, -12)
    put(scene, st(x, pan), t0)


IR_ROOM = LB.make_ir(0.5, 0.7, 5000, 31)
IR_OUT = LB.make_ir(0.9, 1.0, 4000, 32)
PK = SPEECH + 9                                                     # a speech peak, roughly
# the second shoe lands (hug > shoes, cut 13.733)
th = LB.load(HS + "fs-369889_1480854.mp3", 6.70, 0.25)
th = LB.fade(LB.lp(LB.hp(th, 120), 2500), 0.002, 0.08)
hit(th, 13.667, PK - 12, -0.1, IR_ROOM)
# her keypad ringtone into the S3 > S4 cut (41.70): far then near, stops as she answers
def ring(dur):
    tt_ = np.arange(int(dur * SR)) / SR
    f = np.where((tt_ * 16).astype(int) % 2 == 0, 1320.0, 1660.0)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sign(np.sin(ph)) * 0.5 + np.sin(ph) * 0.5
    y = LB.bp(y, 500, 3200)
    return LB.fade(y, 0.01, 0.04)
hit(LB.lp(ring(0.38), 1800), 41.20, PK - 26, 0.2, IR_ROOM)
hit(ring(0.36), 41.70, PK - 17, 0.15, IR_ROOM)
# the trunk's hinge and a cloth into the S7 > S8 cut (82.40)
cr = LB.load(HS + "fs-276473_3327014.mp3", 0.70, 0.5)
cr = np.interp(np.arange(0, len(cr), 0.8), np.arange(len(cr)), cr)      # slower, lower: an old tin trunk lid
cr = LB.fade(LB.lp(LB.hp(cr, 150), 2200), 0.01, 0.12)
hit(cr, 82.00, PK - 22, -0.3, IR_ROOM)
cl = LB.fade(LB.lp(LB.load(HS + "fs-154630_2592500.mp3", 2.10, 0.45), 5000), 0.01, 0.1)
hit(cl, 82.22, PK - 24, -0.2, IR_ROOM)
# dusk birds and a far cab door 0.5 s before the office > gate cut (113.633)
bi = LB.load(HS + "fs-562250_2674794.mp3", 300.0 - 100.0, 1.6)
bi = LB.lp(LB.hp(bi, 1500), 9000)
bi = bi * np.clip(np.arange(len(bi)) / SR / 0.3, 0, 1) * np.clip((1.6 - np.arange(len(bi)) / SR) / 0.9, 0, 1)
bi = bi / (np.sqrt(np.mean(bi ** 2)) + 1e-12) * db(SPEECH - 26)
put(scene, st(bi, -0.2), 113.13)
cd = LB.fade(LB.lp(LB.load(S3S + "fs-778421_8927049.mp3"), 3000), 0.002, 0.1)
hit(cd, 113.20, PK - 22, 0.35, IR_OUT)

# ---------------- cut to the r12 clock ----------------
WIN = [(5.45, 5.45 + 8 / 30), (6.45, 6.45 + 8 / 30)]
NF12 = J11["frames"] - 16
END = NF12 / FPS; N = int(round(END * SR))
voice12 = E.edl_audio(voice, WIN, SR, N, xf=0.04)
scene12 = E.edl_audio(scene, WIN, SR, N, xf=0.08)
subprocess.run([str(Path(".venv-voice/bin/python")), str(P / "score/build_score_v9.py")], check=True, capture_output=True)
music12 = rd(P / "score/score_v9.wav"); music12 = np.pad(music12, ((0, max(0, N - len(music12))), (0, 0)))[:N]
SH = 16 / 30


def t12(x):
    return x if x < 5.45 else (x - 8 / 30 if x < 6.45 else x - SH)


# ---------------- glue, limiter, -14 LUFS (as r11, on the r12 clock) ----------------
def write(path, a, sub="FLOAT"): sf.write(path, a, SR, subtype=sub)
def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])
def glue(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % (10 ** (-9.0 / 20)),
                    "-c:a", "pcm_f32le", str(po)], check=True)
def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(po)], check=True)


S = scene12 + voice12 + music12                                      # = r11's mix0 x db(G11), on the r12 clock
tN = np.arange(N) / SR
HOOK_END = 5.45
T_S6, T_S7 = J11["offsets_r11"]["s6"] - SH, J11["offsets_r11"]["s7"] - SH
_w = np.clip((tN - HOOK_END) / 0.5, 0, 1)
_w = (_w * (1 - np.clip((tN - (T_S6 - 0.08)) / 0.06, 0, 1) * np.clip((T_S7 + 0.012 - tN) / 0.006, 0, 1)))[:, None]
dg = 0.0
for it in range(6):
    write(D / "_pre.wav", S * db(dg)); glue(D / "_pre.wav", D / "_glue.wav")
    gl, _ = sf.read(D / "_glue.wav", always_2d=True); gl = np.pad(gl, ((0, max(0, N - len(gl))), (0, 0)))[:N]
    write(D / "_glue.wav", (1 - _w) * S * db(HOOK_GAIN - G11) + _w * gl); limit(D / "_glue.wav", D / "_lim.wav")
    I, TP = lufs(D / "_lim.wav")
    print("  gain %+.2f dB > %.2f LUFS, true peak %.2f dBTP" % (dg, I, TP), flush=True)
    if abs(I + 14.0) < 0.15:
        break
    dg += -14.0 - I
lim, _ = sf.read(D / "_lim.wav", always_2d=True)
write(D / "reel-r12.wav", lim[:N], "PCM_24")
for f_ in ("_pre.wav", "_lim.wav", "_glue.wav"):
    (D / f_).unlink()
write(D / "stems/music.wav", music12 * db(dg)); write(D / "stems/voice.wav", voice12 * db(dg)); write(D / "stems/scene.wav", scene12 * db(dg))

# ---------------- checks ----------------
m1, s1, v1 = music12.mean(1) * db(dg), scene12.mean(1) * db(dg), voice12.mean(1) * db(dg)
def band(x, a, b): return sosfilt(butter(4, [a, b], "band", fs=SR, output="sos"), x)
lines = []
for l in J11["lines"]:
    a_, b_ = t12(l["at"]), t12(l["end"])
    sa, sb = int(a_ * SR), int(b_ * SR)
    vs = v1[sa:sb]
    if not len(vs) or np.abs(vs).max() == 0:                     # a line inside v7c's own mix (s6 boy): no stem
        lines.append(dict(line=l["line"], text=l["text"], at=round(a_, 3), end=round(b_, 3), voice_db=None))
        continue
    vact = vs[np.abs(vs) > 0.05 * np.abs(vs).max()]
    vdb = rdb(vact)
    lines.append(dict(line=l["line"], text=l["text"], at=round(a_, 3), end=round(b_, 3), voice_db=round(vdb, 1),
                      music_under=round(vdb - rdb(m1[sa:sb]), 1), scene_under=round(vdb - rdb(s1[sa:sb]), 1),
                      phone_band_music_under=round(rdb(band(vs, 300, 3400)) - rdb(band(m1[sa:sb], 300, 3400)), 1)))
mix = lim[:N].mean(1)
w10 = [rdb(mix[i:i + SR // 100]) for i in range(0, N - SR // 100, SR // 100)]
holes = [round(i / 100, 2) for i, v in enumerate(w10) if v < -70 and 0.5 < i / 100 < END - 1.2]
meta = dict(version="r12 reel mix (BUILD-R12-BRIEF.md)", length_s=round(END, 3), frames=NF12, gain_vs_r11_db=round(dg, 2),
            lufs=I, true_peak_dbtp=TP, cut_windows_r11=WIN, fixes=log, holes_10ms_under_m70=holes,
            offsets_r12={k: round(t12(v), 3) for k, v in J11["offsets_r11"].items()}, lines=lines,
            score=dict(file="score/score_v9.wav", json="score/score_v9.json"),
            files=dict(mix="reel-r12.wav", stems=["stems/music.wav", "stems/voice.wav", "stems/scene.wav"]))
json.dump(meta, open(D / "reel-r12.json", "w"), indent=1)
print({k: v for k, v in meta.items() if k not in ("lines",)})
for r in lines:
    print(r)
