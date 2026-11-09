#!/usr/bin/env python3
"""Reel eight NEW2 (= NEW1 assembler, build/new1/assemble_new1.py, with the sound-QA fixes of render/new1-qa/SOUND-QA.md):
  #2 (superseded by the creator's note on NEW1) no Wounded after the join: it fades out on the S4 end wide (2.3 -> 0.5 s before the end,
     with the S4 music stem), room tone only in the black, Scene 5 starts clean; FINAL5's own Wounded tail at the top of Scene 5 is still subtracted;
  #3 the S5 sound starts 0.1 s earlier (FINAL5 86.20, picture unchanged) so the far key click is heard; FINAL5's old Scene 4 side of the
     C3 crossfade in 86.20..86.45 (Wounded at its pre-dip position) is fitted and subtracted too; fade-in 30 ms;
  #4 the In This Moment tail fade starts at 27.6 (was 28.0);
  #9 music -2 dB under the narrator (audio-s7/stems-n-v4-N-v4-2/music.wav mapped into the film by ending3_audio.py's lag and gain);
  #10 -1 dB on everything from Scene 5 on.
  #1 and #7 are in Scene 1's audio (mix-S1-L6.wav), #5, #6, #8 in Scene 4's (mix-S4-L3.wav): pass them with --s1-wav / --wav.
Was: Reel eight NEW1: the short film = Scene 1 (S1L-v3.3) + Scene 4 (argument) + Scenes 5 to 8 and the ending (FINAL5 with WALK4 and ENDING4).

Run from the repo root or anywhere:
  .venv-parler/bin/python projects/everyday-ai-totli-zabaan-hi/build/new2/assemble_new2.py render/s4-light/S4L-v3.mp4 \
      --wav audio-s4-light/mix-S4-L3.wav --s1 render/s1-light/S1L-v3.4.mp4 --s1-wav audio-s1-light/mix-S1-L6.wav [--out render/film-NEW2.mp4]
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
            sound: S4's "Wounded" fades out on the end wide (2.3 to 0.5 s before the S4 end, taken out with S4's music stem), room tone
            only in the black, then Scene 5's own sound from 0.1 s before its picture; FINAL5's Wounded tail at the top of Scene 5 is
            fitted and subtracted (no two musics at once).
Cache (S4 independent): build/new2/cache/ (combined.wav with the narrator dip, s5-clean.wav, s1-tail-<S1 mix>.npz, track decodes)."""
import argparse, json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln

SR, FPS, SPF = 48000, 30, 1600
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
pp = lambda r: r if os.path.isabs(r) else os.path.join(P, r)

S1_MP4_DEF, S1_WAV_DEF = 'render/s1-light/S1L-v3.4.mp4', 'audio-s1-light/mix-S1-L6.wav'
S1_TRACK, S1_MU_T = pp('media/music/s1s3-c17-in-this-moment.wav'), 12.82                    # S1 t 12.82 = file 0:00 (cues-L5.json)
S1_ENDF = [(27.6, 0.0), (28.0, -7.0), (28.25, -18.0), (28.4, -70.0)]                          # cues-L5/L6 end_knots (all buses)
S1_ENV = [(23.3, 0.0), (30.4, 1.0)]                                                            # cues-L6 music env after the first lone pat
WALK4, END4 = pp('render/fix-walk/film-FINAL5-walk4.mp4'), pp('render/fix-ending/film-FINAL5-ending4.mp4')
WALK_WAV, END_WAV, F5_WAV = pp('build/fix-walk2/audio/film-FINAL5-walk3.wav'), pp('render/fix-ending/film-FINAL5-ending3.wav'), pp('render/film-FINAL5.wav')
WOUNDED = pp('music/v4/tracks/km-wounded.mp3')
S5_F0, SPLIT_F, END_NF = 2589, 4568, 5075        # FINAL5 frame of Scene 5's first (black) frame; walk4 -> ending4 switch; ending4 frames
F5_WOUNDED_OFF = 15.858                          # FINAL5 after the C3 dip: track s = film s + 15.858 (measured, corr 1.0 before the dip)
TAIL1, S4_ROOM_OUT, S5_IN = 3.2, 0.15, 0.03
MUS_OUT = (2.3, 0.5)                             # S4's Wounded fades out from 2.3 s to 0.5 s before the S4 end (gone by the black)
S5_PRE = int(0.1 * SR)                           # S5 sound starts 0.1 s before its picture (FINAL5 86.20)
F5_OLD_OFF = 12.835                              # FINAL5 before the C3 dip: track s = film s + 12.835
S5_GAIN_DB = -1.0
NARR_MUSIC_DB = -2.0
S7_T0, S7_LAG, S7_G = 3569 / 30, 423.25, 10 ** (3.874 / 20)   # build/fix-ending3/audio-report.json: film = G * pre(t - lag) from FINAL5 frame 3569
NARR = (157.875, 166.785)                        # narrator in FINAL5/ENDING time (audio-report.json)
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
    # #9: music -2 dB under the narrator: the scene's music stem mapped into the film exactly as ending3_audio.py maps its pre-limiter stem
    mu = rd(pp('audio-s7/stems-n-v4-N-v4-2/music.wav')); n = len(mu) + 4096; X = np.fft.rfft(np.pad(mu, ((0, 4096), (0, 0))), axis=0)
    muf = np.fft.irfft(X * np.exp(-2j * np.pi * np.fft.rfftfreq(n) * S7_LAG)[:, None], n, axis=0)[:len(mu)] * S7_G
    T0 = int(round(S7_T0 * SR)); k = min(len(muf), len(C) - T0); tt = (np.arange(k) + T0) / SR
    w = rcos((tt - (NARR[0] - 0.6)) / 0.5) * (1 - rcos((tt - (NARR[1] + 0.1)) / 0.5))
    before = C.copy(); C[T0:T0 + k] -= muf[:k] * (1 - db2(NARR_MUSIC_DB)) * w[:, None]
    sf.write(out, C, SR, subtype='FLOAT'); json.dump(dict(walk_window_s=[a / SR, b / SR], ending_first_diff_s=nE / SR,
              equals_walk3_before_ending_diff=True, equals_ending3_outside_walk_window=True,
              narrator_music_dB=NARR_MUSIC_DB, narrator_window_ending_s=[NARR[0] - 0.6, NARR[1] + 0.6],
              changed_only_in=[float(np.nonzero(np.abs(C - before).max(1))[0][[0, -1]][i]) / SR for i in (0, 1)]), open(os.path.join(CACHE, 'combined.json'), 'w'), indent=1)
    return C

