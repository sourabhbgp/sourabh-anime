"""Reel 14 Darwaza r14j sound (CUT-R14J-BRIEF.md): scenes 5 to 10 lose 422 frames (14.07 s). Base: the r14i stems.

Picture (r14i frames kept): [0,1575) [1592,1652) [1749,1947) [2060,2153) [2255,2538) [2553,3146) [3197,3272)
[3287,4093) [4105,end). Cuts on the new clock: C1 1575 (S5 wide head, 17 f), C2 1635 (S5 wide tail + the hook echo,
97 f), C3 1833 (S7 close: her two lines after "Beta...?", 113 f), C4 1926 (S8 polish, 102 f), C5 2209 (S8 her alone, head, 15 f),
C6 2802 (S9 corridor tail + S10 opening wide, 51 f), C7 2877 (S10 bell shot tail, 15 f), C8 3683 (S10 switch tail, 12 f).

Every stem is old samples with a piecewise shift (old = new + shift), equal-power crossfades at each join:
  voice: the picture's shifts, joins in silence, C7 5 f early (her "Aa gaya!" starts 2 f before the cut).
  scene: the picture's shifts. C2 is the snap (20 ms) onto the boys, and the hook's own THUD (sound/hook/stems/r6/fx.wav,
         at the reel's hook gain, through the shut door: 4th-order low pass 650 Hz, -17 dB) lands 3 f after it, so
         the fall is heard (the brief: "the thud carries the fall"). C4 ends 0.02 s before the cut (the set-down taps
         sit on it). C6 2 f early (past a thump in the cut wide). C7: the long ring is spliced inside the bell shot at a
         spectral and level match (old 3261.5 > 3276.5, 0.2 s), so the perspective change stays on the cut.
  music: removals at pitch-matched points (spectral + level + onset search), never on an attack:
         M1 17 f at 52.10 (A into A), M3 215 f at 70.46 (E into E, just before the gate), M5 15 f at 85.34 (A into
         G#/A, her alone at the gate), M7 12 f at 137.62 (in the held chord after the pulse's last note, into the duck
         under his sobs; inside the pulse any 0.4 s cut breaks its 0.317 s grid); M2 (97 f), M6 (51 + 15 f) sit where
         the score is silent.
Mix: r13's glue (with its scene 6 bypass) + limiter chain (mix_r14f.py) on new [CH0, CH1]; used only in windows round
the joins (1 s settle each side), 20 ms blends; everywhere else r14i's own samples, shifted by the picture's shift.
PCM proof on the 24-bit ints.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/mix_r14j.py
"""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

SR, FPS = 48000, 30
D = Path("sound/r14")
F = SR // FPS
def rd(p): return sf.read(p, always_2d=True)[0]
def i_(t): return int(round(t * SR))
P = lambda f: int(round(f * F))                                # noqa: E731

# The r14i stems (= r14h's, = r14g's) never got r14g's 1.9 s cut (cut_r14g.py: removed 124.053-125.953 on the r14g
# master, 60 ms equal-power join): after r14i 112.586 s they run 91200 samples late against reel-r14i.wav (and the
# picture), and stop 1.9 s before its end. Fixed here first (the same cut, the same join), then everything below.
R14G_CUT, R14G_REM, R14G_XF = int(round((124.053 + 4.5 - 479 / 30) * SR)), 91200, int(0.06 * SR)
def fix_r14g(x):
    y = np.zeros_like(x); y[:R14G_CUT] = x[:R14G_CUT]
    n = len(x) - R14G_CUT - R14G_REM; y[R14G_CUT:R14G_CUT + n] = x[R14G_CUT + R14G_REM:]
    a = R14G_CUT - R14G_XF // 2; u = (np.arange(R14G_XF) + 0.5) / R14G_XF
    y[a:a + R14G_XF] = (x[a:a + R14G_XF] * np.cos(u * np.pi / 2)[:, None]
                        + x[a + R14G_REM:a + R14G_REM + R14G_XF] * np.sin(u * np.pi / 2)[:, None])
    return y
scene, music, voice = (fix_r14g(rd(D / f"stems-r14i-{k}.wav")) for k in ("scene", "music", "voice"))
ref = rd(D / "reel-r14i.wav")
REMOVED = 422
TOT = REMOVED * F

KEEP = [(0, 1575), (1592, 1652), (1749, 1947), (2060, 2153), (2255, 2538), (2553, 3146), (3197, 3272), (3287, 4093),
        (4105, None)]
