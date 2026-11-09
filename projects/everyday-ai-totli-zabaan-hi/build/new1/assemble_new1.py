#!/usr/bin/env python3
"""Reel eight NEW1: the short film = Scene 1 (S1L-v3.3) + Scene 4 (argument) + Scenes 5 to 8 and the ending (FINAL5 with WALK4 and ENDING4).

Run from the repo root or anywhere:
  .venv-parler/bin/python projects/everyday-ai-totli-zabaan-hi/build/new1/assemble_new1.py render/s4-light/S4L-v1.mp4 \
      [--wav audio-s4-light/mix-S4-L1.wav] [--out render/film-NEW1.mp4] [--s4-gain 1.5]
Paths are relative to the project. Without --wav the Scene 4 audio is decoded from the mp4 (AAC); give the mix wav when there is one.

Pieces
  S1   render/s1-light/S1L-v3.3.mp4 (852 frames) + audio-s1-light/mix-S1-L5.wav, as is (gain 0 dB).
  S4   the argument mp4 (any length) + its mix; gain --s4-gain dB, then a 4x oversampled limiter at -1.5 dBFS on the S4 part only.
  S5+  "combined" = ENDING4 with WALK4 applied, from FINAL5 frame 2589 (the black floor of the C3 dip, 86.300 s) to the end:
       picture: walk4 frames 2589..4567 (bit-exact FINAL5 outside the walk GOPs 2588..2926) + ending4 frames 4568..5074
                (ending4 = FINAL5 re-encoded before 4662, except the new blink 4570..4573, then the new pull-out);
       audio:   fix-ending/film-FINAL5-ending3.wav with 96.71..97.48 s from fix-walk2/audio/film-FINAL5-walk3.wav.
Joins
  S1 -> S4  picture: S1 already fades to black on its last frame; S4 fades in from black over 12 frames.
            sound: S1's end fade (27.6 -> 28.4) is taken off the music only ("In This Moment" fitted in S1's mix and its faded part
            added back coherently), and the track runs on under S4's time pass, fading out (raised cosine) by S4 t = TAIL1 s.
  S4 -> S5  picture: S4's last 18 frames fade to black, then FINAL5's own rise from the black floor (frame 2589).
            sound: S4's "Wounded" is located in the track and continued past the join (same position, same gain: no restart),
            fading out over S5_FADE s like FINAL5's top of Scene 5; FINAL5's own Wounded tail at the top of Scene 5 (a later bar,
            already fading) is fitted and subtracted; S4's room fades over its last 0.4 s, Scene 5's sound fades in over 0.3 s.
Cache (S4 independent): build/new1/cache/ (combined.wav, s5-clean.wav, s1-tail.wav, track decodes)."""
import argparse, json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln

SR, FPS, SPF = 48000, 30, 1600
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
pp = lambda r: r if os.path.isabs(r) else os.path.join(P, r)

S1_MP4, S1_WAV = pp('render/s1-light/S1L-v3.3.mp4'), pp('audio-s1-light/mix-S1-L5.wav')
S1_TRACK, S1_MU_T = pp('media/music/s1s3-c17-in-this-moment.wav'), 12.82                    # S1 t 12.82 = file 0:00 (cues-L5.json)
S1_ENDF = [(27.6, 0.0), (28.0, -7.0), (28.25, -18.0), (28.4, -70.0)]                          # cues-L5 end_knots (all buses)
S1_ENV = [(25.0, 0.0), (30.4, 1.0)]                                                            # cues-L5 music env after 25 s
WALK4, END4 = pp('render/fix-walk/film-FINAL5-walk4.mp4'), pp('render/fix-ending/film-FINAL5-ending4.mp4')
WALK_WAV, END_WAV, F5_WAV = pp('build/fix-walk2/audio/film-FINAL5-walk3.wav'), pp('render/fix-ending/film-FINAL5-ending3.wav'), pp('render/film-FINAL5.wav')
WOUNDED = pp('music/v4/tracks/km-wounded.mp3')
S5_F0, SPLIT_F, END_NF = 2589, 4568, 5075        # FINAL5 frame of Scene 5's first (black) frame; walk4 -> ending4 switch; ending4 frames
F5_WOUNDED_OFF = 15.858                          # FINAL5 after the C3 dip: track s = film s + 15.858 (measured, corr 1.0 before the dip)
TAIL1, S5_FADE, S4_ROOM_OUT, S5_IN = 3.2, 3.0, 0.4, 0.3
FADE_IN4, FADE_OUT4 = 12, 18
LIMIT_DB = -1.5

