"""Reel 14 Darwaza r14m sound (R14M-INTEG-BRIEF.md step 3), on the locked picture video/r14m/darwaza-r14m-pic.mp4.

All edits are made on the r14l clock (= r14k: reel-r14k.wav is r14l's audio), then scene 6's cut (package s6 version a:
r14l [1708, 1720) removed, 30 ms equal-power join, make_s6.py audio("a")) is applied to the mix and to every stem.

0. Stems: stems-r14k-{scene,music,voice}.wav are digital zero from 139.53 s (sound QA nit 14). Restored from
   sound/r13/stems-flight/* (same samples, shift 1180800 = 24.6 s, checked bit-identical over 137.0-139.4 s on all
   three). Proof: the reel's chain (chain.py = mix_r14k.py chain()) on the fixed stems reproduces reel-r14k.wav.
1. Music edits (the music stem only; the score is the bansuri alap, sound/score/src, Sa = E):
   E2 (QA minor 2) the exit before the hook echo glides: 0 dB at 51.8 to -40 dB at 54.1 (raised cosine in dB), gone at
      54.40, silence under the ring (54.43). The old 1.2 s fade is replaced, not added to: after 52.25 the unfaded score
      is the source track at the stem's own offset and gain.
   E1 (QA minor 1) the exit out of scene 8: an extra raised-cosine ramp 0 > -40 dB, 75.9 to 78.4, so the score is far
      down at the white flash (77.8) and gone before "Mummy, office mein hoon" (78.24). Scene 9 unchanged.
   A1 (brief a) "Ji... aap kaun?": the line itself stays in its planned near silence; the score's opening Sa phrase
      (P1, track 0.18: Sa held, leaning on komal re) blooms in the gap right after it (attack 108.62, soft 0.8 s
      in), ducked under his "Mummy... pehchaana nahi? Sourabh... tumhara Beta." and gone before her laugh (115.0).
   A2 (brief a) "Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi.": the score already re-enters on the sob; it now
      swells in the gap before her line (+4 dB, 128.2-129.1), ducks under the whole line, and is released into the
      last picture's own rise after "hogi" (133.55).
   E3 (QA minor 8) the ending: the last note (ga, 139.43) is no longer faded mid-note. 0.9-1.0 s of its steady sustain
      is taken out at a pitch-matched point (120 ms equal-power join inside the held note), so its own decay ends about
      141.0, then the remaining breath/room floor of the track fades out over the last 0.4 s (room under black).
   Ducks: lines keep 28 dB or more over the score in 300 Hz-4 kHz (median over the line's active 100 ms windows).
2. Mix: r14l's own samples everywhere except the edit windows; inside each window the chain on the new stems (6 s
   pre-roll), 20 ms linear blends at the window edges. PCM proof on the 24-bit ints.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14m/mix_r14m.py
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(Path(__file__).parent))
from chain import chain, rd, SR  # noqa: E402

D, O = Path("sound/r14"), Path("sound/r14m")
FPS = 30
def i_(t): return int(round(t * SR))
def dbv(x): return 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
def rc(u): u = np.clip(u, 0, 1); return 0.5 - 0.5 * np.cos(np.pi * u)
BAND = butter(4, [300, 4000], "band", fs=SR, output="sos")
log = {}

# ---------------- 0. stems: restore the tail ----------------
ST = {k: rd(D / f"stems-r14k-{k}.wav") for k in ("scene", "music", "voice")}
R13 = {k: rd(Path("sound/r13/stems-flight") / f"{k}.wav") for k in ("scene", "music", "voice")}
TSH, T0 = 1180800, i_(139.5)
ref = rd(D / "reel-r14k.wav")
N = len(ref)
for k in ST:
    assert np.array_equal(ST[k][i_(137.0):T0], R13[k][i_(137.0) + TSH:T0 + TSH]), k
    ST[k][T0:] = R13[k][T0 + TSH:N + TSH]
src = rd("sound/score/src/bansuri-bhairav-alap-E.wav").mean(1)


def lag_of(stem_mono, t0, t1, off_s, search=200):
    """exact sample offset k (src index = reel index + k) and gain of the stem against the source track"""
    a, b = i_(t0), i_(t1); x = stem_mono[a:b]; k0 = i_(off_s)
    best = max(range(k0 - search, k0 + search + 1), key=lambda k: float(np.dot(src[a + k:b + k], x)))
    s = src[a + best:b + best]
    return best, float(np.dot(s, x) / np.dot(s, s))


mus = ST["music"].copy()
mm = mus.mean(1)
t = np.arange(N) / SR

# E2: the exit before the echo
K2, G2 = lag_of(mm, 52.25, 52.40, 34.68)
U = mus.copy()
a = i_(52.25); xf = i_(0.04); u = np.linspace(0, 1, xf)[:, None]
srcpart = (G2 * src[a + K2:N + K2 if N + K2 <= len(src) else len(src)])
srcpart = np.pad(srcpart, (0, max(0, N - a - len(srcpart))))[:N - a]
U[a:] = srcpart[:, None]
U[a:a + xf] = mus[a:a + xf] * np.cos(u * np.pi / 2) + srcpart[:xf, None] * np.sin(u * np.pi / 2)
e2 = np.where(t < 51.8, 0.0, -40 * rc((t - 51.8) / (54.1 - 51.8)))
e2 = np.where(t > 54.1, -40 - 50 * rc((t - 54.1) / 0.3), e2)
g = 10 ** (e2 / 20); g[t >= 54.40] = 0
W_E2 = (51.8, 54.6)
seg = slice(i_(W_E2[0]), i_(W_E2[1]))
mus[seg] = (U * g[:, None])[seg]
log["E2"] = dict(src_offset_samples=K2, src_gain_db=round(20 * np.log10(G2), 2), ramp="0 dB 51.8 > -40 dB 54.1 > gone 54.40",
                 stem_db_at=dict((f"{x:.1f}", round(dbv(mus[i_(x):i_(x) + 4800]), 1)) for x in (51.8, 52.4, 52.9, 53.4, 53.8, 54.1, 54.3)))

# E1: the exit out of scene 8
W_E1 = (75.9, 80.0)
e1 = -40 * rc((t - 75.9) / 2.5)
g = 10 ** (e1 / 20); g[t >= 78.4] *= 10 ** (-50 * rc((t[t >= 78.4] - 78.4) / 0.3) / 20); g[t >= 78.7] = 0
seg = slice(i_(W_E1[0]), i_(W_E1[1]))
old_e1 = mus[seg].copy()
mus[seg] = mus[seg] * g[seg, None]
log["E1"] = dict(ramp="extra raised cosine 0 > -40 dB 75.9-78.4, gone 78.7",
                 stem_db_old_new_at=dict((f"{x:.1f}", [round(dbv(old_e1[i_(x - 75.9):i_(x - 75.9) + 4800]), 1),
                                                       round(dbv(mus[i_(x):i_(x) + 4800]), 1)]) for x in (75.9, 76.5, 77.0, 77.4, 77.8, 78.2)))

# voice band envelope (for ducks and margins)
vb = sosfilt(BAND, ST["voice"], axis=0)
H10 = 480
def env_db(x, h=H10):
    n = len(x) // h; e = np.sqrt(np.mean(x[:n * h].reshape(n, h, -1) ** 2, axis=(1, 2)))
    return 20 * np.log10(e + 1e-12)
venv = env_db(vb)


def duck_curve(t0, t1, depth, pre=0.12, post=0.15, ramp=0.2, merge=0.7, thr=-45):
    """dB curve: -depth under the words in [t0, t1] (dilated, short gaps merged), raised-cosine ramps"""
    act = venv > thr
    fr = np.arange(len(venv)) * H10 / SR
    act &= (fr >= t0) & (fr < t1)
    idx = np.nonzero(act)[0]
    regs = []
    for k in idx:
        s0 = fr[k] - pre; s1 = fr[k] + H10 / SR + post
        if regs and s0 - regs[-1][1] < merge:
            regs[-1][1] = s1
        else:
            regs.append([s0, s1])
    c = np.zeros(N)
    for s0, s1 in regs:
        a0, a1 = i_(s0 - ramp), i_(s1 + ramp)
        tt = t[a0:a1]
        w = np.minimum(rc((tt - (s0 - ramp)) / ramp), rc(((s1 + ramp) - tt) / ramp))
        c[a0:a1] = np.minimum(c[a0:a1], -depth * w)
    return c, [[round(a_, 2), round(b_, 2)] for a_, b_ in regs]


def margins(music, t0, t1, rel=15):
    """per line: voice minus music in 300 Hz-4 kHz over the line's active 100 ms windows (voice within rel dB of max)"""
    mb = sosfilt(BAND, music[i_(t0) - SR:i_(t1)], axis=0)[SR:]
    v = vb[i_(t0):i_(t1)]
    h = 4800; n = len(v) // h
    vd = np.array([dbv(v[j * h:(j + 1) * h]) for j in range(n)])
    md = np.array([dbv(mb[j * h:(j + 1) * h]) for j in range(n)])
    keep = vd > vd.max() - rel
    m_ = vd[keep] - md[keep]
    return dict(median=round(float(np.median(m_)), 1), p10=round(float(np.percentile(m_, 10)), 1),
                min=round(float(m_.min()), 1), windows=int(keep.sum()))


