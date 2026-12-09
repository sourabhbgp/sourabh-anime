"""Reel 14 Darwaza r14n sound (R14N-INTEG-BRIEF.md), on the locked picture video/r14n/darwaza-r14n-pic.mp4.

Base: sound/r14m/reel-r14m.wav (r14m's audio) + sound/r14m/stems-r14m-{scene,music,voice}.wav, r14m clock.
0. Stems proof: the reel's chain (sound/r14m/chain.py; scene 6 bypass t7 moved -0.4 s by r14m's s6 cut) on the r14m stems
   vs reel-r14m.wav, whole reel, 24-bit LSB.
1. Edits on the r14m clock (stems only):
   V9  voice: mute r14m frames [2693, 2732) (her "Rakhti hoon..."; 20 ms fade ending at 2693) (package n9 audio 1).
   T9  scene: the dead line, n9's disconnect-tone.wav at r14m 2690 (89.667 s), dry, as delivered (-28 dBFS RMS on).
   D9  scene: the office bed eases 4 dB down after the tone (89.75-90.55) and stays down to the cut: the world goes
       quiet under his stunned face. The score is already silent through scene 9 (r14m E1), so nothing to thin there.
   P8  "Pagal Dadi!" (the lane boys, voice stem 73.75-75.45): +5 dB, and the score 4 dB under it (0.2 s ramps).
   A3  scene 10 arc: (a) the tanpura drone builds through "(laughs) Mera Beta? Woh toh itna sa hai." and "Aur aap
       ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya." (+10 dB by 123.6 in the gaps, ducked under the words
       so each line keeps 28 dB or more over the score in 300 Hz-4 kHz); (b) the bloom: the score's own P4 (long Sa
       swelling, track 19.25 on) enters in the gap after "aa gaya" at the SAME offset as the score's existing entry on
       the sob (reel = track + 104.1333), so it is one continuous phrase: in 123.55-124.3, full through the bow
       (124.3-125.35), easing 10 dB under the sob, then handing over (coherent sum, same samples) to r14m's A2 swell
       before "Ghar jaiye" by 128.4. r14m's A1 bloom after "aap kaun" and A2 stay: A1 > drone build > bloom > A2 >
       last picture is the one arc.
2. Cuts (latest first, same on every stem and on the mix; equal-power joins): n10 r14m [3063, 3084) (102.1-102.8 s,
   45 ms); n9 [2732, 2875) (100 ms); n9 scene 5 ONE audio segment [1547, 1595) (60 ms).
3. E2 re-laid on the new clock (package n9 audio 6): the score is NOT cut at scene 5: it plays on from the pre-E2 score
   (r14m's own construction U: r14k music, then the source at lag_of offset K2 from 52.25) and glides 0 dB at 50.6 >
   -40 dB at 52.75 (raised cosine in dB), gone by 52.85, silent under the echo ring (52.83).
4. Mix: the cut reel-r14m samples everywhere except the edit windows; inside each window the chain on the new stems
   (6 s pre-roll), 20 ms linear blends at the window edges. PCM proof on the 24-bit ints.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14n/mix_r14n.py
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

sys.path.insert(0, "sound/r14m")
from chain import chain, rd, SR, T6_R14K, T7_R14K  # noqa: E402

M, O = Path("sound/r14m"), Path("sound/r14n")
O.mkdir(exist_ok=True)
F = 1600
def i_(t): return int(round(t * SR))
def dbv(x): return 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
def rc(u): u = np.clip(u, 0, 1); return 0.5 - 0.5 * np.cos(np.pi * u)
BAND = butter(4, [300, 4000], "band", fs=SR, output="sos")
log = {}

ST = {k: rd(M / f"stems-r14m-{k}.wav") for k in ("scene", "music", "voice")}
R = rd(M / "reel-r14m.wav")
N = len(R); t = np.arange(N) / SR
T6M, T7M = T6_R14K, T7_R14K - 0.4                        # r14m clock (s6 cut at 56.93 lies between them)

# ---------------- 0. stems proof ----------------
sum_m = ST["scene"] + ST["music"] + ST["voice"]
yfull = chain(sum_m, 0, N, T6M, T7M)
d = np.abs(yfull - R).max(1) * 2 ** 23
blk = 4800; nb = len(d) // blk; mx = d[:nb * blk].reshape(nb, blk).max(1)
bad = [[round(k * 0.1, 1), int(v)] for k, v in enumerate(mx) if v > 8]
log["stems_proof_r14m"] = dict(method="chain(r14m stems) vs reel-r14m.wav, whole reel, 24-bit LSB, 0.1 s blocks",
                               max_lsb_blocks_le_8=int(max(v for v in mx if v <= 8)), n_blocks_over_8=len(bad),
                               blocks_over_8=bad[:60], max_lsb_overall=int(d.max()))
del yfull

sc, mu, vo = ST["scene"].copy(), ST["music"].copy(), ST["voice"].copy()

# ---------------- 1. edits (r14m clock) ----------------
# V9
a1 = i_(2693 / 30); a0 = a1 - i_(0.02)
vo[a0:a1] *= np.linspace(1, 0, a1 - a0)[:, None]
vo[a1:i_(2732 / 30)] = 0
log["V9"] = dict(muted_s=[round(2693 / 30, 4), round(2732 / 30, 4)], voice_db_before_mute=round(dbv(ST["voice"][i_(89.6):a0]), 1))
# T9
tone = rd("video/r14n/parts/n9/disconnect-tone.wav")
ta = i_(2690 / 30)
sc[ta:ta + len(tone)] += tone
log["T9"] = dict(at_s=round(2690 / 30, 4), len_s=round(len(tone) / SR, 3), rms_on_db=round(dbv(tone[np.abs(tone).max(1) > 1e-3]), 1),
                 gain_db=0.0)
# D9
dip = -4.0 * rc((t - 89.75) / 0.8)
m9 = (t >= 89.75) & (t < 91.3)
sc[m9] *= 10 ** (dip[m9, None] / 20)
log["D9"] = "scene stem eased -4 dB over 89.75-90.55 (r14m), held to the cut at 91.067"
# P8
pa, pb = 73.75, 75.45
gv = 5.0 * np.minimum(rc((t - (pa - 0.15)) / 0.15), rc(((pb + 0.15) - t) / 0.15))
mP = (t > pa - 0.2) & (t < pb + 0.2)
old_boys = vo[i_(pa):i_(pb)].copy()
vo[mP] *= 10 ** (gv[mP, None] / 20)
gm = -4.0 * np.minimum(rc((t - (pa - 0.25)) / 0.2), rc(((pb + 0.2) - t) / 0.2))
mQ = (t > pa - 0.3) & (t < pb + 0.3)
mu[mQ] *= 10 ** (gm[mQ, None] / 20)
def band_margin(v, m, t0, t1):
    vb_ = sosfilt(BAND, v[i_(t0) - SR:i_(t1)], axis=0)[SR:]; mb_ = sosfilt(BAND, m[i_(t0) - SR:i_(t1)], axis=0)[SR:]
    h = 4800; n = len(vb_) // h
    vd = np.array([dbv(vb_[j * h:(j + 1) * h]) for j in range(n)]); md = np.array([dbv(mb_[j * h:(j + 1) * h]) for j in range(n)])
    k = vd > vd.max() - 15
    return dict(median=round(float(np.median(vd[k] - md[k])), 1), min=round(float((vd[k] - md[k]).min()), 1), windows=int(k.sum()))
log["P8"] = dict(span_s=[pa, pb], voice_gain_db=5.0, score_dip_db=-4.0,
                 boys_db_before_after=[round(dbv(old_boys), 1), round(dbv(vo[i_(pa):i_(pb)]), 1)],
                 band_margin_over_score_before=band_margin(ST["voice"], ST["music"], pa, pb),
                 band_margin_over_score_after=band_margin(vo, mu, pa, pb),
                 band_margin_over_scene_before=band_margin(ST["voice"], ST["scene"], pa, pb),
                 band_margin_over_scene_after=band_margin(vo, sc, pa, pb))

# A3: scene 10 arc
vb = sosfilt(BAND, vo, axis=0)
H10 = 480
nE = len(vb) // H10
venv = 20 * np.log10(np.sqrt(np.mean(vb[:nE * H10].reshape(nE, H10, -1) ** 2, axis=(1, 2))) + 1e-12)
frt = np.arange(nE) * H10 / SR
def duck_curve(t0, t1, depth, pre=0.12, post=0.15, ramp=0.2, merge=0.5, thr=-45):
    act = (venv > thr) & (frt >= t0) & (frt < t1)
    regs = []
    for k in np.nonzero(act)[0]:
        s0 = frt[k] - pre; s1 = frt[k] + H10 / SR + post
        if regs and s0 - regs[-1][1] < merge: regs[-1][1] = s1
        else: regs.append([s0, s1])
    c = np.zeros(N)
    for s0, s1 in regs:
        b0, b1 = i_(s0 - ramp), i_(s1 + ramp); tt = t[b0:b1]
        w = np.minimum(rc((tt - (s0 - ramp)) / ramp), rc(((s1 + ramp) - tt) / ramp))
        c[b0:b1] = np.minimum(c[b0:b1], -depth * w)
    return c, [[round(x, 2), round(y, 2)] for x, y in regs]
def margins(music, t0, t1, rel=15):
    mb = sosfilt(BAND, music[i_(t0) - SR:i_(t1)], axis=0)[SR:]; v = vb[i_(t0):i_(t1)]
    h = 4800; n = len(v) // h
    vd = np.array([dbv(v[j * h:(j + 1) * h]) for j in range(n)]); md = np.array([dbv(mb[j * h:(j + 1) * h]) for j in range(n)])
    k = vd > vd.max() - rel; m_ = vd[k] - md[k]
    return dict(median=round(float(np.median(m_)), 1), p10=round(float(np.percentile(m_, 10)), 1), min=round(float(m_.min()), 1), windows=int(k.sum()))
LINES = {"(laughs) Mera Beta? Woh toh itna sa hai.": (114.55, 118.75),
         "Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya.": (119.15, 123.7),
         "Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi.": (129.15, 133.15)}
SOB = (125.8, 127.9)
log["margins_before"] = {k: margins(mu, *v) for k, v in LINES.items()}
log["margins_before"]["sob (wordless)"] = margins(mu, *SOB)

src = rd("sound/score/src/bansuri-bhairav-alap-E.wav").mean(1)
mm = ST["music"].mean(1)
def lag_of(stem_mono, t0, t1, off_s, search=300):
    a, b = i_(t0), i_(t1); x = stem_mono[a:b]; k0 = i_(off_s)
    best = max(range(k0 - search, k0 + search + 1), key=lambda k: float(np.dot(src[a + k:b + k], x)))
    s = src[a + best:b + best]
    return best, float(np.dot(s, x) / np.dot(s, s))
KB, _ = lag_of(mm, 128.3, 128.7, -104.1333)
X = np.where(t < 114.9, 0.0, 10.0 * rc((t - 114.9) / (123.6 - 114.9)))
X = np.where(t > 125.6, 10.0 * (1 - rc((t - 125.6) / 1.0)), X)
WA = (114.0, 129.1)
sA = slice(i_(WA[0]), i_(WA[1]))
lay = np.zeros(N)
L0, L1 = 123.55, 128.4
lay[i_(L0):i_(L1)] = src[i_(L0) + KB:i_(L1) + KB]
gl = np.zeros(N)
seg = (t >= L0) & (t < L1)
tt = t[seg]
amp = rc((tt - L0) / 0.75)                                                     # in, 123.55-124.3
amp *= 10 ** ((-10.0 * rc((tt - 125.35) / 0.85)) / 20)                         # ease 10 dB down for the sob
amp *= 1 - rc((tt - 127.7) / 0.7)                                              # hand over to A2 by 128.4
gl[seg] = amp
lay *= gl
base = mu.copy()
for dW in np.arange(0, 20.5, 0.5):
    dc, regs = duck_curve(114.5, 123.8, dW)
    trial = base.copy()
    gD = np.maximum(X + dc, 0.0)                                              # the drone never dips below r14m
    trial[sA] = base[sA] * 10 ** (gD[sA] / 20)[:, None] + (lay * 10 ** (dc / 20))[sA, None]
    mg = {k: margins(trial, *LINES[k]) for k in list(LINES)[:2]}
    if all(v["median"] >= 28.5 and v["p10"] >= 24.0 for v in mg.values()):
        break
for dS in np.arange(0, 20.5, 0.5):
    ds, regsS = duck_curve(125.8, 127.9, dS, thr=-42, merge=0.3)
    trial2 = trial.copy()
    trial2[sA] = base[sA] * 10 ** (gD[sA] / 20)[:, None] + (lay * 10 ** ((dc + ds) / 20))[sA, None]
    if margins(trial2, *SOB)["median"] >= 14.0:
        break
mu = trial2
log["A3"] = dict(drone_rise="0 dB 114.9 > +10 dB 123.6 (raised cosine), held to 125.6, back to 0 by 126.6; gain = max(rise - word duck, 0)",
                 word_duck_db=float(dW), word_duck_regions=regs,
                 bloom=f"score P4 at the scene-10 entry offset (src = reel + {KB / SR:.4f} s), in 123.55-124.3, full to 125.35, "
                       "-10 dB by 126.2 for the sob, handed over to A2 (coherent, same samples) by 128.4",
                 sob_duck_db=float(dS), sob_duck_regions=regsS,
                 stem_db_old_new_0p5s=dict((f"{x:.1f}", [round(dbv(base[i_(x):i_(x + 0.5)]), 1), round(dbv(mu[i_(x):i_(x + 0.5)]), 1)])
                                           for x in np.arange(108.0, 134.6, 0.5)))
log["margins_after"] = {k: margins(mu, *v) for k, v in LINES.items()}
log["margins_after"]["sob (wordless)"] = margins(mu, *SOB)
log["margins_after"]["Mummy... pehchaana nahi? (A1, unchanged)"] = margins(mu, 109.45, 114.05)

# ---------------- 2. cuts (latest first) ----------------
CUTS = [(3063 * F, 3084 * F, i_(0.045)), (2732 * F, 2875 * F, i_(0.100)), (1547 * F, 1595 * F, i_(0.060))]
def cut1(x, CA, CB, XF):
    th = np.linspace(0, np.pi / 2, XF)[:, None]
    head = x[:CA + XF // 2].copy(); tail = x[CB - XF // 2:]
    head[-XF:] = head[-XF:] * np.cos(th) + tail[:XF] * np.sin(th)
    return np.concatenate([head, tail[XF:]])
def cut(x):
    for CA, CB, XF in CUTS: x = cut1(x, CA, CB, XF)
    return x
def to_new(s):
    return s - sum(CB - CA for CA, CB, _ in CUTS if CB <= s)
Rc = cut(R)
OLD = {k: cut(v) for k, v in ST.items()}
NEW = dict(scene=cut(sc), voice=cut(vo), music=cut(mu))
Nn = len(Rc); tn = np.arange(Nn) / SR

# ---------------- 3. E2 re-laid on the new clock ----------------
mk = rd("sound/r14/stems-r14k-music.wav")
mkm = mk.mean(1)
pre = i_(51.8)
assert np.array_equal(mk[:pre], ST["music"][:pre]), "r14m music before E2 differs from r14k"
def lag_k(stem_mono, t0, t1, off_s, search=200):
    a, b = i_(t0), i_(t1); x = stem_mono[a:b]; k0 = i_(off_s)
    best = max(range(k0 - search, k0 + search + 1), key=lambda k: float(np.dot(src[a + k:b + k], x)))
    s = src[a + best:b + best]
    return best, float(np.dot(s, x) / np.dot(s, s))
K2, G2 = lag_k(mkm, 52.25, 52.40, 34.68)
U = mk[:i_(54.0)].copy()
a = i_(52.25); xf = i_(0.04); u = np.linspace(0, 1, xf)[:, None]
sp = G2 * src[a + K2:i_(54.0) + K2]
U2 = U.copy(); U2[a:] = sp[:, None]
U2[a:a + xf] = U[a:a + xf] * np.cos(u * np.pi / 2) + sp[:xf, None] * np.sin(u * np.pi / 2)
W5m = (50.3, 53.0)
s5 = slice(i_(W5m[0]), i_(W5m[1]))
te = tn[s5]
e2 = np.where(te < 50.6, 0.0, -40 * rc((te - 50.6) / 2.15))
e2 = np.where(te > 52.75, -40 - 50 * rc((te - 52.75) / 0.1), e2)
g2 = 10 ** (e2 / 20); g2[te >= 52.85] = 0
edge_eq = bool(np.array_equal(NEW["music"][i_(50.3):i_(50.6)], U2[i_(50.3):i_(50.6)]))
tail_after = float(np.abs(NEW["music"][i_(52.85):i_(53.0)]).max())
NEW["music"][s5] = U2[s5] * g2[:, None]
log["E2_relaid"] = dict(src_offset_samples=K2, src_gain_db=round(20 * np.log10(G2), 2),
                        ramp="0 dB 50.6 > -40 dB 52.75 (2.15 s raised cosine in dB) > gone 52.85 (r14n clock)",
                        note="score not cut at scene 5: it plays on across the picture/scene-stem cut at 51.567",
                        cut_music_equals_U_before_glide=edge_eq, cut_music_max_after_52_85=tail_after,
                        stem_db_at=dict((f"{x:.2f}", round(dbv(NEW["music"][i_(x):i_(x) + 4800]), 1))
                                        for x in (50.3, 50.6, 51.0, 51.5, 52.0, 52.4, 52.7, 52.8, 52.9)))

# ---------------- 4. the mix ----------------
T6N, T7N = T6M - (1595 - 1547) / 30, T7M - (1595 - 1547) / 30
def nt(x): return to_new(i_(x)) / SR
WINS = [(50.3, 53.3), (nt(73.4), nt(75.9)), (nt(89.5), nt(2732 / 30) + 0.6), (to_new(3063 * F) / SR - 0.5, to_new(3063 * F) / SR + 0.8),
        (nt(WA[0]), nt(WA[1]))]
sum_old = OLD["scene"] + OLD["music"] + OLD["voice"]
sum_new = NEW["scene"] + NEW["music"] + NEW["voice"]
out = Rc.copy()
fx = i_(0.02)
proof = {}
for w0, w1 in WINS:
    a0, a1 = max(0, i_(w0) - i_(6.0)), min(Nn, i_(w1) + i_(1.0))
    yn = chain(sum_new, a0, a1, T6N, T7N); yo = chain(sum_old, a0, a1, T6N, T7N)
    s0, s1 = i_(w0) - a0, i_(w1) - a0
    errw = np.abs(yo[s0:s1] - Rc[a0 + s0:a0 + s1]).max(1) * 2 ** 23
    edge = [float(np.abs(yn[s0:s0 + fx] - Rc[a0 + s0:a0 + s0 + fx]).max() * 2 ** 23),
            float(np.abs(yn[s1 - fx:s1] - Rc[a0 + s1 - fx:a0 + s1]).max() * 2 ** 23)]
    proof[f"{w0:.3f}-{w1:.3f}"] = dict(chain_old_stems_vs_cut_r14m_max_lsb=round(float(errw.max()), 1),
                                       chain_old_stems_vs_cut_r14m_p99_lsb=round(float(np.percentile(errw, 99)), 1),
                                       new_vs_cut_r14m_at_blend_edges_lsb=[round(e, 1) for e in edge])
    y = yn[s0:s1]; n = s1 - s0
    bl = np.ones(n); bl[:fx] = np.linspace(0, 1, fx); bl[-fx:] = np.linspace(1, 0, fx)
    out[a0 + s0:a0 + s1] = Rc[a0 + s0:a0 + s1] * (1 - bl[:, None]) + y * bl[:, None]
log["windows_r14n_s"] = [[round(a, 3), round(b, 3)] for a, b in WINS]
log["window_proof"] = proof
sf.write(O / "reel-r14n.wav", out, SR, subtype="PCM_24")
for k, x in NEW.items():
    sf.write(O / f"stems-r14n-{k}.wav", x.astype(np.float32), SR, subtype="FLOAT")

# ---------------- 5. proofs ----------------
A = sf.read(M / "reel-r14m.wav", dtype="int32")[0].astype(np.int64)
B = sf.read(O / "reel-r14n.wav", dtype="int32")[0].astype(np.int64)
keep = np.ones(len(A), bool)                                  # r14m samples that survive the cuts outside the joins
for CA, CB, XF in CUTS:
    keep[CA - XF // 2:CB + XF // 2] = False
idx_old = np.nonzero(keep)[0]
idx_new = np.array([to_new(s) for s in (idx_old[0], idx_old[-1])])
mapn = idx_old.copy()
for CA, CB, XF in CUTS:
    mapn[idx_old >= CB] -= (CB - CA)
mask = np.ones(len(B), bool)
for w0, w1 in WINS:
    mask[i_(w0):i_(w1)] = False
sel = mask[mapn]
diff_out = int(np.abs(A[idx_old[sel]] - B[mapn[sel]]).max())
log["pcm_proof"] = dict(max_abs_diff_int24_r14n_vs_r14m_outside_windows_and_joins=diff_out,
                        samples_compared=int(sel.sum()), length_s=round(len(B) / SR, 4), length_frames=len(B) / F,
                        joins_r14n_s=[round(to_new(CA) / SR, 4) for CA, CB, XF in CUTS])
# click scan: 5 ms energy above 4 kHz vs local median, out vs cut r14m, inside the windows
HP = butter(4, 4000, "high", fs=SR, output="sos")
clicks = {}
for w0, w1 in WINS:
    a, b = i_(w0) - 4800, i_(w1) + 4800
    def spikes(x):
        h = sosfilt(HP, x[a:b].mean(1)); n = len(h) // 240
        e = 10 * np.log10(np.mean(h[:n * 240].reshape(n, 240) ** 2, 1) + 1e-20)
        med = np.array([np.median(e[max(0, j - 40):j + 40]) for j in range(n)])
        return {round((a + j * 240) / SR, 3) for j in np.nonzero(e - med > 15)[0]}
    clicks[f"{w0:.2f}-{w1:.2f}"] = sorted(spikes(out) - spikes(Rc))
log["new_hf_spikes_vs_cut_r14m"] = clicks
def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    return float(tl.split("I:")[1].split("LUFS")[0]), float(tl.split("Peak:")[1].split("dBFS")[0])
log["lufs_wav"], log["true_peak_wav"] = lufs(O / "reel-r14n.wav")
# next round's base: the chain on the r14n stems vs the r14n mix
yf = chain(sum_new, 0, Nn, T6N, T7N)
d = np.abs(yf - out).max(1) * 2 ** 23
nb = len(d) // blk; mx = d[:nb * blk].reshape(nb, blk).max(1)
badn = [[round(k * 0.1, 1), int(v)] for k, v in enumerate(mx) if v > 8]
log["stems_proof_r14n"] = dict(method="chain(r14n stems) vs reel-r14n.wav, whole reel", n_blocks_over_8=len(badn), blocks_over_8=badn[:60])
json.dump(log, open(O / "reel-r14n.json", "w"), indent=1)
print(json.dumps({k: v for k, v in log.items() if k not in ("A3",)}, indent=1))
print(json.dumps(log["A3"], indent=1)[:4000])