def s5_clean(C, trk):
    """FINAL5 audio from frame S5_F0 with FINAL5's Wounded tail (the top of Scene 5) fitted block-wise and subtracted."""
    out = os.path.join(CACHE, 's5-clean.wav'); js = os.path.join(CACHE, 's5-clean.json')
    if os.path.exists(out): rep['s5_wounded_removal'] = json.load(open(js)); return rd(out)
    y0 = S5_F0 * SPF - S5_PRE; a, b = y0, y0 + int(2.9 * SR); y = C[a:b]; m0 = S5_F0 * SPF
    s, d, c = align(C[m0 + int(0.1 * SR):m0 + int(1.3 * SR)], trk, m0 / SR + 0.1 + F5_WOUNDED_OFF)
    X = track_seg(trk, s - int(0.1 * SR) - S5_PRE, d, b - a)
    s2, d2, c2 = align(C[int(85.2 * SR):int(85.7 * SR)], trk, 85.2 + F5_OLD_OFF)        # the old side of the C3 crossfade, pre-dip
    X2 = track_seg(trk, s2 + (a - int(85.2 * SR)), d2, b - a)
    t = np.arange(b - a) / SR + a / SR; X2 = X2 * (1 - rcos((t - 86.40) / 0.1))[:, None]   # only where that side still sounds
    XX = np.hstack([X, X2])
    n = b - a; B = int(0.2 * SR); H = B // 2; w = np.hanning(B + 1)[:B]; M = np.zeros_like(y); Wt = np.zeros(n)
    for st in range(-H, n, H):
        lo, hi = max(0, st), min(n, st + B); ww = w[lo - st:hi - st]
        Z = XX[lo:hi] if (a + hi) / SR < 86.55 else X[lo:hi]
        Cf = np.linalg.lstsq(Z * np.sqrt(ww)[:, None], y[lo:hi] * np.sqrt(ww)[:, None], rcond=None)[0]
        M[lo:hi] += (Z @ Cf) * ww[:, None]; Wt[lo:hi] += ww
    M /= np.maximum(Wt, 1e-9)[:, None]
    tl = np.arange(n) / SR; taper = 1 - rcos((tl - 2.4) / 0.5)          # subtraction ends with a 0.5 s raised cosine
    S5 = C[y0:].copy(); S5[:n] -= M * taper[:, None]
    info = dict(window_film_s=[a / SR, b / SR], track_offset_s=round(s / SR - (m0 / SR + 0.1), 4), frac=round(float(d), 3), corr=round(c, 3),
                old_side_offset_s=round(s2 / SR - 85.2, 4), old_side_corr=round(c2, 3), pre_roll_s=S5_PRE / SR,
                per_0p4s=[dict(t=round(a / SR + j * 0.4, 1), mix=round(e_db(y[int(j * .4 * SR):int((j + 1) * .4 * SR)]), 1),
                               wounded_fit=round(e_db(M[int(j * .4 * SR):int((j + 1) * .4 * SR)]), 1),
                               after=round(e_db((y - M * taper[:, None])[int(j * .4 * SR):int((j + 1) * .4 * SR)]), 1)) for j in range(7)])
    json.dump(info, open(js, 'w'), indent=1); sf.write(out, S5, SR, subtype='FLOAT'); rep['s5_wounded_removal'] = info
    return S5