LINES = {"Ji... aap kaun?": (106.5, 108.65), "Mummy... pehchaana nahi? Sourabh... tumhara Beta.": (109.85, 114.45),
         "(laughs) Mera Beta? Woh toh itna sa hai.": (115.0, 119.15),
         "Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi.": (129.55, 133.55)}
log["margins_before"] = {k: margins(ST["music"], *v) for k, v in LINES.items()}

# A1: the bloom after "Ji... aap kaun?"
TA, TRK0 = 108.62, 0.18
L1 = np.zeros(N)
a = i_(TA); n_ = i_(6.85 - TRK0)
L1[a:a + n_] = src[i_(TRK0):i_(TRK0) + n_]
ein = np.where(t < TA, -120.0, -30 * (1 - rc((t - TA) / 0.8)))
eout = np.where(t > 114.4, -120 * rc((t - 114.4) / 0.5), 0.0)
L1 = L1 * 10 ** ((ein + eout) / 20)
# level: the bloom's 400 ms band peak in the gap 108.65-109.85 at -28 dBFS
gap = slice(i_(108.65), i_(109.85))
lb = sosfilt(BAND, L1)[gap]
pk = max(dbv(lb[j:j + 19200]) for j in range(0, len(lb) - 19200, 960))
gA = 10 ** ((-28.0 - pk) / 20)
L1 *= gA
W_A1 = (108.4, 115.2)
HIS = "Mummy... pehchaana nahi? Sourabh... tumhara Beta."
for depthA in np.arange(10, 30.5, 1.0):                        # the shallowest duck that keeps his line 28 dB clear
    dA, regsA = duck_curve(108.0, 115.0, depthA)
    L1d = L1 * 10 ** (dA / 20)
    trial = mus.copy(); trial[i_(W_A1[0]):i_(W_A1[1])] += L1d[i_(W_A1[0]):i_(W_A1[1]), None]
    mgA = margins(trial, *LINES[HIS])
    if mgA["median"] >= 28.5 and mgA["p10"] >= 24.0:
        break