db2 = lambda d: 10 ** (np.asarray(d, dtype=float) / 20)
def rd(p): x, sr = sf.read(p, dtype='float64', always_2d=True); assert sr == SR, p; return x
def run(*a): return subprocess.run(list(a), check=True, capture_output=True, text=True)
def decode(p, out):
    if not os.path.exists(out): run('ffmpeg', '-y', '-v', 'error', '-i', p, '-vn', '-ac', '2', '-ar', str(SR), '-c:a', 'pcm_f32le', out)
    return rd(out)
def nframes(p): return int(run('ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', p).stdout)
def env(knots, t):
    k = sorted(knots); y = np.full(len(t), float(k[0][1]))
    for (t0, d0), (t1, d1) in zip(k, k[1:]):
        m = (t >= t0) & (t < t1); y[m] = d0 + (d1 - d0) * (1 - np.cos(np.pi * (t[m] - t0) / (t1 - t0))) / 2
    y[t >= k[-1][0]] = k[-1][1]; return y
def rcos(u): u = np.clip(u, 0, 1); return (1 - np.cos(np.pi * u)) / 2          # 0 -> 1
def eq_out(u): return np.cos(np.pi / 2 * np.clip(u, 0, 1))
def eq_in(u): return np.sin(np.pi / 2 * np.clip(u, 0, 1))
def shifted(x, d):
    N = len(x) + 64; k = np.fft.rfftfreq(N); X = np.fft.rfft(np.pad(x, ((0, 64), (0, 0))), axis=0)
    return np.fft.irfft(X * np.exp(-2j * np.pi * k * d)[:, None], n=N, axis=0)[:len(x)]