def s1_tail():
    """S1's music undone from the end fade and continued TAIL1 s past the S1 end. Returns (add_to_S1_end [27.6..28.4], tail after 28.4)."""
    out = os.path.join(CACHE, 's1-tail-' + os.path.basename(S1_WAV).replace('.wav', '') + '.npz')
    if os.path.exists(out):
        z = np.load(out, allow_pickle=True); rep['s1_tail'] = json.loads(str(z['info'])); return z['add'], z['tail']
    S1 = rd(S1_WAV); trk = decode(S1_TRACK, os.path.join(CACHE, 'in-this-moment.wav')); assert len(S1) == int(28.4 * SR), 'S1 end times assume 28.4 s'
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
    keep = 1 - rcos((tt - 27.6) / (TAIL1 + 0.8))                                               # #4: raised cosine from 27.6 to 0 at 28.4 + TAIL1
    add = model * (keep - endf)[:, None]
    k = int(0.8 * SR)
    info = dict(fit_window_s=[fa, fb], track_pos_at_S1_end_s=round((s + int((28.4 - fa) * SR)) / SR, 3), corr=round(c, 3), frac=round(float(d), 3),
                window_mix_dB=round(e_db(y), 1), residual_dB=round(resid, 1), tail_s=TAIL1,
                music_level_dB_at_27p6=round(e_db(model[:int(0.2 * SR)]), 1), ride_min_dB=round(float(20 * np.log10(rg.min())), 1), music_level_dB_S4_t0_0p5=round(e_db((model * keep[:, None])[k:k + int(.5 * SR)]), 1))
    np.savez(out, add=add[:k], tail=add[k:], info=json.dumps(info)); rep['s1_tail'] = info
    return add[:k], add[k:]

# ====================================================================== main
ap = argparse.ArgumentParser(); ap.add_argument('scene4'); ap.add_argument('--wav'); ap.add_argument('--out', default='render/film-NEW2.mp4')
ap.add_argument('--s4-music', help='Scene 4 music stem (default: stems-<V>/music.wav next to --wav)'); ap.add_argument('--s1', default=S1_MP4_DEF); ap.add_argument('--s1-wav', default=S1_WAV_DEF)
ap.add_argument('--s4-gain', type=float, default=1.5); ap.add_argument('--s1-gain', type=float, default=0.6); ap.add_argument('--audio-only', action='store_true')
A = ap.parse_args(); S4_MP4 = pp(A.scene4); OUT = pp(A.out); S1_MP4, S1_WAV = pp(A.s1), pp(A.s1_wav)
S4_MUSIC = pp(A.s4_music) if A.s4_music else os.path.join(os.path.dirname(pp(A.wav)), 'stems-' + os.path.basename(A.wav)[4:-4], 'music.wav')
n1, n4 = nframes(S1_MP4), nframes(S4_MP4); n5 = END_NF - S5_F0
assert n1 == 852, n1   # the S1 tail times (27.6, 28.4) assume the 28.4 s Scene 1
L1, L4 = n1 * SPF, n4 * SPF; J1, J2 = L1, L1 + L4; NT = (n1 + n4 + n5) * SPF
rep.update(scene1=os.path.relpath(S1_MP4, P), scene1_wav=os.path.relpath(S1_WAV, P), scene4=os.path.relpath(S4_MP4, P), scene4_wav=A.wav, frames=dict(S1=n1, S4=n4, S5_end=n5, total=n1 + n4 + n5), seconds=dict(S1=n1 / FPS, S4=n4 / FPS, S5_end=n5 / FPS, total=(n1 + n4 + n5) / FPS))

trkW = decode(WOUNDED, os.path.join(CACHE, 'wounded.wav'))
C = combined_audio(); S5 = s5_clean(C, trkW); assert len(S5) == n5 * SPF + S5_PRE, (len(S5), n5 * SPF)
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

# ---- S4 end (creator on NEW1: no sad music over the start of Scene 5): Wounded resolves and fades out completely on the end wide,
# gone by the black (S4 t D4-2.3 -> D4-0.5, equal-power), then room tone only, then Scene 5 starts clean. The music is taken out with
# the scene's own music stem (x the fixed makeup, fitted per channel against the mix over the last 4 s; the limiter is idle there).
t4 = np.arange(L4) / SR; D4 = L4 / SR
fw = int(4.0 * SR); y = S4[L4 - fw:]; Ms = rd(S4_MUSIC)[:L4]; Ms = np.pad(Ms, ((0, L4 - len(Ms)), (0, 0)))
best = None
for l in range(-96, 97):
    Xl = np.roll(Ms, l, axis=0)[L4 - fw:]; Cf = np.linalg.lstsq(Xl, y, rcond=None)[0]; r = ((y - Xl @ Cf) ** 2).sum()
    if best is None or r < best[0]: best = (r, l, Cf)