mus[i_(W_A1[0]):i_(W_A1[1])] += L1d[i_(W_A1[0]):i_(W_A1[1]), None]
log["A1"] = dict(material="score P1 (track 0.18-6.85: Sa held, leaning on komal re, Ni, home), attack 108.62",
                 gain_db=round(20 * np.log10(gA), 1), gap_peak_band_db=-28.0, duck_db=float(depthA), duck_regions=regsA,
                 layer_band_db_at=dict((f"{x:.2f}", round(dbv(sosfilt(BAND, L1d)[i_(x):i_(x) + 4800]), 1))
                                       for x in (108.7, 109.0, 109.4, 109.7, 110.2, 110.7, 111.5, 112.6, 113.2, 114.0, 114.6)))

# A2: "Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi."
W_A2 = (128.0, 134.2)
def a2_curve(depth):
    knots = [(128.0, 0), (128.2, 0), (128.6, 4), (129.1, 4), (129.5, -depth), (133.55, -depth), (133.9, 0)]
    c = np.zeros(N)
    for (x0, y0), (x1, y1) in zip(knots, knots[1:]):
        m_ = (t >= x0) & (t < x1)
        c[m_] = y0 + (y1 - y0) * rc((t[m_] - x0) / (x1 - x0))
    return c
for depth in np.arange(6, 24.5, 0.5):
    trial = mus.copy(); sl = slice(i_(W_A2[0]), i_(W_A2[1]))
    trial[sl] *= 10 ** (a2_curve(depth)[sl, None] / 20)
    mg = margins(trial, *LINES["Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi."])
    if mg["median"] >= 28.0:
        break