def ride(x, t_ref_i, amount=0.75, win=3.0, smooth=1.2):
    """gain (linear, per sample) that rides x toward its level at sample t_ref_i: only ever down, 0 dB at t_ref_i and before,
    like the scene mixers' music ride (3 s window, 75 %), smoothed over `smooth` s."""
    p = (x ** 2).mean(1); w = int(win * SR); c = np.concatenate([[0], np.cumsum(p)])
    i = np.clip(np.arange(len(p)) - w // 2, 0, len(p) - w); lev = 10 * np.log10((c[i + w] - c[i]) / w + 1e-20)
    g = np.minimum(0.0, -amount * (lev - lev[t_ref_i])); g[:t_ref_i] = 0.0
    k = int(smooth * SR); g = np.convolve(np.pad(g, (k, k), mode='edge'), np.ones(k) / k, 'same')[k:-k]; g[:t_ref_i] = 0.0
    return db2(g)
def e_db(z): return float(10 * np.log10((np.asarray(z) ** 2).mean() + 1e-20))

def align(y, trk, t0_trk, search=960):
    """y: stereo segment; track position of y[0] about t0_trk s. Returns (sample start in trk, fractional shift, corr)."""
    n = len(y); b = int(round(t0_trk * SR)); ym = y.mean(1)
    best = (-2, 0)
    for l in range(-search, search + 1):
        x = trk[b + l:b + l + n].mean(1); c = np.dot(x, ym) / np.sqrt(np.dot(x, x) * np.dot(ym, ym) + 1e-30)
        if c > best[0]: best = (c, l)
    s = b + best[1]; res = []
    for d in np.linspace(-1, 1, 41):
        X = shifted(trk[s - 32:s + n + 32], d)[32:32 + n]; C = np.linalg.lstsq(X, y, rcond=None)[0]; res.append((((y - X @ C) ** 2).sum(), d))
    return s, min(res)[1], best[0]
def track_seg(trk, s, d, n): return shifted(trk[s - 32:s + n + 32], d)[32:32 + n]
def locate(y, trk):
    """coarse position of y in trk (normalised xcorr of the mono sums)."""
    from scipy import signal
    m = trk.mean(1); s = y.mean(1); c = signal.fftconvolve(m, s[::-1], 'valid')
    e = np.sqrt(signal.fftconvolve(m ** 2, np.ones(len(s)), 'valid')) * np.sqrt((s ** 2).sum()) + 1e-12
    nc = c / e; i = int(np.argmax(nc)); return i / SR, float(nc[i])

rep = {}
# ====================================================================== S4-independent pieces (cached)
def combined_audio():
    out = os.path.join(CACHE, 'combined.wav')
    if os.path.exists(out): return rd(out)
    E, W, F = rd(END_WAV), rd(WALK_WAV), rd(F5_WAV)
    d = np.nonzero(np.abs(W - F).max(1))[0]; a, b = int(d[0]), int(d[-1]) + 1
    assert np.array_equal(E[a:b], F[a:b]), 'ending3 is not FINAL5 in the walk window'
    C = E.copy(); C[a:b] = W[a:b]
    nE = np.nonzero(np.abs(E[:len(F)] - F).max(1))[0][0]
    assert np.array_equal(C[:nE], W[:nE]) and np.array_equal(np.delete(C, np.s_[a:b], 0), np.delete(E, np.s_[a:b], 0))
    sf.write(out, C, SR, subtype='PCM_24'); json.dump(dict(walk_window_s=[a / SR, b / SR], ending_first_diff_s=nE / SR,
              equals_walk3_before_ending_diff=True, equals_ending3_outside_walk_window=True), open(os.path.join(CACHE, 'combined.json'), 'w'), indent=1)
    return C

def s5_clean(C, trk):
    """FINAL5 audio from frame S5_F0 with FINAL5's Wounded tail (the top of Scene 5) fitted block-wise and subtracted."""
    out = os.path.join(CACHE, 's5-clean.wav'); js = os.path.join(CACHE, 's5-clean.json')
    if os.path.exists(out): rep['s5_wounded_removal'] = json.load(open(js)); return rd(out)
    y0 = S5_F0 * SPF; a, b = y0, y0 + int(2.8 * SR); y = C[a:b]
    s, d, c = align(C[a + int(0.1 * SR):a + int(1.3 * SR)], trk, a / SR + 0.1 + F5_WOUNDED_OFF)
    X = track_seg(trk, s - int(0.1 * SR), d, b - a)
    n = b - a; B = int(0.2 * SR); H = B // 2; w = np.hanning(B + 1)[:B]; M = np.zeros_like(y); Wt = np.zeros(n)
    for st in range(-H, n, H):
        lo, hi = max(0, st), min(n, st + B); ww = w[lo - st:hi - st]
        Cf = np.linalg.lstsq(X[lo:hi] * np.sqrt(ww)[:, None], y[lo:hi] * np.sqrt(ww)[:, None], rcond=None)[0]
        M[lo:hi] += (X[lo:hi] @ Cf) * ww[:, None]; Wt[lo:hi] += ww
    M /= np.maximum(Wt, 1e-9)[:, None]
    t = np.arange(n) / SR; taper = 1 - rcos((t - 2.3) / 0.5)          # subtraction ends with a 0.5 s raised cosine
    S5 = C[y0:].copy(); S5[:n] -= M * taper[:, None]
    info = dict(window_film_s=[a / SR, b / SR], track_offset_s=round(s / SR - (a / SR + 0.1), 4), frac=round(float(d), 3), corr=round(c, 3),
                per_0p4s=[dict(t=round(a / SR + j * 0.4, 1), mix=round(e_db(y[int(j * .4 * SR):int((j + 1) * .4 * SR)]), 1),
                               wounded_fit=round(e_db(M[int(j * .4 * SR):int((j + 1) * .4 * SR)]), 1),
                               after=round(e_db((y - M * taper[:, None])[int(j * .4 * SR):int((j + 1) * .4 * SR)]), 1)) for j in range(7)])
    json.dump(info, open(js, 'w'), indent=1); sf.write(out, S5, SR, subtype='FLOAT'); rep['s5_wounded_removal'] = info
    return S5

def s1_tail():
    """S1's music undone from the end fade and continued TAIL1 s past the S1 end. Returns (add_to_S1_end [27.6..28.4], tail after 28.4)."""
    out = os.path.join(CACHE, 's1-tail.npz')
    if os.path.exists(out):
        z = np.load(out, allow_pickle=True); rep['s1_tail'] = json.loads(str(z['info'])); return z['add'], z['tail']
    S1 = rd(S1_WAV); trk = decode(S1_TRACK, os.path.join(CACHE, 'in-this-moment.wav'))
    fa, fb = 25.6, 27.55                                                                      # no lines, music -30, the rest -43
    y = S1[int(fa * SR):int(fb * SR)]; s, d, c = align(y, trk, fa - S1_MU_T)
    X = track_seg(trk, s, d, len(y)); t = np.arange(len(y)) / SR + fa
    g_env = db2(env(S1_ENV, t) - env(S1_ENV, np.array([fa]))[0])[:, None]
    Cf = np.linalg.lstsq(X * g_env, y, rcond=None)[0]
    resid = e_db(y - (X * g_env) @ Cf)
    a0 = int(27.6 * SR); n = int((28.4 + TAIL1 - 27.6) * SR); tt = np.arange(n) / SR + 27.6
    Xc = track_seg(trk, s + (a0 - int(fa * SR)), d, n)
    model = (Xc * db2(env(S1_ENV, tt) - env(S1_ENV, np.array([fa]))[0])[:, None]) @ Cf
    pre_n = int(1.5 * SR); Xr = track_seg(trk, s + (a0 - int(fa * SR)) - pre_n, d, n + pre_n)
    rg = ride(Xr, pre_n)[pre_n:]; model = model * rg[:, None]                                  # hold the level it had, as a ride would
    endf = db2(env(S1_ENDF, tt)); endf[tt >= 28.4] = 0.0
    keep = 1 - rcos((tt - 28.4 + 0.4) / (TAIL1 + 0.4))                                         # held to 28.0, raised cosine to 0 at 28.4 + TAIL1
    add = model * (keep - endf)[:, None]
    k = int(0.8 * SR)
    info = dict(fit_window_s=[fa, fb], track_pos_at_S1_end_s=round((s + int((28.4 - fa) * SR)) / SR, 3), corr=round(c, 3), frac=round(float(d), 3),
                window_mix_dB=round(e_db(y), 1), residual_dB=round(resid, 1), tail_s=TAIL1,
                music_level_dB_at_27p6=round(e_db(model[:int(0.2 * SR)]), 1), ride_min_dB=round(float(20 * np.log10(rg.min())), 1), music_level_dB_S4_t0_0p5=round(e_db((model * keep[:, None])[k:k + int(.5 * SR)]), 1))
    np.savez(out, add=add[:k], tail=add[k:], info=json.dumps(info)); rep['s1_tail'] = info
    return add[:k], add[k:]

# ====================================================================== main
ap = argparse.ArgumentParser(); ap.add_argument('scene4'); ap.add_argument('--wav'); ap.add_argument('--out', default='render/film-NEW1.mp4')
ap.add_argument('--s4-gain', type=float, default=1.5); ap.add_argument('--audio-only', action='store_true')
A = ap.parse_args(); S4_MP4 = pp(A.scene4); OUT = pp(A.out)
n1, n4 = nframes(S1_MP4), nframes(S4_MP4); n5 = END_NF - S5_F0
assert n1 == 852, n1
L1, L4 = n1 * SPF, n4 * SPF; J1, J2 = L1, L1 + L4; NT = (n1 + n4 + n5) * SPF
rep.update(scene4=os.path.relpath(S4_MP4, P), frames=dict(S1=n1, S4=n4, S5_end=n5, total=n1 + n4 + n5), seconds=dict(S1=n1 / FPS, S4=n4 / FPS, S5_end=n5 / FPS, total=(n1 + n4 + n5) / FPS))

trkW = decode(WOUNDED, os.path.join(CACHE, 'wounded.wav'))
C = combined_audio(); S5 = s5_clean(C, trkW); assert len(S5) == n5 * SPF, (len(S5), n5 * SPF)
add1, tail1 = s1_tail()
S1 = rd(S1_WAV); assert len(S1) == L1
if A.wav:
    S4 = rd(pp(A.wav)); m4 = decode(S4_MP4, os.path.join(CACHE, 'tmp-s4-from-mp4.wav')); os.remove(os.path.join(CACHE, 'tmp-s4-from-mp4.wav'))
    k = min(len(S4), len(m4)); cc = np.dot(S4[:k].ravel(), m4[:k].ravel()) / np.sqrt(np.dot(S4[:k].ravel(), S4[:k].ravel()) * np.dot(m4[:k].ravel(), m4[:k].ravel()))
    rep['s4_wav_vs_mp4_audio_corr'] = round(float(cc), 4)
    if cc < 0.98: print(f'WARNING: {A.wav} does not match the audio in {A.scene4} (corr {cc:.3f})', file=sys.stderr)
else:
    S4 = decode(S4_MP4, os.path.join(CACHE, 'tmp-s4.wav')); os.remove(os.path.join(CACHE, 'tmp-s4.wav'))
S4 = S4[:L4] if len(S4) >= L4 else np.pad(S4, ((0, L4 - len(S4)), (0, 0)))

# ---- S4 end: locate Wounded, fit its level over the last 0.8 s, continue it into Scene 5
fw = int(0.8 * SR); y = S4[L4 - fw:]
pos, cc = locate(y, trkW)
if cc < 0.7: sys.exit(f'Scene 4 does not end on a clear Wounded (corr {cc:.2f}); the S4 -> S5 music join needs a decision')
s, d, c = align(y, trkW, pos, search=240)
X = track_seg(trkW, s, d, fw); Cf = np.linalg.lstsq(X, y, rcond=None)[0]; m_end = X @ Cf
nC = int(S5_FADE * SR) + SR // 10
pre_n = int(1.5 * SR); Xr = track_seg(trkW, s + fw - pre_n, d, nC + pre_n); rg4 = ride(Xr, pre_n)[pre_n:]
cont = (Xr[pre_n:] @ Cf) * rg4[:, None]
tc = np.arange(nC) / SR; cont *= (1 - rcos(tc / S5_FADE))[:, None]
rep['s4_wounded'] = dict(track_pos_at_S4_end_s=round((s + fw) / SR, 3), corr=round(c, 3), frac=round(float(d), 3), fit_window_dB=round(e_db(y), 1),
                         fit_residual_dB=round(e_db(y - m_end), 1), music_at_end_dB=round(e_db(m_end[-int(.2 * SR):]), 1),
                         continuation_first_0p2s_dB=round(e_db(cont[:int(.2 * SR)]), 1), ride_min_dB=round(float(20 * np.log10(rg4.min())), 1), fade_s=S5_FADE)
seam = np.concatenate([m_end[-200:], cont[:200]]); rep['s4_wounded']['seam_step_vs_local'] = round(float(np.abs(np.diff(seam, 2, axis=0))[195:205].max() / (np.abs(np.diff(seam, 2, axis=0)).max() + 1e-12)), 3)
# S4 room/voice fades over its last S4_ROOM_OUT s; music part untouched
t4 = np.arange(L4) / SR; D4 = L4 / SR
fo = eq_out((t4 - (D4 - S4_ROOM_OUT)) / S4_ROOM_OUT)
mus4 = np.zeros_like(S4); mus4[L4 - fw:] = m_end
S4j = (S4 - mus4) * fo[:, None] + mus4
# S4 bus: gain + limiter (S4 piece plus its music continuation), S4 only
g4 = db2(A.s4_gain)
s4bus = np.concatenate([S4j, cont]) * g4
pre_pk = 20 * np.log10(np.abs(s4bus).max())
with tempfile.TemporaryDirectory() as td:
    pad = SR // 5; sf.write(f'{td}/i.wav', np.pad(s4bus, ((0, pad), (0, 0))), SR, subtype='FLOAT')
    run('ffmpeg', '-y', '-v', 'error', '-i', f'{td}/i.wav', '-af', f'aresample=192000,alimiter=limit={10 ** (LIMIT_DB / 20):.5f}:attack=1:release=150:asc=1:level=0,aresample=48000',
        '-c:a', 'pcm_f32le', f'{td}/o.wav'); lim = rd(f'{td}/o.wav')
# latency of the limiter: by cross-correlation on the loudest second
ipk = int(np.argmax(np.abs(s4bus).max(1))); a_, b_ = max(0, ipk - SR // 2), min(len(s4bus), ipk + SR // 2)
lags = range(0, 400); lag = max(lags, key=lambda l: np.dot(s4bus[a_:b_].ravel(), lim[a_ + l:b_ + l].ravel()))
s4lim = lim[lag:lag + len(s4bus)]
bk = SR // 100; nb_ = len(s4bus) // bk
pk_in = np.abs(s4bus[:nb_ * bk]).reshape(nb_, bk, 2).max((1, 2)); pk_out = np.abs(s4lim[:nb_ * bk]).reshape(nb_, bk, 2).max((1, 2))
gr = 20 * np.log10(np.maximum(pk_in, 1e-9) / np.maximum(pk_out, 1e-9)); quiet = pk_in > db2(-20)
rep['s4_bus'] = dict(gain_dB=A.s4_gain, pre_peak_dBFS=round(pre_pk, 2), limiter_ceiling_dB=LIMIT_DB, limiter_lag_samples=int(lag),
                     max_gain_reduction_dB=round(float(gr[quiet].max()) if quiet.any() else 0.0, 2),
                     seconds_over_1dB_gr=round(float((gr[quiet] > 1).sum()) / 100, 2), worst_at_S4_t=round(float(np.argmax(np.where(quiet, gr, 0)) / 100), 2))

# ---- assemble
out = np.zeros((NT, 2))
out[:L1] = S1; out[int(27.6 * SR):L1] += add1
out[J1:J1 + len(tail1)] += tail1
out[J1:J2 + nC] += s4lim
t5 = np.arange(len(S5)) / SR; fi = eq_in(t5 / S5_IN)
out[J2:] += S5 * fi[:, None]
rep['peaks_dBFS'] = dict(S1=round(20 * np.log10(np.abs(out[:J1]).max()), 2), S4=round(20 * np.log10(np.abs(out[J1:J2]).max()), 2), S5=round(20 * np.log10(np.abs(out[J2:]).max()), 2))
# exactness checks: away from the joins every piece is its source
rep['exact'] = dict(S1_before_27p6=bool(np.array_equal(out[:int(27.6 * SR)], S1[:int(27.6 * SR)])),
                    S5_after_fade_and_removal=bool(np.allclose(out[J2 + int(3.6 * SR):], C[S5_F0 * SPF + int(3.6 * SR):], atol=1e-7)))
WAV = os.path.join(HERE, 'film-NEW1.wav'); sf.write(WAV, out, SR, subtype='PCM_24')
meter = pyln.Meter(SR)
rep['loudness_wav'] = dict(I=round(meter.integrated_loudness(out), 1), S1=round(meter.integrated_loudness(out[:J1]), 1), S4=round(meter.integrated_loudness(out[J1:J2]), 1),
                           S5_end=round(meter.integrated_loudness(out[J2:]), 1))
# joins: room levels and click scan (second difference at the seam vs the local 99.9th percentile)
def click(c_):
    seg = out[c_ - SR:c_ + SR]; d2 = np.abs(np.diff(seg, 2, axis=0)).max(1); ref = np.percentile(d2, 99.9)
    w0 = SR - int(0.05 * SR); return round(float(d2[w0:w0 + int(0.1 * SR)].max() / (ref + 1e-12)), 3)
rep['joins'] = {}
for nm, c_ in [('S1-S4', J1), ('S4-S5', J2)]:
    rep['joins'][nm] = dict(film_s=round(c_ / SR, 3), click_ratio=click(c_), rms_dB_per_0p25s_from_minus2s=[round(e_db(out[c_ + int(k * .25 * SR) - 2 * SR:c_ + int((k + 1) * .25 * SR) - 2 * SR]), 1) for k in range(20)])
for nm, c_ in [('S1 end fade start 27.6', int(27.6 * SR)), ('S1 tail end', J1 + len(tail1)), ('S4 room fade start', J2 - int(S4_ROOM_OUT * SR)),
               ('S5 Wounded removal end', J2 + int(2.8 * SR)), ('S4 Wounded continuation end', J2 + nC), ('walk audio window', J2 + int((96.72 - S5_F0 / FPS) * SR)),
               ('walk4 to ending4 picture switch', J2 + (SPLIT_F - S5_F0) * SPF)]:
    rep['joins'][nm] = dict(film_s=round(c_ / SR, 3), click_ratio=click(c_))
json.dump(rep, open(os.path.join(HERE, 'report-audio.json'), 'w'), indent=1)
print(json.dumps(rep, indent=1))
if A.audio_only: sys.exit()

# ====================================================================== picture + mux
fc = (f'[0:v]setpts=PTS-STARTPTS[a];'
      f'[1:v]fade=t=in:s=0:n={FADE_IN4},fade=t=out:s={n4 - FADE_OUT4}:n={FADE_OUT4},setpts=PTS-STARTPTS[b];'
      f'[2:v]trim=start_frame={S5_F0}:end_frame={SPLIT_F},setpts=PTS-STARTPTS[c];'
      f'[3:v]trim=start_frame={SPLIT_F}:end_frame={END_NF},setpts=PTS-STARTPTS[d];'
      f'[a][b][c][d]concat=n=4:v=1:a=0,fps={FPS},format=yuv420p[v]')
run('ffmpeg', '-y', '-v', 'error', '-i', S1_MP4, '-i', S4_MP4, '-i', WALK4, '-i', END4, '-i', WAV, '-filter_complex', fc, '-map', '[v]', '-map', '4:a',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '320k', '-ar', str(SR),
    '-movflags', '+faststart', OUT)
nf = nframes(OUT); print('wrote', OUT, nf, 'frames', nf / FPS, 's'); assert nf == n1 + n4 + n5
json.dump(dict(rep, out=os.path.relpath(OUT, P), out_frames=nf), open(os.path.join(HERE, 'report-audio.json'), 'w'), indent=1)
