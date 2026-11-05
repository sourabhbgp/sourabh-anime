#!/usr/bin/env python3
"""film-FINAL3 audio (2026-11-06, three owner notes). FINAL2's audio (final_audio2.py + build/f2/tpdip.py) with:
 (3) Scene 5: F2's sad music faded out over 3 s from the top of Scene 5 (F2 film 99.0 -> 102.0, smoothstep), none after; club (his phone) +1.5 dB.
     Rebuilt from audio-s4-s5/stems-S4S5v9 through the same bus limiter (mix_s4s5.py) and the same final chain (final_film.py); F2 is used as is before 98.9.
 (1) Wounded runs on from Scene 6 into Scene 7: S6 music identical to t 21.4 (its fade start), then the same decode keeps going (track 34.35 at the S6 end, no
     jump, no loop), ridden to the F2 dim-room level, then an equal-power crossfade out over S7 new t 8.5 -> 13.5 into the existing S7/8 music (its entry at old 11.0).
 (2) Scene 7 frame 3: 2.50 s removed from S7 (old t 7.30 -> 9.80, room only, 120 ms equal-power crossfade); picture removes 75 frames (assemble3.py).
     The new music is laid on the cut timeline, so the music itself has no cut.
Run from the project: ../../.venv-voice/bin/python build/final/final_audio3.py"""
import sys, json, re, subprocess, os, tempfile
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, 'audio-s7')
from edl import *
from s6lib import decode, envt, kp
CUTS_S45 = [c for c in CUTS_S45 if not c[0].startswith('MED')]
SR = 48000; SPF = 1600; GAIN_DB = 1.3
rd = lambda p: sf.read(p, dtype='float64', always_2d=True)[0]
db2 = lambda d: 10 ** (np.asarray(d) / 20)
def sm(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)
def ffchain(x, af, pad):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.pad(x, ((0, pad), (0, 0))), SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", af, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return rd(f"{d}/o.wav")
FINAL = lambda G: (f"volume={G}dB," if G else "") + "aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000"
qa = {}
# ---------------------------------------------------------------- (3) Scene 5
st = 'audio-s4-s5/stems-S4S5v9/'; J = int(round(49.9 * SR))
pre = rd(st + 'pre-limiter.wav'); mu = rd(st + 'music.wav'); cl = rd(st + 'club.wav'); N45 = len(pre)
TF = np.arange(N45) / SR + 49.9                                    # F2 film time
S5_FADE = (99.0, 102.0); CLUB_DB = 1.5
keep = 1 - sm((TF - S5_FADE[0]) / (S5_FADE[1] - S5_FADE[0])); keep = np.where(TF >= S5_FADE[1], 0.0, keep)
pre2 = pre - mu * (1 - keep)[:, None] + cl * (db2(CLUB_DB) - 1)
post = ffchain(pre2, "aresample=192000,alimiter=limit=0.7586:attack=1:release=150:asc=1:level=0,aresample=48000", SR // 10)
mix2 = post[48:48 + N45]
src = np.concatenate([rd('audio-s1-test/mix-S1S2C17M8.wav')[:J], mix2])
out = ffchain(src, FINAL(3.6), SR)[J:int(round(112.9 * SR))]
f2 = rd('audio-s4-s5/mix-film-F2-final.wav')[J:]
k = int(round((98.9 - 49.9) * SR))
qa['s5_rebuild_vs_F2_before_98.9_dBFS'] = round(float(20 * np.log10(np.abs(out[:k] - f2[:k]).max() + 1e-12)), 1)
s45 = np.concatenate([f2[:k], out[k:]]); assert len(s45) == 1890 * SPF
qa['s5_music_after_102_peak_dBFS'] = round(float(20 * np.log10(np.abs((mu * keep[:, None])[TF >= 102.0]).max() + 1e-12)), 1)
log = []
ops = [(A * SPF, (B - A) * SPF, xf, nm) for nm, A, B, k_, xf in CUTS_S45] + [(int(round(DIP_S45['audio_t'] * SR)), (DIP_S45['f1'] - DIP_S45['f0'] - len(DIP_S45['keep'])) * SPF, DIP_S45['xf'], 'dip')]
def excise(x, c, n, xf):
    h = int(xf * SR) // 2; th = (np.arange(2 * h) + .5) / (2 * h) * np.pi / 2
    mid = x[c - h:c + h] * np.cos(th)[:, None] + x[c + n - h:c + n + h] * np.sin(th)[:, None]
    return np.concatenate([x[:c - h], mid, x[c + n + h:]])
for c, n, xf, nm in sorted(ops, reverse=True): s45 = excise(s45, c, n, xf); log.append(dict(cut=nm, local_s=round(c / SR, 3), len_s=round(n / SR, 3)))
# ---------------------------------------------------------------- (1) the music bridge, one clock U (U = S6 t; S7 new t = U - 24)
G6, G7 = 0.9, 2.2; F6, F7 = db2(G6 + GAIN_DB), db2(G7 + GAIN_DB)        # stem -> film level
p6 = rd('audio-s6/stems-A/pre-limiter.wav'); m6 = rd('audio-s6/stems-A/music.wav'); N6 = len(p6)
MP, MT = 25.6, 15.25; S7CUT = (7.30, 2.50, 0.12); N7 = int(round((47.0 - S7CUT[1]) * SR))
NU = N6 + N7; U = np.arange(NU) / SR
raw = decode('music/v4/tracks/km-wounded.mp3', MP, (NU / SR - MT) + 0.5, ch=2)
r = np.zeros((NU, 2)); i0 = int(round(MT * SR)); r[i0:i0 + len(raw)] = raw[:NU - i0]
m_env = envt([(0, -90), (MT, -90), (16.0, -6.5), (17.0, -6.5), (18.3, -6.5), (20.2, 0), (21.4, 0.6), (24.0, -40)], U[:N6])
a_, b_ = int(19.0 * SR), int(21.4 * SR); base = r[a_:b_] * db2(m_env[a_:b_])[:, None]
g0 = float((m6[a_:b_] * base).sum() / (base * base).sum())
qa['s6_music_model_resid_dB'] = round(float(20 * np.log10(np.abs(m6[a_:b_] - g0 * base).max() / np.abs(m6[a_:b_]).max())), 1)
U0 = 21.4; G21 = 20 * np.log10(g0) + 0.6 + G6 + GAIN_DB                 # film-scale gain (dB) on the raw track at the old fade start
pk = kp(r); w3 = int(3 * SR); L = -0.691 + 10 * np.log10(np.convolve(pk, np.ones(w3) / w3, 'same') + 1e-12)   # raw 3 s level, centred
TGT = -16.0; RIDE = 0.75; XO = (32.5, 37.5)                         # target = F2 dim room (-17.7 LUFS short-term, film level)
mb = (U > 22) & (U < XO[1]); Lbar = float(L[mb].mean())
Lcur = float(L[int(U0 * SR)] + G21)
tg = envt([(0, Lcur), (U0, Lcur), (25.5, TGT), (NU / SR, TGT)], U)
gr = tg - (Lbar + RIDE * (L - Lbar))
step = SR // 100; gd = gr[::step]; kk = 60; gd = np.minimum.reduce([np.roll(gd, s_) for s_ in range(-kk, kk + 1, 5)])
hh = np.hanning(120); gd = np.convolve(np.pad(gd, 60, mode='edge'), hh / hh.sum(), 'same')[60:-60]
gr = np.interp(np.arange(NU), np.arange(len(gd)) * step, gd)
w = sm((U - U0) / 1.0); G = G21 + w * (gr - G21); G = np.minimum(G, G21 + 12)
xo = np.where(U < XO[0], 1.0, np.cos(np.clip((U - XO[0]) / (XO[1] - XO[0]), 0, 1) * np.pi / 2)); xo[U >= XO[1]] = 0
mfs = r * db2(G)[:, None] * xo[:, None]                              # film-level bridge music
n0 = int(round(U0 * SR)); mfs[:n0] = 0
# ---------------------------------------------------------------- Scene 6: identical to 21.4, then the bridge instead of the fade
m6new = m6.copy(); m6new[n0:] = mfs[n0:N6] / F6
qa['s6_join_21.4_step'] = round(float(np.abs(m6new[n0] - m6new[n0 - 1]).max()), 6)
p6n = p6 + (m6new - m6)
s6 = ffchain(p6n, FINAL(G6), SR)[:N6]; s6old = rd('audio-s6/scene6-mix.wav')
qa['s6_vs_approved_before_21.35_dBFS'] = round(float(20 * np.log10(np.abs(s6[:int(21.35 * SR)] - s6old[:int(21.35 * SR)]).max() + 1e-12)), 1)
s6[:int(21.35 * SR)] = s6old[:int(21.35 * SR)]
# ---------------------------------------------------------------- Scene 7/8: 2.5 s out of frame 3, bridge added, chain with a 48-sample music pre-roll
p7 = rd('audio-s7/stems-n-N-short-3/pre-limiter.wav'); s78old = rd('audio-s7/scene78n-mix.wav')
c7, n7 = int(round(S7CUT[0] * SR)), int(round(S7CUT[1] * SR))
fx7 = rd('audio-s7/stems-n-N-short-3/foley.wav'); vo7 = rd('audio-s7/stems-n-N-short-3/voices.wav'); mo7 = rd('audio-s7/stems-n-N-short-3/music.wav')
h = int(S7CUT[2] * SR) // 2
qa['s7_cut_span_other_stems_peak_dBFS'] = round(float(20 * np.log10(max(np.abs(z[c7 - h:c7 + n7 + h]).max() for z in (fx7, vo7, mo7)) + 1e-12)), 1)
p7c = excise(p7, c7, n7, S7CUT[2]); assert len(p7c) == N7
m7add = mfs[N6:] / F7
pre_roll = mfs[N6 - 48:N6] / F7
s78 = ffchain(np.concatenate([pre_roll, p7c + m7add]), FINAL(G7), SR)[48:48 + N7]
# after the bridge is out, the new S7 must be the old one shifted by 2.5 s
ref = np.concatenate([s78old[:c7], s78old[c7 + n7:]])[:N7]; a7 = int((XO[1] - 24 + 0.5) * SR)
qa['s78_vs_old_shifted_after_bridge_dBFS'] = round(float(20 * np.log10(np.abs(s78[a7:] - ref[a7:]).max() + 1e-12)), 1)
qa['s78_vs_old_before_bridge_starts_n/a'] = 'bridge present from t 0'
film = np.concatenate([rd('audio-s1-test/mix-S1S2-J2-final.wav'), s45, s6, s78]) * db2(GAIN_DB)
assert len(film) % SPF == 0
# tpdip as FINAL2 (build/f2/tpdip.py)
t0, t1, rr, dd = 12.07, 12.16, 0.02, -0.3
g = np.ones(len(film)); a, b, n = int(t0 * SR), int(t1 * SR), int(rr * SR); kq = 10 ** (dd / 20)
ramp = 1 - (1 - kq) * (0.5 - 0.5 * np.cos(np.pi * np.arange(n) / n)); g[a - n:a] = ramp; g[a:b] = kq; g[b:b + n] = ramp[::-1]
film = film * g[:, None]
out = 'render/film-FINAL3.wav'; sf.write(out, film, SR, subtype='PCM_24')
# stems for QA: film-level music of the reel's last part
os.makedirs('build/f3', exist_ok=True)
np.save('build/f3/bridge_film.npy', mfs.astype(np.float32))
r_ = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
qa.update(frames=len(film) // SPF, seconds=len(film) / SR, I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r_)[-1]), TP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r_)[-1]),
          s6_start=(len(film) - N7 - N6) / SR, s78_start=(len(film) - N7) / SR, G21=round(G21, 2), Lbar=round(Lbar, 2), cuts=log)
json.dump(qa, open('build/f3/qa-audio.json', 'w'), indent=1); print(json.dumps(qa))