sl = slice(i_(W_A2[0]), i_(W_A2[1]))
mus[sl] *= 10 ** (a2_curve(depth)[sl, None] / 20)
log["A2"] = dict(curve="0 dB 128.2 > +4 dB 128.6-129.1 > -D 129.5-133.55 > 0 dB 133.9", D_db=float(depth),
                 stem_band_db_at=dict((f"{x:.2f}", round(dbv(sosfilt(BAND, mus.mean(1))[i_(x):i_(x) + 4800]), 1))
                                      for x in (128.2, 128.6, 128.9, 129.3, 130.0, 131.0, 132.0, 133.0, 133.7, 134.0)))

# E3: the ending
KE, GE = lag_of(mm, 139.45, 139.62, -104.533)
best = None
for j in np.arange(35.00, 35.16, 0.005):                        # track time of the join, inside the held ga
    for r in np.arange(0.88, 1.02, 0.002):                      # sustain removed
        a0, a1 = i_(j), i_(j + r)
        w = 2400
        x, y = src[a0 - w:a0 + w], src[a1 - w:a1 + w]
        c = float(np.dot(x, y) / np.sqrt(np.dot(x, x) * np.dot(y, y)))
        lv = abs(dbv(x) - dbv(y))
        sc = c - 0.05 * lv
        if best is None or sc > best[0]:
            best = (sc, float(j), float(r), c, lv)