def cuts():
    n, out, sh = 0, [], 0
    for k, (a, b) in enumerate(KEEP):
        if k:
            out.append((n, a - n))
        n += (b if b is not None else 4580) - a
    return out
CUTS = cuts()                                                  # [(new frame, shift after)]
assert CUTS[-1][1] == REMOVED, CUTS
C = {f"C{k + 1}": c for k, c in enumerate(CUTS)}
SH = {f"C{k + 1}": s for k, (c, s) in enumerate(CUTS)}


def edit(x, joins, n_out):
    """joins: [(centre_new_sample, shift_after_samples, xfade_samples)], sorted; shift starts at 0."""
    out = np.zeros((n_out, x.shape[1]))
    edges = [(-10 ** 9, 0, 0)] + list(joins) + [(10 ** 12, None, 0)]
    for k in range(len(edges) - 1):
        c0, sh, x0 = edges[k]
        c1, _, x1 = edges[k + 1]
        a = max(0, c0 - x0 // 2); b = min(n_out, c1 + x1 // 2)
        if b <= a:
            continue
        n = np.arange(a, b)
        w = np.ones(b - a)
        if x0:
            u = np.clip((n - (c0 - x0 // 2) + 0.5) / x0, 0, 1); w *= np.sin(u * np.pi / 2)
        if x1:
            u = np.clip((n - (c1 - x1 // 2) + 0.5) / x1, 0, 1); w *= np.cos(u * np.pi / 2)
        src = n + sh
        ok = (src >= 0) & (src < len(x))
        out[n[ok]] += x[src[ok]] * w[ok, None]
    return out


N_OUT = len(ref) - TOT
def pk_db(x): return round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1)

# ---------------- voice ----------------
VJ = []
for name in ("C1", "C2", "C3", "C4", "C5", "C6"):
    VJ.append((P(C[name][0]) + (i_(0.011) if name == "C2" else 0), P(SH[name]), i_(0.02)))   # C2: after a 1-frame blip in the echo
VJ.append((P(C["C7"][0] - 5), P(SH["C7"]), i_(0.02)))         # before her "Aa gaya!" onset (old 3285)
VJ.append((P(C["C8"][0]), P(SH["C8"]), i_(0.02)))
voice_at_joins = []
prev = 0
for c, sh, xf in VJ:
    w = xf // 2                                                # the samples each side actually uses in the fade
    voice_at_joins.append(dict(new_s=round(c / SR, 3), pre_dbfs=pk_db(voice[c - w + prev:c + w + prev]),
                               post_dbfs=pk_db(voice[c - w + sh:c + w + sh])))
    assert voice_at_joins[-1]["pre_dbfs"] < -60 and voice_at_joins[-1]["post_dbfs"] < -60, voice_at_joins[-1]
    prev = sh
voice_n = edit(voice, VJ, N_OUT)

# ---------------- scene ----------------
RING_P = 3261.5                                                # old r14i frame: the ring splice (spectral match)
SJ = [(P(C["C1"][0]), P(SH["C1"]), i_(0.15)),
      (P(C["C2"][0]), P(SH["C2"]), i_(0.02)),                  # the snap onto the boys
      (P(C["C3"][0]), P(SH["C3"]), i_(0.20)),
      (P(C["C4"][0]) - i_(0.08), P(SH["C4"]), i_(0.12)),       # done before the set-down taps on the cut
      (P(C["C5"][0]), P(SH["C5"]), i_(0.20)),
      (P(C["C6"][0] - 2), P(SH["C6"]), i_(0.10)),              # after-side starts past the thump in the cut wide
      (P(RING_P - SH["C6"]), P(SH["C7"]), i_(0.20)),           # inside the long ring
      (P(C["C8"][0]), P(SH["C8"]), i_(0.15))]
scene_n = edit(scene, SJ, N_OUT)
# the thud through the shut door, 3 frames into the boys' shot
fx = rd("sound/hook/stems/r6/fx.wav")
HOOK_GAIN = 1.7161                                             # fx stem > reel scene stem (least squares at the echo thud, r = 0.998)
THUD_DB = -17.0                                                # full band about level with the boys' laughter, 4 dB under it on the phone band
T_FX = 1.58                                                    # the thud's loudest 20 ms window in fx.wav
th = fx[i_(T_FX - 0.05):i_(T_FX + 0.85)] * HOOK_GAIN
sos = butter(4, 650, "low", fs=SR, output="sos")
th = sosfilt(sos, th, axis=0) * 10 ** (THUD_DB / 20)
th[-i_(0.1):] *= np.linspace(1, 0, i_(0.1))[:, None]
T_THUD = P(C["C2"][0] + 3)
scene_n[T_THUD:T_THUD + len(th)] += th
thud_peak_db = pk_db(th)

# ---------------- music: matched removals ----------------
MUSIC = [(52.10, 0, 17, "A into A, in scene 5's fade before the age-change wide (M1)"),
         (None, 17, 114, "score silent after its fade: S5 wide tail + the hook echo (M2, on C2)"),
         (70.46, 114, 329, "E into E, 0.13 s before the gate cut: the scene 7 lines and the polish (M3)"),
         (85.34, 329, 344, "A into G#-A, under her alone at the gate (M5)"),
         (None, 344, 395, "score silent: corridor tail + S10 opening wide (M6a, on C6)"),
         (None, 395, 410, "score silent: the bell shot (M6b, on C7)"),
         (137.62, 410, 422, "in the held chord after the last pulse (137.26), into the duck under his sobs (M7)")]
MJ = []
for t, sb, sa, _ in MUSIC:
    if t is None:
        c = {114: C["C2"][0], 395: C["C6"][0], 410: C["C7"][0]}[sa]
        MJ.append((P(c), P(sa), i_(0.02)))
    else:
        MJ.append((i_(t) - P(sb), P(sa), i_(0.4) if sa == REMOVED else i_(0.6)))
for (c, sh, _), (t, sb, sa, _w) in zip(MJ, MUSIC):
    if t is None:
        assert np.abs(music[c + P(sb) - i_(0.1):c + P(sa) + i_(0.1)]).max() < 10 ** (-70 / 20), (sb, sa)           # the faded-out tail, inaudible
music_n = edit(music, MJ, N_OUT)

mm = music.mean(1)
NW = 8192
fr_ = np.fft.rfftfreq(NW, 1 / SR); band = (fr_ > 150) & (fr_ < 5000)
def spec(c):
    x = mm[c - NW // 2:c + NW // 2] * np.hanning(NW)
    return np.log(np.abs(np.fft.rfft(x))[band] + 1e-6)
def lvl(c, w=i_(0.3)): return round(float(20 * np.log10(np.sqrt(np.mean(mm[c - w:c] ** 2)) + 1e-9)), 1)
def lvl_after(c, w=i_(0.3)): return round(float(20 * np.log10(np.sqrt(np.mean(mm[c:c + w] ** 2)) + 1e-9)), 1)
def pitch(c):
    x = mm[c - NW // 2:c + NW // 2] * np.hanning(NW); s = np.abs(np.fft.rfft(x)); k = (fr_ > 100) & (fr_ < 1200)
    return round(float(fr_[k][np.argmax(s[k])]))
music_joins = []
for (c, sh, xf), (t, sb, sa, why) in zip(MJ, MUSIC):
    if t is None:
        music_joins.append(dict(new_s=round(c / SR, 3), removed_f=sa - sb, why=why)); continue
    p = i_(t); q = p + P(sa - sb)
    sp = float(np.mean([np.mean((spec(p + i_(d)) - spec(q + i_(d))) ** 2) for d in (-0.3, -0.15, 0, 0.15, 0.3)]))
    music_joins.append(dict(new_s=round(c / SR, 3), old_s=t, removed_f=sa - sb, spec=round(sp, 3),
                            level_before_db=lvl(p), level_after_db=lvl_after(q), pitch_hz=[pitch(p), pitch(q)],
                            xf_ms=round(xf / SR * 1000), why=why))
def dips(x, a, b):
    m = x.mean(1); r = []
    def L(s, e): return 20 * np.log10(np.sqrt(np.mean(m[i_(s):i_(e)] ** 2)) + 1e-9)
    for t in np.arange(a, b, 0.5):
        w = L(t, t + 1)
        med = np.median([L(s, s + 1) for s in np.arange(max(0, t - 5), t + 5, 1.0)])
        if med > -60:
            r.append((round(float(t), 1), round(float(med - w), 1)))
    return sorted(r, key=lambda z: -z[1])[:6]

# ---------------- the chain (mix_r14i.py) ----------------
# r13's glue bypass (mix_r13.py / mix_r14f.py): scene 6 runs unglued, [T_S6 - 0.02, T_S7 + 0.006] with 60 / 6 ms ramps.
# r14i clock: T_S6 = 71.3673 (flight) - 479/30 = 55.4007, T_S7 = 61.8337. New clock: the echo is gone, so the bypass
# starts the same 0.087 s before the boys' shot (C2) and ends on scene 7 moved by 114 frames.
T6_OLD, T7_OLD = 71.36733333333333 - 479 / 30, 77.80033333333333 - 479 / 30
T6_NEW, T7_NEW = C["C2"][0] / FPS - (1664 / FPS - T6_OLD), T7_OLD - SH["C2"] / FPS
def gw(a0, a1, t6, t7):
    t = np.arange(a0, a1) / SR
    w = np.clip((t - 5.45) / 0.5, 0, 1)
    return (w * (1 - np.clip((t - (t6 - 0.08)) / 0.06, 0, 1) * np.clip((t7 + 0.012 - t) / 0.006, 0, 1)))[:, None]

def chain(S, a0, a1, tag, t6, t7):
    tmp = D / f"_j{tag}"; tmp.mkdir(exist_ok=True)
    x = S[a0:a1]
    sf.write(tmp / "pre.wav", x, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "pre.wav"), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % 10 ** (-9.0 / 20),
                    "-c:a", "pcm_f32le", str(tmp / "glue.wav")], check=True)
    gl = rd(tmp / "glue.wav"); gl = np.pad(gl, ((0, max(0, len(x) - len(gl))), (0, 0)))[:len(x)]
    w = gw(a0, a1, t6, t7)
    sf.write(tmp / "glue2.wav", (1 - w) * x + w * gl, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "glue2.wav"), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(tmp / "lim.wav")], check=True)
    y = rd(tmp / "lim.wav")[:len(x)]
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    return y

def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
P0 = i_(51.0)                                                  # before M1 (52.10 - 0.3)
P1 = MJ[-1][0] + i_(0.2) + i_(1.8)                             # after the last join (M7) + its fade + 1.8 s
CH0, CH1 = P0 - i_(6.0), P1 + i_(3.0)
n = min(len(scene), len(music), len(voice))
y_old = chain(scene[:n] + music[:n] + voice[:n], CH0, CH1 + TOT, "o", T6_OLD, T7_OLD)
chk = slice(P0 - CH0, CH1 + TOT - CH0 - i_(0.5))
chain_check = rdb(y_old[chk] - ref[CH0:CH1 + TOT][chk]) - rdb(ref[CH0:CH1 + TOT][chk])
y_new = chain(scene_n + music_n + voice_n, CH0, CH1, "n", T6_NEW, T7_NEW)
seam0 = rdb(y_new[P0 - CH0 - i_(0.5):P0 - CH0] - ref[P0 - i_(0.5):P0])
seam1 = rdb(y_new[P1 - CH0:P1 - CH0 + i_(0.5)] - ref[P1 + TOT:P1 + TOT + i_(0.5)])

# Where every stem is r14i's shifted by the picture's own shift, the result is r14i's samples (shifted) copied as they
# are; the new chain output is used only in windows round the joins (every 10 ms block where a stem differs, widened by
# 1 s each side so the glue and limiter have settled), 20 ms blends at the window edges.
def shift_at(n):
    sh = 0
    for c, s_ in CUTS:
        if P(c) <= n:
            sh = s_
    return P(sh)
BLK = i_(0.01)
bad = np.zeros((P1 - P0 + BLK - 1) // BLK, bool)
for k in range(len(bad)):
    a_ = P0 + k * BLK; b_ = min(P1, a_ + BLK); sh = shift_at(a_)
    if shift_at(b_ - 1) != sh or not all(np.array_equal(xn[a_:b_], xo[a_ + sh:b_ + sh])
                                         for xn, xo in ((scene_n, scene), (music_n, music), (voice_n, voice))):
        bad[k] = True
DIL = i_(1.0) // BLK
badd = bad.copy()
for k in np.nonzero(bad)[0]:
    badd[max(0, k - DIL):k + DIL + 1] = True
wins = []
k = 0
while k < len(badd):
    if badd[k]:
        j = k
        while j < len(badd) and badd[j]:
            j += 1
        wins.append((P0 + k * BLK, min(P1, P0 + j * BLK))); k = j
    else:
        k += 1
out = np.concatenate([ref[:P1], ref[P1 + TOT:]])
for a_, b_ in zip([P0] + [w[1] for w in wins], [w[0] for w in wins] + [P1]):   # the copied stretches
    if b_ > a_:
        sh = shift_at(a_); assert shift_at(b_ - 1) == sh
        out[a_:b_] = ref[a_ + sh:b_ + sh]
fx_ = i_(0.02)
win_log = []
for a_, b_ in wins:
    y = y_new[a_ - CH0:b_ - CH0].copy()
    bl = np.ones(b_ - a_); bl[:fx_] = np.linspace(0, 1, fx_); bl[-fx_:] = np.linspace(1, 0, fx_)
    s0, s1 = shift_at(a_ - 1), shift_at(b_)                    # the copied sides' shifts
    base = np.zeros_like(y)
    base[:fx_] = ref[a_ + s0:a_ + s0 + fx_]; base[-fx_:] = ref[b_ - fx_ + s1:b_ + s1]
    out[a_:b_] = base * (1 - bl[:, None]) + y * bl[:, None]
    e0 = rdb(y_new[a_ - CH0:a_ - CH0 + i_(0.2)] - ref[a_ + s0:a_ + s0 + i_(0.2)])
    e1 = rdb(y_new[b_ - CH0 - i_(0.2):b_ - CH0] - ref[b_ + s1 - i_(0.2):b_ + s1])
    win_log.append(dict(new_s=[round(a_ / SR, 3), round(b_ / SR, 3)], edge_new_vs_copied_db=[round(float(e0), 1), round(float(e1), 1)]))
sf.write(D / "reel-r14j.wav", out, SR, subtype="PCM_24")
for k_, x in (("scene", scene_n), ("music", music_n), ("voice", voice_n)):
    sf.write(D / f"stems-r14j-{k_}.wav", x.astype(np.float32), SR, subtype="FLOAT")

A = sf.read(D / "reel-r14i.wav", dtype="int32")[0].astype(np.int64)
B = sf.read(D / "reel-r14j.wav", dtype="int32")[0].astype(np.int64)
before = int(np.abs(A[:P0] - B[:P0]).max())
after = int(np.abs(A[P1 + TOT:] - B[P1:]).max())
voice_after = bool(np.array_equal(voice_n[P1:len(voice_n) - R14G_REM], voice[P1 + TOT:len(voice_n) - R14G_REM + TOT]))
spans = []
for a_, b_ in zip([P0] + [w[1] for w in wins], [w[0] for w in wins] + [P1]):
    if b_ > a_:
        sh = shift_at(a_)
        spans.append(dict(new_s=[round(a_ / SR, 2), round(b_ / SR, 2)], shift_f=sh // F,
                          max_abs_int24=int(np.abs(B[a_ + fx_:b_ - fx_] - A[a_ + sh + fx_:b_ + sh - fx_]).max())))
new_s_total = round(sum(b_ - a_ for a_, b_ in wins) / SR, 2)

def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    return float(tl.split("I:")[1].split("LUFS")[0]), float(tl.split("Peak:")[1].split("dBFS")[0])

I, TP = lufs(D / "reel-r14j.wav")
log = dict(removed_frames=REMOVED, removed_samples=TOT, length_s=round(len(out) / SR, 4),
           cuts_new_frame_shift=CUTS,
           voice_joins=voice_at_joins,
           scene_joins=[dict(new_s=round(c / SR, 3), shift_f=round(s / F, 2), xf_ms=round(x / SR * 1000)) for c, s, x in SJ],
           thud=dict(new_s=round(T_THUD / SR, 3), source="sound/hook/stems/r6/fx.wav 1.53-2.43 s", lp_hz=650,
                     gain_db=round(20 * np.log10(HOOK_GAIN) + THUD_DB, 1), peak_dbfs=thud_peak_db),
           music_joins=music_joins, music_worst_dips_db=dips(music_n, 48.0, 130.0),
           chain_old_vs_r14i_db=round(float(chain_check), 1), seam_db=dict(at_P0=round(float(seam0), 1), at_P1=round(float(seam1), 1)),
           copied_new_s=[round(P0 / SR, 3), round(P1 / SR, 3)],
           pcm_proof=dict(max_abs_diff_before_int24=before, max_abs_diff_after_shifted_int24=after,
                          voice_after_identical_shifted=voice_after),
           new_mix_windows=win_log, new_mix_seconds=new_s_total, copied_spans_vs_r14i_shifted=spans,
           lufs_wav=I, true_peak_wav=TP)
json.dump(log, open(D / "reel-r14j.json", "w"), indent=1)
print(json.dumps(log, indent=1))
