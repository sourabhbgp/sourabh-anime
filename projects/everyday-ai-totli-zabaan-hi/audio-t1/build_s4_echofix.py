#!/usr/bin/env python3
"""[T1 copy of audio-s4-old/build_s4_old.py with the 1:19 echo fix; writes only into audio-t1/] Old Scene 4 (FINAL3 45.67 to 93.33), polished, after Scenes 1+2 P5-A (which end at film 42.1). 2026-11-09.
Everything is FINAL3's own audio except three changes, each added as a difference through the exact old chain:
 1. Start: a 0.7333 s (22 frame) pre-roll, so that Scene 2's last wide dissolving to night plus the old night wide S01 make a
    3.0 s time-pass ending where MED begins (FINAL3 47.937). In This Moment runs on sample for sample from P5-A (track 0:43.2 at
    film 42.1), so in the old opening its decode is moved from track 35.66 to 43.93 under FINAL3's own music gain (recovered per
    20 ms by least squares from the S4S5v9 music stem, which is In This Moment * cos + Wounded * sin, ridden).
 2. Peak: the old peak-test-A is replaced by media/voice/s4/v3-fix2/peak-slower.wav. 1.1333 s (34 frames) is inserted at ONE point,
    the dead silence between her cry and the stutter (old peak file 3.50 s): the bed (room, music, everything but the peak) replays
    its last 1.1333 s there (80 ms equal-power splice), so after it everything is the old audio 1.1333 s later. The new take is
    placed 11.7 ms early so its word "Be" lands exactly 1.1333 s after the old word.
 3. End: the smile breath (b8, smile-breath-6) is removed; a soft exhausted breath out (mummy-breath-4-lieback-K1, 2 dB under b8)
    takes its place. The music shape and the Scene 5 handover are FINAL3's.
Method as media/voice/s4/v3-fix2/preview.py: the S4S5v9 pre-limiter stem, voice placed through a Wiener filter H fitted dry ->
voices stem, the bus limiter (-2.4 dBFS 4x) and final chain (+3.6 dB, limiter 0.75 4x); new film = FINAL3 + (rebuilt new - rebuilt old).
Out (this folder): scene4-mix.wav, joined-S1S2S4.wav, timing.json, final3-scene4.wav (reference), listen.html.
Run: .venv-parler/bin/python -I audio-s4-old/build_s4_old.py"""
import json, os, subprocess, tempfile
import numpy as np, soundfile as sf, librosa
from scipy.signal import fftconvolve, correlate
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(HERE)   # HERE = audio-t1
ST = f"{P}/audio-s4-s5/stems-S4S5v9"; OFF = 44.6333          # FINAL3 time = stem time + OFF (peak region, after the S01 and S11 trims)
S4A, S4B = 45.67, 93.33                                       # FINAL3 Scene 4
PRE = 22 / 30; L = 34 / 30; MED0 = 47.937                     # pre-roll, insertion, MED start in FINAL3
U0 = S4A - PRE                                                # FINAL3 = u + U0 before the insertion
rd = lambda f: sf.read(f, dtype="float64", always_2d=True)[0]
pre = rd(f"{ST}/pre-limiter.wav"); vs = rd(f"{ST}/voices.wav"); mus = rd(f"{ST}/music.wav"); F = rd(f"{P}/render/film-FINAL3.wav")
L48 = lambda f: librosa.resample(sf.read(f)[0] if sf.read(f)[0].ndim == 1 else sf.read(f)[0].mean(1), orig_sr=sf.info(f).samplerate, target_sr=SR)
old = L48(f"{P}/media/voice/s4/word-v2/peak-test-A.wav"); new = L48(f"{P}/media/voice/s4/v3-fix2/peak-slower.wav")
a = int(33.95 * SR); c = fftconvolve(vs[a:a + len(old) + SR // 10].mean(1), old[::-1], mode="valid"); S0 = a + int(np.argmax(c))
nfft = 1 << 15; LT = 4096; pad = SR // 2
def wiener(x, y):
    Sxx = np.zeros(nfft // 2 + 1); Sxy = np.zeros(nfft // 2 + 1, complex); w = np.hanning(nfft)
    for i in range(0, len(x) - nfft, nfft // 8):
        X = np.fft.rfft(x[i:i + nfft] * w); Y = np.fft.rfft(y[i:i + nfft] * w); Sxx += abs(X) ** 2; Sxy += np.conj(X) * Y
    h = np.fft.irfft(Sxy / (Sxx + 1e-4 * Sxx.mean()), nfft); return np.r_[h[-256:], h[:LT - 256]]
x = np.r_[np.zeros(pad), old, np.zeros(pad)]; H = [wiener(x, vs[S0 - pad:S0 - pad + len(x), ch]) for ch in range(2)]
def placeH(dry, at, n, gain=1.0):
    z = np.zeros((n, 2)); d = np.r_[np.zeros(pad), dry * gain, np.zeros(pad)]; i = at - pad
    for ch in range(2):
        yv = fftconvolve(d, H[ch])[256:256 + len(d)]; a_, b_ = max(i, 0), min(i + len(d), n); z[a_:b_, ch] += yv[a_ - i:b_ - i]
    return z
def ff(sig, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.pad(sig, ((0, SR // 10), (0, 0))), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        o, _ = sf.read(f"{d}/o.wav", dtype="float64")
    return o[:len(sig)]
BUS = f"aresample={SR*4},alimiter=limit={10**(-2.4/20):.4f}:attack=1:release=150:asc=1:level=0,aresample={SR}"
FIN = f"volume=3.6dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample={SR}"
W0, W1 = int(20 * SR), int(50 * SR)
chain = lambda p: ff(ff(p[W0:W1 + int(L * SR) + SR], BUS), FIN)
rb_old = chain(pre)
k0 = int(86.9 * SR); seg = F[k0:k0 + 4 * SR, 0]; f0 = int((20 + OFF) * SR)
ref = rb_old[k0 - f0 - SR:k0 - f0 + 5 * SR, 0]; lag = int(np.argmax(fftconvolve(ref, seg[::-1], mode="valid"))) - SR
rb_old = rb_old[max(lag, 0):]
res = {}
for a_, b_ in [(76, 79), (79, 87), (87, 92)]:
    d_ = rb_old[int((a_ - 20 - OFF) * SR):int((b_ - 20 - OFF) * SR)] - F[int(a_ * SR):int(b_ * SR)]
    res[f"rebuilt_old_vs_FINAL3_{a_}_{b_}_dB"] = round(float(20 * np.log10(np.sqrt((d_ ** 2).mean()))), 1)

# ---- the new pre-limiter: old peak and smile breath out, bed replays 1.1333 s at X, new peak and breath in
Vold = placeH(old, S0, len(pre))
b8 = rd(f"{ST}/layer-b8.wav"); b8_at = int((94.55 - 49.9 - 0.1) * SR); B8 = np.zeros_like(pre); B8[b8_at:b8_at + len(b8)] = b8[:len(pre) - b8_at]
# ECHO FIX (T1): the old peak is taken out with the exact voices stem over its window, not with the H-filter copy. The H copy left a
# residual of the old cry (the v9 voice-cap limiter is not linear), and the 1.1333 s bed replay played that residual again
# after the cry: the "small echo" at J2 1:19. Window: stem 33.90 (after the b6 inhale, which ends by 33.8) to 42.60 (old peak tail).
mk_ = np.zeros(len(pre)); a_, b_ = int(33.90 * SR), int(42.60 * SR); r_ = int(0.02 * SR); mk_[a_:b_] = 1
mk_[a_ - r_:a_] = np.linspace(0, 1, r_); mk_[b_:b_ + r_] = np.linspace(1, 0, r_)
base = pre - vs * mk_[:, None] - B8
X = S0 + int(3.50 * SR); NL = int(round(L * SR)); XF = int(0.08 * SR); h = XF // 2
th = (np.arange(XF) + 0.5) / XF * np.pi / 2
# ECHO FIX (T1), part 2: the bed is no longer replayed (a 1.13 s music repeat right after her cry, J2 79.3 to 80.4, matched the
# earlier 1.13 s at 0.57 correlation: the heard echo). Instead the bed (music + room, voices out) of old peak file 1.0 to 8.0 s
# (7.0 s) is time-stretched to 8.133 s with rubberband (pitch kept), 60 ms equal-power joins at both ends.
ws, we = S0 + int(1.0 * SR), S0 + int(8.0 * SR)
with tempfile.TemporaryDirectory() as d_:
    sf.write(f"{d_}/i.wav", base[ws - SR // 2:we + SR // 2].astype(np.float32), SR, subtype="FLOAT")
    ratio = ((we - ws) + NL) / (we - ws)
    subprocess.run(["rubberband", "-q", "-3", "-t", f"{ratio:.6f}", f"{d_}/i.wav", f"{d_}/o.wav"], check=True)
    stv, _ = sf.read(f"{d_}/o.wav", dtype="float64", always_2d=True)
pre_s = int(round(SR // 2 * ratio)); stv = stv[pre_s:pre_s + (we - ws) + NL]
bn = np.concatenate([base[:ws], stv, base[we:]])
xj = int(0.06 * SR); tj = (np.arange(xj) + 0.5) / xj * np.pi / 2
bn[ws:ws + xj] = base[ws:ws + xj] * np.cos(tj)[:, None] + stv[:xj] * np.sin(tj)[:, None]
e0 = ws + len(stv) - xj
bn[e0:e0 + xj] = stv[-xj:] * np.cos(tj)[:, None] + base[we - xj:we] * np.sin(tj)[:, None]
WORD_OLD, WORD_NEW = 4.585, 5.73
at_new = S0 + NL + int(round((WORD_OLD - WORD_NEW) * SR))      # word lands old word + 1.1333 s
pn = bn + placeH(new, at_new, len(bn))
br = L48(f"{P}/media/voice/s3/picks/mummy-breath-4-lieback-K1.wav")
def kmax(z):
    from scipy import signal
    B1 = ([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]); B2 = ([1, -2, 1], [1, -1.99004745483398, 0.99007225036621])
    p = (signal.lfilter(*B2, signal.lfilter(*B1, z, axis=0), axis=0) ** 2).sum(1); w = int(0.4 * SR)
    return -0.691 + 10 * np.log10(np.convolve(p, np.ones(w) / w, "valid").max() + 1e-30)
b8_t = int((94.55 - 49.9) * SR) + NL                             # b8's own time, after the insertion
trial = placeH(br, b8_t, len(bn)); gbr = 10 ** ((kmax(b8) - 2.0 - kmax(trial[b8_t - SR // 10:b8_t + 3 * SR])) / 20)
pn = pn + trial * gbr
rb_new = chain(pn)[max(lag, 0):]

# ---- differences on the stem timeline, mapped to the new Scene 4 timeline
n_old = len(rb_old)
Xs = (X - W0) / SR                                              # in chain-window seconds
def D_before(i): return rb_new[i] - rb_old[i]                   # i: window samples, before X
END_DIFF = int((48.3 - 20) * SR)                                # diffs faded to zero by stem 48.3 (FINAL3 92.93), before the N5-01 dip trim
U_END = S4B - U0 + L; NU = int(round(U_END * SR)); out = np.zeros((NU, 2))
u = np.arange(NU) / SR
# segment B and C from FINAL3 + diff
xu = (X / SR + OFF) - U0                                        # insertion point in new u
iX = int(round(xu * SR))
iPre = int(round(PRE * SR))
fB = np.arange(iPre, iX + h) + int(round(U0 * SR))              # FINAL3 samples for u in [PRE, xu+h)
out[iPre:iX + h] = F[fB]
fC = np.arange(iX - h, NU) + int(round((U0 - L) * SR))
outC = F[fC].copy()
# add diffs: window index for FINAL3 sample f (pre-insertion) = f - f0 ; post-insertion new window index = f' - f0 + NL
def add_diff(dst, fidx, shift):
    w = fidx - f0; ok = (w >= 0) & (w < n_old) & (w + shift < len(rb_new)) & (w < END_DIFF)
    dd = np.zeros((len(fidx), 2)); dd[ok] = rb_new[w[ok] + shift] - rb_old[w[ok]]
    fade = np.clip((END_DIFF - w) / (0.3 * SR), 0, 1)[:, None]; dst += dd * fade
tmpB = out[iPre:iX + h]; add_diff(tmpB, fB, 0); out[iPre:iX + h] = tmpB
add_diff(outC, fC, NL)
seg_lo = out[iX - h:iX + h].copy(); seg_hi = outC[:XF]
out[iX - h:iX + h] = seg_lo * np.cos(th)[:, None] + seg_hi * np.sin(th)[:, None]
out[iX + h:] = outC[XF:]

# ---- change 1: In This Moment moved from track 35.66 to 43.93 in the old opening (stem 0 to 9.6), FINAL3's own gain
def dec(path, ss, dur):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", path, "-vn", "-ac", "2", "-ar", str(SR), "-c:a", "pcm_f32le", f"{d}/m.wav"], check=True)
        return sf.read(f"{d}/m.wav", dtype="float64", always_2d=True)[0]
def width(st, w): m = (st[:, 0] + st[:, 1]) / 2; s = (st[:, 0] - st[:, 1]) / 2 * w; return np.stack([m + s, m - s], 1)
ITMF = f"{P}/media/music/candidates/in-this-moment.mp3"
if not os.path.exists(ITMF): ITMF = f"{P}/music/previous/in-this-moment.mp3"
NS = int(10.0 * SR)
Iold = width(dec(ITMF, 35.66 - 0.5, 11.0), 0.7)
cc = correlate(Iold[:int(3 * SR), 0], mus[:int(1.0 * SR), 0], "valid", "fft"); o_ = int(np.argmax(np.abs(cc)))  # alignment of the v9 decode
Iold = Iold[o_:o_ + NS]
Wd = width(dec(f"{P}/music/v4/tracks/km-wounded.mp3", 54.0, 10.0), 0.7); Wk = np.zeros((NS, 2)); i51 = int(1.1 * SR); Wk[i51:] = Wd[:NS - i51]   # F2 51.0 = stem 1.1
uu = np.clip((np.arange(NS) / SR - 1.1) / 3.0, 0, 1) * np.pi / 2; cI = np.cos(uu)[:, None]; sW = np.sin(uu)[:, None]
blk = SR // 50; aI = np.zeros(NS)
for i in range(0, NS - blk, blk):
    A_ = np.stack([(Iold[i:i + blk] * cI[i:i + blk]).ravel(), (Wk[i:i + blk] * sW[i:i + blk]).ravel()], 1); y_ = mus[i:i + blk].ravel()
    if np.abs(A_[:, 0]).max() < 1e-7: continue
    cols = [0] if np.abs(A_[:, 1]).max() < 1e-7 else [0, 1]
    sol = np.linalg.lstsq(A_[:, cols], y_, rcond=None)[0]; aI[i:i + blk] = sol[0]
aI = np.convolve(aI, np.hanning(9) / np.hanning(9).sum(), "same")
fit_res = mus[:NS] - (aI[:, None] * cI * Iold)                  # music minus the fitted In This Moment part
res["itm_fit_residual_dB_0_1s"] = round(float(20 * np.log10(np.sqrt((fit_res[:SR] ** 2).mean()) / np.sqrt((mus[:SR] ** 2).mean()))), 1)
P5W = f"{P}/audio-s1-test/mix-S1S2-P5-A-inthismoment.wav"; p5 = rd(P5W)
Iall = width(dec(f"{P}/music/previous/in-this-moment.mp3", 17.1, 26.1 + PRE + 10.5), 0.7)    # P5-A's own decode
j0 = int(round((26.1 + PRE) * SR)); Inew = Iall[j0:j0 + NS]
dI = (aI[:, None] * cI * (Inew - Iold)) * 10 ** (3.6 / 20)       # after the final makeup; the limiters are idle here
# stem -> FINAL3 in the opening: stem s < 0.80: FINAL3 45.67 + s; trim S01 (stem 0.80 to 1.30, 80 ms crossfade); after: 45.17 + s
cut0, cut1 = int(0.80 * SR), int(1.30 * SR); xf = int(0.08 * SR); hh = xf // 2; tq = (np.arange(xf) + 0.5) / xf * np.pi / 2
dIc = np.concatenate([dI[:cut0 + hh], dI[cut1 + hh:]]); dIc[cut0 - hh:cut0 + hh] = dI[cut0 - hh:cut0 + hh] * np.cos(tq)[:, None] + dI[cut1 - hh:cut1 + hh] * np.sin(tq)[:, None]
out[iPre:iPre + len(dIc)] += dIc[:NU - iPre]

# ---- the pre-roll (0 to 0.7333): In This Moment runs on from P5-A at FINAL3's opening gain, room fades in; joined by a 12 ms crossfade
pr = Iall[int(round(26.1 * SR)) - SR // 2:j0 + SR // 10] * aI[0] * 10 ** (3.6 / 20)                     # 0.5 s before film 42.1 + the pre-roll
# P5-A's output lags its own decode by its limiter delay: measure it on P5-A's last 0.4 s (music only, bed faded)
seg5 = Iall[int(round(25.6 * SR)):int(round(26.1 * SR)) + 2000, 0]
cc5 = correlate(p5[-int(0.4 * SR):, 0], seg5, "valid", "fft")
lag5 = 96                                                     # P5-A was rendered through the bus without lag removal: the chain delays by 96 samples (impulse test), residual check -15.5 dB at 96
al = Iall[int(round(26.1 * SR)) - lag5 - int(0.1 * SR):int(round(26.1 * SR)) - lag5]          # what P5-A's last 0.1 s plays
gp5 = float((p5[-int(0.1 * SR):] * al).sum() / (al * al).sum())
res["p5_lag_samples"] = lag5
roomv = rd(f"{ST}/room.wav")[:iPre] * 10 ** (3.6 / 20)          # the old room's own first 0.73 s, faded in
fade_in = (np.sin(np.linspace(0, np.pi / 2, iPre)) ** 2)[:, None]
g_end = gp5 / (aI[0] * 10 ** (3.6 / 20) + 1e-12); g_ramp = np.linspace(g_end, 1.0, iPre)[:, None]   # P5-A's end level to FINAL3's
mpre = pr[SR // 2 - lag5:SR // 2 - lag5 + iPre] * g_ramp
XB = int(0.03 * SR); tb = np.sin(np.linspace(0, np.pi / 2, XB))[:, None]
mext = pr[SR // 2 - lag5 + iPre:SR // 2 - lag5 + iPre + XB] if len(pr) >= SR // 2 - lag5 + iPre + XB else None
out[:iPre] = mpre + roomv * fade_in
rext = rd(f"{ST}/room.wav")[iPre:iPre + XB] * 10 ** (3.6 / 20)
out[iPre:iPre + XB] = out[iPre:iPre + XB] * tb + (mext + rext) * tb[::-1]      # 30 ms: the lagged run-on hands over to FINAL3's own stream
# smooth the start of segment B onto the pre-roll (they meet at FINAL3 45.67, where FINAL3's room begins)
XJ = int(0.012 * SR); cwj = np.sin(np.linspace(0, np.pi / 2, XJ))[:, None]
p5j = p5.copy(); tail_prev = (pr[SR // 2 - lag5 - XJ:SR // 2 - lag5] * g_end)
p5j[-XJ:] = p5j[-XJ:] * np.cos(np.linspace(0, np.pi / 2, XJ))[:, None] + tail_prev * cwj
sf.write(f"{HERE}/s4-echofix.wav", out, SR, subtype="PCM_24")
J = np.concatenate([p5j, out]); sf.write(f"{HERE}/j2-echofix-joined.wav", J, SR, subtype="PCM_24")

# ---- report and timing
import pyloudnorm as pyln
mt = pyln.Meter(SR)
def tp(z): from scipy.signal import resample_poly; return round(float(20 * np.log10(np.abs(resample_poly(z, 4, 1, axis=0)).max())), 2)
dj = np.abs(np.diff(J[len(p5j) - 2000:len(p5j) + 2000], axis=0)).max(1)
res.update(scene4_len_s=round(NU / SR, 4), I_lufs=round(mt.integrated_loudness(out), 1), final3_s4_I=round(mt.integrated_loudness(F[int(S4A * SR):int(S4B * SR)]), 1),
           true_peak_dbtp=tp(out), joined_I=round(mt.integrated_loudness(J), 1), joined_len_s=round(len(J) / SR, 3),
           join_max_step=round(float(dj[1990:2010].max()), 4), join_p999=round(float(np.percentile(dj, 99.9)), 4),
           unchanged_check_dB=round(float(20 * np.log10(np.sqrt(((out[int(12 * SR):int(20 * SR)] - F[int((12 + U0) * SR):int((20 + U0) * SR)]) ** 2).mean()) + 1e-12)), 1),
           tail_unchanged_dB=round(float(20 * np.log10(np.sqrt(((out[-int(0.3 * SR):] - F[int(S4B * SR) - int(0.3 * SR):int(S4B * SR)]) ** 2).mean()) + 1e-12)), 1))
xF3 = X / SR + OFF; peak_old = S0 / SR + OFF
def u_of_old(f): return f - U0 if f < xF3 else f - U0 + L
ev_old = json.load(open(f"{P}/audio-s4-s5/events-S4S5v9.json"))["events"]
def f3_of_f2(t):   # F2 film time -> FINAL3 (S01 trim at F2 50.70-51.20, S11 trim at 76.03-76.57)
    if t < 50.70: return t - 4.23
    if t < 76.03: return t - 4.73
    return t - 5.2667
evs = []
for e in ev_old:
    f3 = f3_of_f2(e["t"])
    if not (S4A - 0.01 <= f3 < S4B): continue
    w_ = e["what"]
    if "smile" in w_.lower(): w_ = "REMOVED in this version: " + w_
    evs.append(dict(u=round(u_of_old(f3), 3), film=round(42.1 + u_of_old(f3), 3), final3=round(f3, 3), layer=e["layer"], what=w_))
pk_u = (at_new / SR + OFF) - U0                                # new peak file start in u (before X)
for t_, w_ in ((0.15, "cry 1"), (1.05, "cry 2"), (1.80, "cry 3"), (2.60, "cry 4"), (3.50, "breath sob-2 (insertion is inside this gap)"),
               (3.94, "stutter start 1"), (4.515, "stutter start 2"), (5.085, "stutter start 3"), (5.73, "word \"Be\""), (8.70, "\"...ta\""), (9.315, "peak take ends")):
    uu_ = pk_u + t_ if pk_u + t_ < xu else pk_u + t_   # file times are already on the new timeline (the insertion is the take's own extra length)
    evs.append(dict(u=round(uu_, 3), film=round(42.1 + uu_, 3), layer="voice", what="new peak (v3-fix2 slower): " + w_))
evs.append(dict(u=round(u_of_old(94.55 - 5.2667), 3), film=round(42.1 + u_of_old(94.55 - 5.2667), 3), layer="voice", what="soft exhausted breath out (lieback-K1), replaces the smile breath"))
evs.append(dict(u=0.0, film=42.1, layer="music", what="In This Moment runs on from P5-A (track 0:43.2), low; room fades in over the pre-roll"))
evs.sort(key=lambda e: e["u"])
timing = dict(note="New Scene 4 local time u (film = 42.1 + u). Measured; nobody has heard this yet.",
    mapping=[dict(u=[0.0, round(PRE, 4)], final3=None, what="new pre-roll (22 frames): Scene 2's last wide starts dissolving to night; with the old S01 wide it makes a 3.0 s time-pass to MED"),
             dict(u=[round(PRE, 4), round(xu, 4)], final3_minus_u=round(U0, 4), what=f"old FINAL3 {S4A} to {xF3:.4f}: FINAL3 = u + {U0:.4f}"),
             dict(u=[round(xu, 4), round(xu + L, 4)], final3=None, what=f"INSERTED 1.1333 s (34 frames) at old FINAL3 {xF3:.4f}: hold her face here; audio = the bed replayed"),
             dict(u=[round(xu + L, 4), round(U_END, 4)], final3_minus_u=round(U0 - L, 4), what=f"old FINAL3 {xF3:.4f} to {S4B}: FINAL3 = u + {U0 - L:.4f}")],
    time_pass=dict(u=[0.0, 3.0], film=[42.1, 45.1], old_med_start_final3=MED0, old_med_start_u=round(MED0 - U0, 4)),
    insertion=dict(final3=round(xF3, 4), u=round(xu, 4), film=round(42.1 + xu, 4), length_s=round(L, 4), frames=34,
                   where="inside the 0.7 s dead silence between her last cry and the first stutter of the old peak (old peak file 3.50 s)"),
    old_peak_start_final3=round(peak_old, 4), scene4_end=dict(u=round(U_END, 4), film=round(42.1 + U_END, 4), final3=S4B), events=evs, qa=res)
json.dump(timing, open(f"{HERE}/s4-echofix-timing.json", "w"), indent=1)
print(json.dumps({k: v for k, v in timing.items() if k not in ("events",)}, indent=1))
