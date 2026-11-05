"""FINAL3 audio checks (measures only). Run: ../../.venv-voice/bin/python build/f3/qa3.py"""
import sys, json, subprocess, tempfile; sys.path.insert(0, 'audio-s7')
import numpy as np, soundfile as sf
from scipy import signal
from s6lib import kp
SR = 48000; rd = lambda p: sf.read(p, dtype='float64', always_2d=True)[0]; db2 = lambda d: 10 ** (d / 20)
f3 = rd('render/film-FINAL3.wav'); f2 = rd('render/film-FINAL2.wav'); q = {}
d = np.abs(f3[:len(f2)] - f2[:len(f3)]).max(1); q['first_diff_vs_FINAL2_s'] = round(float(np.argmax(d > 10 ** (-100 / 20)) / SR), 3)
S6, S7 = 106.6, 130.6
d6 = np.abs(f3[int(S6 * SR):int(S7 * SR)] - f2[int(S6 * SR):int(S7 * SR)]).max(1); q['s6_first_diff_s_in_scene'] = round(float(np.argmax(d6 > 10 ** (-100 / 20)) / SR), 3)
def lu(x): return -0.691 + 10 * np.log10(kp(x).mean() + 1e-30)
def stc(x, w=3.0): n = int(w * SR); return -0.691 + 10 * np.log10(np.convolve(kp(x), np.ones(n) / n, 'valid') + 1e-30)
PH = lambda x: signal.sosfilt(signal.butter(2, 8000, 'low', fs=SR, output='sos'), signal.sosfilt(signal.butter(2, 500, 'high', fs=SR, output='sos'), x.mean(1)))
# music in film level: bridge (U clock, U 0 = film 106.6) + S6 stem before 21.4 + old S7 music shifted
b = np.load('build/f3/bridge_film.npy').astype(np.float64); N6 = int(24 * SR)
m6 = rd('audio-s6/stems-A/music.wav') * db2(2.2); n0 = int(round(21.4 * SR)); b[:n0] = m6[:n0]
m7 = rd('audio-s7/stems-n-N-short-3/music.wav') * db2(3.5); c7, n7 = int(round(7.3 * SR)), int(round(2.5 * SR)); m7 = np.concatenate([m7[:c7], m7[c7 + n7:]]); b[N6:] += m7[:len(b) - N6]
J = (21.0, 27.0)   # join window: S6 his face to S7 door, film 127.6-133.6
s = stc(b[int(J[0] * SR):int(J[1] * SR)])
q['join_window_film'] = [S6 + J[0], S6 + J[1]]; q['join_music_LUFS'] = round(lu(b[int(J[0] * SR):int(J[1] * SR)]), 1); q['join_music_ST_min_max'] = [round(s.min(), 1), round(s.max(), 1)]
q['join_music_lowest_100ms_dBFS'] = round(float(20 * np.log10(min(np.sqrt((b[i:i + 4800] ** 2).mean()) for i in range(int(J[0] * SR), int(J[1] * SR), 4800)))), 1)
q['bridge_S7_night_music_LUFS_S7_0_8.5'] = round(lu(b[N6:N6 + int(8.5 * SR)]), 1)
m45 = rd('audio-s4-s5/stems-S4S5v9/music.wav') * db2(4.9)
q['F2_dim_room_music_LUFS_96_98.5'] = round(lu(m45[int(46.1 * SR):int(48.6 * SR)]), 1)
q['phone_band_RMS_dB'] = dict(join=round(float(10 * np.log10((PH(b[int(J[0] * SR):int(J[1] * SR)]) ** 2).mean())), 1), F2_dim_room=round(float(10 * np.log10((PH(m45[int(46.1 * SR):int(48.6 * SR)]) ** 2).mean())), 1))
q['music_ST_by_film_s'] = {round(S6 + u, 1): round(float(stc(b[int((u - 1.5) * SR):int((u + 1.5) * SR)])[0]), 1) for u in np.arange(19, 39, 1.0)}
# full mix near the join and the crouch cut
q['mix_LUFS_join_window'] = round(lu(f3[int((S6 + J[0]) * SR):int((S6 + J[1]) * SR)]), 1)
hp = lambda x: signal.sosfilt(signal.butter(4, 6000, 'high', fs=SR, output='sos'), x.mean(1))
tc = S7 + 7.30; seg = hp(f3[int((tc - 1) * SR):int((tc + 1) * SR)]); e = 20 * np.log10(np.array([np.sqrt((seg[i:i + 480] ** 2).mean()) for i in range(0, len(seg) - 480, 480)]) + 1e-12)
q['s7_cut_hf_10ms_at_cut_vs_median_dB'] = round(float(e[95:106].max() - np.median(e)), 1)
# plug click: new mix minus bridge equals the old mix shifted?  (old t 10.0-10.6 -> new 7.5-8.1)
old78 = rd('audio-s7/scene78n-mix.wav'); new78 = f3[int(S7 * SR):] / db2(1.3)
a, z = int(7.5 * SR), int(8.1 * SR); oc = old78[a + n7:z + n7]
q['click_peak_old_new_dBFS'] = [round(float(20 * np.log10(np.abs(oc).max())), 2), round(float(20 * np.log10(np.abs(new78[a:z]).max())), 2)]
q['click_window_mix_minus_bridge_vs_old_dB'] = round(float(20 * np.log10(np.abs(new78[a:z] - b[N6 + a - 48:N6 + z - 48] / db2(1.3) - oc).max() + 1e-12)), 1)
# Scene 5 (FINAL3 film): top of Scene 5 = F2 99.0 -> local and the club
q['s5_note'] = 'F2 99.0 = FINAL3 %.2f' % (45.6667 + 49.1 - 0.5 - 0.5333 - 0.4)
def eb(p, ss=None, t=None):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + (['-ss', str(ss), '-t', str(t)] if ss is not None else []) + ['-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    import re; return dict(I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), TP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]))
q['wav'] = eb('render/film-FINAL3.wav'); q['wav_FINAL2'] = eb('render/film-FINAL2.wav')
for nm, a_, b_ in [('S5', 93.33, 106.6), ('S6', 106.6, 130.6), ('S78', 130.6, 175.1)]: q['wav_' + nm] = eb('render/film-FINAL3.wav', a_, b_ - a_); q['F2wav_' + nm] = eb('render/film-FINAL2.wav', a_, b_ - a_) if nm != 'S78' else eb('render/film-FINAL2.wav', 130.6, 47.0)
json.dump(q, open('build/f3/qa3.json', 'w'), indent=1)
for k, v in q.items(): print(k, v)