_, JT, RR, CJ, LJ = best
J = i_(JT) - KE                                                 # reel sample of the join
RS = i_(JT + RR) - i_(JT)
XF = i_(0.12)
cont = GE * src[J + KE + RS - XF // 2:]
cont = np.pad(cont, (0, max(0, N - (J - XF // 2) - len(cont))))[:N - (J - XF // 2)]
new_end = mus[:, 0].copy()
a = J - XF // 2
u = (np.arange(XF) + 0.5) / XF
new_end[a:a + XF] = mus[a:a + XF, 0] * np.cos(u * np.pi / 2) + cont[:XF] * np.sin(u * np.pi / 2)
new_end[a + XF:] = cont[XF:]
# the floor after the note's own decay fades out over the last 0.4 s
fo = np.where(t > 141.0, 1 - rc((t - 141.0) / 0.38), 1.0)
new_end *= fo
W_E3 = (139.3, N / SR)
mus[i_(W_E3[0]):, :] = new_end[i_(W_E3[0]):, None]
log["E3"] = dict(src_offset_samples=KE, gain_db=round(20 * np.log10(GE), 2), join_reel_s=round(J / SR, 4),
                 join_track_s=round(JT, 3), sustain_removed_s=round(RR, 3), join_corr=round(CJ, 3), join_level_diff_db=round(LJ, 2),
                 stem_db_at=dict((f"{x:.2f}", round(dbv(mus[i_(x):i_(x) + 4800]), 1))
                                 for x in (139.4, 139.7, 140.0, 140.3, 140.6, 140.9, 141.0, 141.2, 141.35)))

STN = dict(ST, music=mus)
log["margins_after"] = {k: margins(mus, *v) for k, v in LINES.items()}

# ---------------- 2. the mix ----------------
sum_old = ST["scene"] + ST["music"] + ST["voice"]
sum_new = STN["scene"] + STN["music"] + STN["voice"]
WINS = [W_E2, W_E1, W_A1, W_A2, W_E3]
out = ref.copy()
fx = i_(0.02)
proof_chain = {}
for (w0, w1) in WINS:
    a0, a1 = max(0, i_(w0) - i_(6.0)), min(N, i_(w1) + i_(1.0))
    yn = chain(sum_new, a0, a1)
    yo = chain(sum_old, a0, a1)
    s0, s1 = i_(w0) - a0, min(i_(w1), N) - a0
    err = np.abs(yo[s0:s1] - ref[a0 + s0:a0 + s1]).max() * 2 ** 23
    proof_chain[f"{w0}-{round(w1, 2)}"] = round(float(err), 1)
    y = yn[s0:s1]
    n = s1 - s0
    bl = np.ones(n); bl[:fx] = np.linspace(0, 1, fx)
    if i_(w1) < N:
        bl[-fx:] = np.linspace(1, 0, fx)
    out[a0 + s0:a0 + s1] = ref[a0 + s0:a0 + s1] * (1 - bl[:, None]) + y * bl[:, None]
log["chain_old_stems_vs_r14l_max_lsb_in_windows"] = proof_chain

# full-length stem proof (fixed stems through the chain vs r14l)
yfull = chain(sum_old, 0, N)
d = np.abs(yfull - ref).max(1) * 2 ** 23
blk = 4800; nb = len(d) // blk; mx = d[:nb * blk].reshape(nb, blk).max(1)
bad = [[round(k * 0.1, 1), int(v)] for k, v in enumerate(mx) if v > 8]
log["stems_proof"] = dict(method="chain(fixed r14k stems) vs reel-r14k.wav, whole reel, 24-bit LSB",
                          max_lsb_outside_listed=int(max(v for k, v in enumerate(mx) if v <= 8)),
                          blocks_over_8_lsb=bad[:40], n_blocks_over_8=len(bad))

# ---------------- 3. scene 6 cut (package s6, version a) ----------------
CA, CB, CXF = 1708 * 1600, 1720 * 1600, 1440
def cut(x):
    tt = np.linspace(0, np.pi / 2, CXF)[:, None]
    head = x[:CA + CXF // 2].copy(); tail = x[CB - CXF // 2:].copy()
    head[-CXF:] = head[-CXF:] * np.cos(tt) + tail[:CXF] * np.sin(tt)
    return np.concatenate([head, tail[CXF:]])
out_c = cut(out)
O.mkdir(exist_ok=True)
sf.write(O / "reel-r14m.wav", out_c, SR, subtype="PCM_24")
for k, x in STN.items():
    sf.write(O / f"stems-r14m-{k}.wav", cut(x).astype(np.float32), SR, subtype="FLOAT")

# ---------------- 4. proofs ----------------
A = sf.read(D / "reel-r14k.wav", dtype="int32")[0].astype(np.int64)
B = sf.read(O / "reel-r14m.wav", dtype="int32")[0].astype(np.int64)
sh = CB - CA
def to_new(s): return s if s < CA else s - sh
mask = np.ones(len(B), bool)
for w0, w1 in WINS:
    mask[to_new(i_(w0)):to_new(min(i_(w1), N))] = False
mask[CA - CXF // 2:CA + CXF // 2] = False
Aref = np.concatenate([A[:CA], A[CB:]])
diff_out = int(np.abs(Aref[mask] - B[mask]).max())
s6_join_same = bool(np.array_equal(
    (lambda z: z[CA - CXF // 2:CA + CXF // 2])(cut(ref)), (lambda z: z[CA - CXF // 2:CA + CXF // 2])(out_c)))
log["pcm_proof"] = dict(max_abs_diff_int24_outside_windows_and_join=diff_out,
                        windows_r14l_s=[[w0, round(w1, 3)] for w0, w1 in WINS],
                        windows_r14m_s=[[round(to_new(i_(w0)) / SR, 3), round(to_new(min(i_(w1), N)) / SR, 3)] for w0, w1 in WINS],
                        s6_join_equals_r14l_cut=s6_join_same,
                        s6_cut="r14l samples [2732800, 2752000) removed (56.9333-57.3333 s), 30 ms equal-power join")


def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    return float(tl.split("I:")[1].split("LUFS")[0]), float(tl.split("Peak:")[1].split("dBFS")[0])
Lv, TP = lufs(O / "reel-r14m.wav")
log.update(length_s=round(len(out_c) / SR, 4), length_frames=len(out_c) / 1600, lufs_wav=Lv, true_peak_wav=TP)
json.dump(log, open(O / "reel-r14m.json", "w"), indent=1)
print(json.dumps(log, indent=1))
