"""Reel 14 Darwaza r13: the flight insert put into the r13 sound (BUILD-R13-BRIEF.md note 1), on the r13 clock.
Input: the sound agent's final r13 stems (sound/r13/stems: voice, scene, music at the r13 master gain, on the r12
clock), its phone copy of line A (voice-s4-phoneA.wav), the airport kit (sound/r13/airport), r10's own scene stem for
the plane (r10 scene 4 local 30-109: the jet over the dusk lane, the climb above the clouds).
Clock (build_r13.py): r12 to C = 41.167 s | the insert, 170 frames (5.667 s): plane 80 frames, then the airport cut
(kit t 0.5 on it) | r12 from C + 48 frames on (her chair shot without its 1.6 s of listening to line A).
- voice: line A's phone copy is dropped (his line is DIRECT on the airport, from the kit); line B stays phone.
- scene: her keypad ringtone (r12's sound lead for the old S3 > S4 cut, far at 40.67 s) is rebuilt exactly and
  subtracted (fitted gain): the cut now goes to the sky. The plane's rumble leads the hard cut by 0.3 s. The airport
  bed from its cut to the shot end (20 ms out), her room in on the chair cut (20 ms).
- music: score v9 keeps running under the insert (never a drop): the score is extended by the net 4.067 s with one
  repeat, jumped where the score at t and at t - 4.067 s match best (spectral distance), 0.6 s equal-power join.
Then r13's glue (hook and S6 echo bypassed, as mix_r13.py), limiter and the -14 LUFS loop.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python video/r13/mix_flight_r13.py
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import stft

SR, FPS = 48000, 30
D = Path("sound/r13"); O = D / "stems-flight"; O.mkdir(exist_ok=True)
sys.path.insert(0, "sound/r10"); import lib10 as LB  # noqa: E402
C, INS, TRIM, QA = 1235, 170, 48, 80
Cs, INSs, TRIMs = C / FPS, INS / FPS, TRIM / FPS
DS = INSs - TRIMs


def rd(p): return sf.read(p, always_2d=True)[0]
def db(g): return 10 ** (np.asarray(g, float) / 20)
def rms(x): return float(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
def i_(t): return int(round(t * SR))


voice, scene, music = rd(D / "stems/voice.wav"), rd(D / "stems/scene.wav"), rd(D / "stems/music.wav")
N = len(voice); log = {}
phA = rd(D / "stems/voice-s4-phoneA.wav")[:N]
w = slice(i_(41.5), i_(43.2))
g = float(np.sum(voice[w] * phA[w]) / np.sum(phA[w] ** 2)); log["phoneA_gain"] = round(g, 4)
voice = voice - g * phA
log["phoneA_left_db"] = round(20 * np.log10(rms(voice[w]) + 1e-12), 1)

# ---------------- the ringtone off the S3 tail ----------------
def ring(dur):
    tt_ = np.arange(int(dur * SR)) / SR
    f = np.where((tt_ * 16).astype(int) % 2 == 0, 1320.0, 1660.0)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sign(np.sin(ph)) * 0.5 + np.sin(ph) * 0.5
    return LB.fade(LB.bp(y, 500, 3200), 0.01, 0.04)


IR_ROOM = LB.make_ir(0.5, 0.7, 5000, 31)
x = LB.lp(ring(0.38), 1800); x = x / np.abs(x).max(); x = x + LB.wet(x, IR_ROOM, -12)
a_ = (0.2 + 1) * np.pi / 4
sig = np.stack([x * np.cos(a_), x * np.sin(a_)], 1) * np.sqrt(2)
t0 = 41.20 - 16 / 30                                           # r11 41.20 > r12
best = None
for sh in range(-480, 481, 8):                                 # +-10 ms search (rounding of the r11 > r12 cut)
    i0 = i_(t0) + sh
    seg = scene[i0:i0 + len(sig)]
    gg = float(np.sum(seg * sig) / np.sum(sig ** 2))
    res = rms(seg - gg * sig)
    if best is None or res < best[0]:
        best = (res, sh, gg)
_, sh, gg = best
i0 = i_(t0) + sh
before = rms(LB.bp(scene[i0:i0 + len(sig)].mean(1), 1200, 1800))
scene[i0:i0 + len(sig)] -= gg * sig
after = rms(LB.bp(scene[i0:i0 + len(sig)].mean(1), 1200, 1800))
log["ring_removed"] = dict(at=round(t0 + sh / SR, 4), gain=round(gg, 4), band_db=round(20 * np.log10(after / before), 1))

# ---------------- the r13 clock ----------------
N13 = N + i_(DS)
iC, iI, iT = i_(Cs), i_(Cs + INSs), i_(Cs + TRIMs)


def splice(x, ins):
    return np.concatenate([x[:iC], ins, x[iT:]])[:N13]


# voice: his line DIRECT on the airport (kit, t 0.5 = the airport cut)
v_ins = np.zeros((iI - iC, 2))
line = rd(D / "airport/airport-line.wav")
t_air = QA / FPS                                               # airport cut, s into the insert
k0 = i_(t_air - 0.5)
v_ins[k0:k0 + len(line)] += line[:len(v_ins) - k0]
voice13 = splice(voice, v_ins)

# scene: plane (r10's own) > airport bed > her room
s10 = rd("sound/r10/stems/scene.wav")
t10 = (1398 + 30) / FPS                                         # r10 time of insert q = 0
lead = 0.30
pl = s10[i_(t10 - lead):i_(t10 + t_air + 0.05)].copy()
bed = rd(D / "airport/airport-bed.wav")
r10_air = rms(s10[i_((1398 + 110) / FPS):i_((1398 + 200) / FPS)])
kit_air = rms(bed[i_(0.5):i_(0.5 + (INS - QA) / FPS)])
pl *= kit_air / r10_air                                         # the plane keeps r10's level against its airport
log["plane_gain_db"] = round(20 * np.log10(kit_air / r10_air), 1)
s_ins = np.zeros((iI - iC, 2))
nl = i_(lead)
# the lead: under the S3 tail, faded in over 0.3 s; the S3 room goes out in 60 ms after the cut
up = np.sin(np.linspace(0, np.pi / 2, nl)) ** 2
scene13 = splice(scene, s_ins)
scene13[iC - nl:iC] += pl[:nl] * up[:, None]
tail = scene[iC:iC + i_(0.06)] * np.cos(np.linspace(0, np.pi / 2, i_(0.06)))[:, None] ** 2
scene13[iC:iC + len(tail)] += tail
body = pl[nl:]
ka = i_(t_air)
xo = i_(0.05)
body = body[:ka + xo]
env = np.ones(len(body)); env[ka - xo // 2:] = np.cos(np.linspace(0, np.pi / 2, len(body) - (ka - xo // 2))) ** 2
scene13[iC:iC + len(body)] += body * env[:, None]
b = bed[i_(0.5) - i_(0.05):]                                     # the bed from 50 ms before the cut (the gust's onset)
nb = (iI - iC) - (ka - i_(0.05))
b = b[:nb].copy()
fo = i_(0.02)
b[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo))[:, None] ** 2
scene13[iC + ka - i_(0.05):iC + ka - i_(0.05) + len(b)] += b
# her room fades in over 20 ms on the chair cut (it starts at iI in scene13 = r12's iT)
scene13[iI:iI + fo] *= np.sin(np.linspace(0, np.pi / 2, fo))[:, None] ** 2

# music: one repeat of D s at the best-matching jump
f_, t_, Z = stft(music.mean(1), SR, nperseg=4096, noverlap=3072)
M = np.log(np.abs(Z) + 1e-6)
hop = 1024 / SR
def col(t): return M[:, int(round(t / hop))]
cands = np.arange(Cs - 2.5, Cs + 4.0, 0.02)
dD = DS
score = []
for L in cands:
    dd = [np.mean((col(L + o) - col(L - dD + o)) ** 2) for o in (-0.3, -0.15, 0.0, 0.15, 0.3)]
    score.append(np.mean(dd))
L = float(cands[int(np.argmin(score))])
log["music_jump"] = dict(at=round(L, 3), back_s=round(dD, 3), dist=round(float(min(score)), 3),
                         median_dist=round(float(np.median(score)), 3))
iL, iD = i_(L), i_(dD)
music13 = np.concatenate([music[:iL], music[iL - iD:]])[:N13]
xf = i_(0.6)
u = np.linspace(0, 1, xf)
a0 = music[iL - xf // 2:iL - xf // 2 + xf]
a1 = music[iL - iD - xf // 2:iL - iD - xf // 2 + xf]
music13[iL - xf // 2:iL - xf // 2 + xf] = a0 * np.cos(u * np.pi / 2)[:, None] + a1 * np.sin(u * np.pi / 2)[:, None]


# ---------------- glue, limiter, -14 LUFS (as mix_r13.py; the S6 echo window shifts by D) ----------------
def write(path, a, sub="FLOAT"): sf.write(path, a, SR, subtype=sub)
def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail_ = r[r.rfind("Summary:"):]
    return float(tail_.split("I:")[1].split("LUFS")[0]), float(tail_.split("Peak:")[1].split("dBFS")[0])
def glue(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % (10 ** (-9.0 / 20)),
                    "-c:a", "pcm_f32le", str(po)], check=True)
def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(po)], check=True)


S = scene13 + voice13 + music13
tN = np.arange(N13) / SR
J11 = json.load(open("sound/r11/reel-r11.json")); SH = 16 / 30
T_S6, T_S7 = J11["offsets_r11"]["s6"] - SH + DS, J11["offsets_r11"]["s7"] - SH + DS
_w = np.clip((tN - 5.45) / 0.5, 0, 1)
_w = (_w * (1 - np.clip((tN - (T_S6 - 0.08)) / 0.06, 0, 1) * np.clip((T_S7 + 0.012 - tN) / 0.006, 0, 1)))[:, None]
dg = 0.0
for it in range(6):
    write(D / "_fpre.wav", S * db(dg)); glue(D / "_fpre.wav", D / "_fglue.wav")
    gl = rd(D / "_fglue.wav"); gl = np.pad(gl, ((0, max(0, N13 - len(gl))), (0, 0)))[:N13]
    write(D / "_fglue.wav", (1 - _w) * S * db(dg) + _w * gl); limit(D / "_fglue.wav", D / "_flim.wav")
    I, TP = lufs(D / "_flim.wav")
    print("  gain %+.2f dB > %.2f LUFS, true peak %.2f dBTP" % (dg, I, TP), flush=True)
    if abs(I + 14.0) < 0.15:
        break
    dg += -14.0 - I
lim = rd(D / "_flim.wav")
write(D / "reel-r13-flight.wav", lim[:N13], "PCM_24")
for f_ in ("_fpre.wav", "_flim.wav", "_fglue.wav"):
    (D / f_).unlink()
write(O / "voice.wav", voice13 * db(dg)); write(O / "scene.wav", scene13 * db(dg)); write(O / "music.wav", music13 * db(dg))
log.update(clock="r13", length_s=round(N13 / SR, 3), net_shift_s=round(DS, 4), cut_s=round(Cs, 4),
           airport_cut_s=round(Cs + t_air, 4), airport_line_s=round(Cs + t_air + 1.0, 3), insert_end_s=round(Cs + INSs, 4),
           gain_db=round(dg, 2), lufs=I, true_peak_dbtp=TP,
           note="r13 time = r12 time for t < 41.167; r12 time + 4.0667 for r12 t >= 42.767")
json.dump(log, open(D / "reel-r13-flight.json", "w"), indent=1)
print(json.dumps(log, indent=1))