_, ml, Cf = best; Mfit = np.roll(Ms, ml, axis=0) @ Cf
mfo = eq_out((t4 - (D4 - MUS_OUT[0])) / (MUS_OUT[0] - MUS_OUT[1]))                   # 1 -> 0 from D4-2.3 to D4-0.5
fo = eq_out((t4 - (D4 - S4_ROOM_OUT)) / S4_ROOM_OUT)                                  # room and voice: last 0.15 s
S4j = (S4 - Mfit) * fo[:, None] + Mfit * mfo[:, None]
nC = 0; cont = np.zeros((0, 2))
pos, cc = locate(S4[L4 - int(2.5 * SR):L4 - int(0.5 * SR)], trkW)
rep['s4_music_out'] = dict(stem=os.path.relpath(S4_MUSIC, P), lag_samples=int(ml), gain=[[round(float(v), 4) for v in row] for row in Cf],
                           fit_residual_dB=round(e_db(y - Mfit[L4 - fw:]), 1), fit_window_dB=round(e_db(y), 1),
                           fade_S4_t=[round(D4 - MUS_OUT[0], 2), round(D4 - MUS_OUT[1], 2)], wounded_track_pos_at_fade_end_s=round(pos + 2.0, 2), wounded_corr=round(cc, 3),
                           music_dB_per_0p25s_last_3s=[round(e_db((Mfit * mfo[:, None])[L4 - int((3 - k * .25) * SR):L4 - int((2.75 - k * .25) * SR)]), 1) for k in range(12)],
                           mix_dB_per_0p25s_last_3s=[round(e_db(S4j[L4 - int((3 - k * .25) * SR):L4 - int((2.75 - k * .25) * SR)]), 1) for k in range(12)])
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
rep['s1_gain_dB'] = A.s1_gain; rep['s5_gain_dB'] = S5_GAIN_DB
rep['s4_bus'] = dict(gain_dB=A.s4_gain, pre_peak_dBFS=round(pre_pk, 2), limiter_ceiling_dB=LIMIT_DB, limiter_lag_samples=int(lag),
                     max_gain_reduction_dB=round(float(gr[quiet].max()) if quiet.any() else 0.0, 2),
                     seconds_over_1dB_gr=round(float((gr[quiet] > 1).sum()) / 100, 2), worst_at_S4_t=round(float(np.argmax(np.where(quiet, gr, 0)) / 100), 2))

# ---- assemble
out = np.zeros((NT, 2))
g1 = db2(A.s1_gain)                                                           # S1 and its tail: +0.6 dB, S4 +1.5, S5 on -1 (#10, film about -15)
out[:L1] = S1 * g1; out[int(27.6 * SR):L1] += add1 * g1
out[J1:J1 + len(tail1)] += tail1 * g1
out[J1:J2 + nC] += s4lim
t5 = np.arange(len(S5)) / SR; fi = eq_in(t5 / S5_IN)
out[J2 - S5_PRE:] += S5 * fi[:, None] * db2(S5_GAIN_DB)                      # #3 0.1 s pre-roll, #10 -1 dB
rep['peaks_dBFS'] = dict(S1=round(20 * np.log10(np.abs(out[:J1]).max()), 2), S4=round(20 * np.log10(np.abs(out[J1:J2]).max()), 2), S5=round(20 * np.log10(np.abs(out[J2:]).max()), 2))
# exactness checks: away from the joins every piece is its source
rep['exact'] = dict(S1_before_27p6_is_S1_times_gain=bool(np.allclose(out[:int(27.6 * SR)], S1[:int(27.6 * SR)] * g1, atol=1e-9)),
                    S5_after_fade_and_removal_is_combined_minus_1dB=bool(np.allclose(out[J2 + int(3.6 * SR):], C[S5_F0 * SPF + int(3.6 * SR):] * db2(S5_GAIN_DB), atol=1e-7)))
WAV = os.path.join(HERE, os.path.basename(OUT).replace('.mp4', '.wav')); sf.write(WAV, out, SR, subtype='PCM_24')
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
               ('S5 sound start (pre-roll)', J2 - S5_PRE), ('S5 Wounded removal end', J2 + int(2.8 * SR)), ('S4 music fade start', J2 - int(MUS_OUT[0] * SR)), ('S4 music gone', J2 - int(MUS_OUT[1] * SR)), ('walk audio window', J2 + int((96.72 - S5_F0 / FPS) * SR)),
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
