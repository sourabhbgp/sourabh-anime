"""Sound QA NEW1, part 1: music-only and voice-only on the film timeline for S1, S4 and both joins; per-line ratios.
Run: .venv-parler/bin/python projects/everyday-ai-totli-zabaan-hi/render/new1-qa/sound/a1_music.py"""
import json, os, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import lfilter
P = '/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'; Q = f'{P}/render/new1-qa/sound'
SR = 48000; J1, J2 = 28.4, 66.8; NT = int(round(149.6666667 * SR))
rd = lambda p: sf.read(p, dtype='float64', always_2d=True)[0]
db2 = lambda d: 10 ** (d / 20)
film = rd(f'{P}/build/new1/film-NEW1.wav')
# K weighting (BS.1770) biquads at 48 k
b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def kw(x): return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)
def lufs_win(x, a, b):
    """ungated loudness of x[a:b] (seconds), K weighted, stereo sum"""
    y = kw(x[int(a * SR):int(b * SR)]); return float(-0.691 + 10 * np.log10((y ** 2).mean(0).sum() + 1e-20))
def curve(x, step=0.1, win=0.4):
    y = kw(x) ** 2; e = y.sum(1); c = np.cumsum(np.concatenate([[0], e])); n = int(win * SR); h = int(step * SR)
    ts, vs = [], []
    for i in range(0, len(e) - n, h):
        ts.append((i + n / 2) / SR); vs.append(-0.691 + 10 * np.log10((c[i + n] - c[i]) / n + 1e-20))
    return np.array(ts), np.array(vs)
# ---------------- film-timeline stems
mus = np.zeros((NT, 2)); voi = np.zeros((NT, 2))
s1m = rd(f'{P}/audio-s1-light/stems-S1-L5/music.wav'); s1v = rd(f'{P}/audio-s1-light/stems-S1-L5/voices.wav')
L1 = int(J1 * SR); mus[:L1] += s1m[:L1]; voi[:L1] += s1v[:L1]
z = np.load(f'{P}/build/new1/cache/s1-tail.npz', allow_pickle=True)
a0 = int(27.6 * SR); mus[a0:a0 + len(z['add'])] += z['add']; mus[L1:L1 + len(z['tail'])] += z['tail']
g4 = db2(1.5 + 3.6); s4m = rd(f'{P}/audio-s4-light/stems-S4-L2/music.wav'); s4v = rd(f'{P}/audio-s4-light/stems-S4-L2/voices.wav')
L4 = int(38.4 * SR); mus[L1:L1 + L4] += s4m[:L4] * g4; voi[L1:L1 + L4] += s4v[:L4] * g4
# S4 continuation after J2 = film - s5clean*eq_in
s5 = rd(f'{P}/build/new1/cache/s5-clean.wav'); J2i = L1 + L4; nC = int(3.1 * SR)
t5 = np.arange(nC) / SR; fi = np.sin(np.pi / 2 * np.clip(t5 / 0.3, 0, 1))
cont = film[J2i:J2i + nC] - s5[:nC] * fi[:, None]
mus[J2i:J2i + nC] += cont
# sanity: S4 music fade-out in the film region before the join vs stem
print('S4 stem check (film vs s4 stems not separable, skip)')
# S5+ music: FINAL5 Wounded tail was removed, so S5 music after the fade ~0 (FINAL3 note). Keep S5 piece for a level curve.
sf.write(f'{Q}/music-S1S4-film.wav', mus[:int(72 * SR)], SR, subtype='FLOAT')
# ---------------- music curve around the joins (0.1 s steps, 0.4 s window) and 3 s short-term
out = {}
tm, vm = curve(mus[:int(72 * SR)]); tf_, vf = curve(film[:int(72 * SR)])
ts3, vs3 = curve(mus[:int(72 * SR)], 0.1, 3.0)
def table(a, b):
    k = (tm >= a) & (tm <= b); return [(round(float(t), 2), round(float(v), 1), round(float(w), 1)) for t, v, w in zip(tm[k], vm[k], vf[k])]
out['join1_music_vs_film_0p4'] = table(26.0, 32.0)
out['join2_music_vs_film_0p4'] = table(64.5, 70.5)
k = (ts3 >= 10) & (ts3 <= 71); out['music_short3_every0p5'] = [(round(float(t), 1), round(float(v), 1)) for t, v in zip(ts3[k][::5], vs3[k][::5])]
# ---------------- per line: voice LUFS vs music LUFS (same window), S1 and S4
TL = json.load(open(f'{P}/audio-s1-light/timing-L5.json'))
lines = [('S1 b1 Khana kyun', 0.18, 2.46), ('S1 m1 Be be bai', 5.96, 8.96), ('S1 b2 Ab kya chahiye', 8.81, 12.77),
         ('S1 b4 Kuch chahiye toh', 15.22, 17.71), ('S4 call', J1 + 18.66, J1 + 20.52), ('S4 sob/catch', J1 + 26.0, J1 + 26.5),
         ('S4 peak Be..ta part1', J1 + 26.8, J1 + 30.0), ('S4 peak part2', J1 + 30.0, J1 + 33.0), ('S4 peak part3', J1 + 33.0, J1 + 35.0)]
res = []
for name, a, b in lines:
    vl = lufs_win(voi, a, b); ml = lufs_win(mus, a, b); fl = lufs_win(film, a, b)
    res.append(dict(line=name, film=[round(a, 2), round(b, 2)], voice=round(vl, 1), music=round(ml, 1), over_music=round(vl - ml, 1), mix=round(fl, 1)))
out['lines'] = res
# music level in story windows
wins = [('S1 argument 0-12.8', 0, 12.8), ('S1 hurt hold 12.8-15.2', 12.8, 15.2), ('S1 under b4 15.22-17.71', 15.22, 17.71),
        ('S1 after b4 17.71-21.26', 17.71, 21.26), ('S1 latch to gone 21.26-23.3', 21.26, 23.3), ('S1 lone pats 23.3-25.4', 23.3, 25.4),
        ('S1 top view 25.4-27.6', 25.4, 27.6), ('S1 end fade 27.6-28.4', 27.6, 28.4), ('S4 time pass 28.4-31.6', 28.4, 31.6),
        ('S4 before swallow 31.6-50.5', 31.6, 50.5), ('S4 swallow shot 50.5-52.9', 50.5, 52.9), ('S4 cry 52.9-55.2', 52.9, 55.2),
        ('S4 peak 55.2-63.4', 55.2, 63.4), ('S4 after Beta 63.4-65.0', 63.4, 65.0), ('S4 end wide 65.0-66.8', 65.0, 66.8),
        ('over black 66.8-67.3', 66.8, 67.3), ('S5 rise 67.3-69.9', 67.3, 69.9)]
out['music_windows'] = [dict(win=n, music=round(lufs_win(mus, a, b), 1), mix=round(lufs_win(film, a, b), 1)) for n, a, b in wins]
# music stem level before entry (S1) and S4 before 22.1
out['S1_music_peak_before_12p8_dBFS'] = round(float(20 * np.log10(np.abs(mus[:int(12.8 * SR)]).max() + 1e-12)), 1)
out['S4_music_peak_28p4+3.2_to_50_dBFS'] = round(float(20 * np.log10(np.abs(mus[int(31.7 * SR):int(50.4 * SR)]).max() + 1e-12)), 1)
json.dump(out, open(f'{Q}/a1-music.json', 'w'), indent=1)
for k, v in out.items():
    if isinstance(v, list):
        print(k);
        for r in v: print('  ', r)
    else: print(k, v)
