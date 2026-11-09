"""ENDING3 audio (2026-11-09): render/film-FINAL5.wav with only the narrator ending replaced by the v4 CTA line (audio-s7/build_s78n_v4.py, N-v4-2).
FINAL5's tail is linear in the scene's pre-limiter stem (audio-s7/stems-n-N-short-3/pre-limiter.wav): film = g * pre(t - lag), scene t0 at FINAL5 frame 3569,
lag and g fitted here (fractional lag, residual about -49 dB). The same map is applied to the new pre-limiter stem (stems-n-v4-N-v4-2), joined to FINAL5 by an
equal-power-free (linear, the two are the same signal) 0.5 s crossfade at scene 37.6 to 38.1, before anything changes (new pre == old pre before 38.5).
The film gets longer by the extended end (scene total 50.2 s instead of 47.0). True-peak limiter at -1.2 dBTP as make_final5 only if needed.
Out: render/fix-ending/film-FINAL5-ending3.wav (PCM 24), build/fix-ending3/audio-report.json.
Run: /Users/sourabh/Desktop/sourabh-anime/.venv-voice/bin/python build/fix-ending3/ending3_audio.py (from the project)"""
import json, os, re, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..'); SR = 48000; FPS = 30
F5, _ = sf.read(f'{P}/render/film-FINAL5.wav', dtype='float64', always_2d=True)
OLD = sf.read(f'{P}/audio-s7/stems-n-N-short-3/pre-limiter.wav', dtype='float64', always_2d=True)[0]
NEW = sf.read(f'{P}/audio-s7/stems-n-v4-N-v4-2/pre-limiter.wav', dtype='float64', always_2d=True)[0]
TIM = json.load(open(f'{P}/audio-s7/scene78n-v4-timing.json'))
T0 = int(round(3569 / FPS * SR)); TOT = TIM['total']
def shift(x, d):                                    # delay x by d samples (fractional), via FFT on a padded copy
    n = len(x) + 4096; X = np.fft.rfft(np.pad(x, ((0, 4096), (0, 0))), axis=0); f = np.fft.rfftfreq(n)
    return np.fft.irfft(X * np.exp(-2j * np.pi * f * d)[:, None], n, axis=0)[:len(x)]
# fit: integer lag by correlation, then fractional, then gain (over scene 30 to 38.4, before anything changes)
a, b = int(30 * SR), int(38.4 * SR)
ref = F5[T0 + a - 2000:T0 + b + 2000, 0]; seg = OLD[a:b, 0]
c = np.correlate(ref, seg, 'valid'); L0 = int(np.argmax(c)) - 2000
best = None
for fr_ in np.arange(-1, 1.0001, 0.05):
    y = shift(OLD[a - 100:b + 100], L0 + fr_)[100:-100]; z = F5[T0 + a:T0 + b]
    g = (y * z).sum() / (y * y).sum(); r = 10 * np.log10(((z - g * y) ** 2).sum() / (z ** 2).sum())
    if best is None or r < best[0]: best = (r, L0 + fr_, g)
res_fit, LAG, G = best
def film_of(pre):
    y = shift(np.pad(pre, ((0, int(LAG) + 2), (0, 0))), LAG) * G; return y
old_f = film_of(OLD); new_f = film_of(NEW)
n_old_tail = len(F5) - T0
z = F5[T0:]; m = min(len(z), len(old_f))
chk = {k: round(float(10 * np.log10(((z[int(s * SR):int(e * SR)] - old_f[int(s * SR):int(e * SR)]) ** 2).sum() / (z[int(s * SR):int(e * SR)] ** 2).sum())), 1)
       for k, (s, e) in dict(before=(30, 38.4), narrator=(38.9, 45.6), fade=(45.8, 46.9)).items()}
# join: FINAL5 up to scene 37.6, crossfade to the new map 37.6..38.1, new after
XA, XB = 37.6, 38.1; ia, ib = T0 + int(XA * SR), T0 + int(XB * SR)
NFR = int(round((3569 / FPS + TOT) * FPS)); NS = NFR * SR // FPS          # new film length, frame aligned (picture = audio length)
out = np.zeros((NS, 2)); out[:ia] = F5[:ia]
w = np.linspace(0, 1, ib - ia)[:, None]
out[ia:ib] = F5[ia:ib] * (1 - w) + new_f[ia - T0:ib - T0] * w
k = min(NS - ib, len(new_f) - (ib - T0)); out[ib:ib + k] = new_f[ib - T0:ib - T0 + k]
xf_diff = float(20 * np.log10(np.abs(F5[ia:ib] - new_f[ia - T0:ib - T0]).max() + 1e-12))
tp = lambda x: float(20 * np.log10(np.abs(__import__('scipy.signal', fromlist=['resample_poly']).resample_poly(x, 4, 1, axis=0)).max() + 1e-12))
tp_tail = tp(out[ia:]); limited = False
if tp_tail > -1.2:
    limited = True; import tempfile
    with tempfile.TemporaryDirectory() as d:
        pre_s = ia - SR
        sf.write(f'{d}/i.wav', np.pad(out[pre_s:], ((0, SR // 10), (0, 0))).astype(np.float32), SR, subtype='FLOAT')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{d}/i.wav', '-af', f'aresample={SR*4},alimiter=limit={10**(-1.2/20):.4f}:attack=1:release=150:asc=1:level=0,aresample={SR}', '-c:a', 'pcm_f32le', f'{d}/o.wav'], check=True)
        o2 = sf.read(f'{d}/o.wav', dtype='float64', always_2d=True)[0]; out[ia:] = o2[SR:SR + NS - ia]
dst = f'{P}/render/fix-ending/film-FINAL5-ending3.wav'; sf.write(dst, out, SR, subtype='PCM_24')
fin = sf.read(dst, dtype='float64', always_2d=True)[0]
def eb(p, extra=[]):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + extra + ['-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return dict(I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), TP=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1]), LRA=float(re.findall(r'LRA:\s+(-?[\d.]+) LU', r)[-1]))
rep = dict(lag_samples=round(float(LAG), 3), gain_db=round(float(20 * np.log10(G)), 3), fit_residual_db=round(float(res_fit), 1), old_tail_rebuilt_vs_FINAL5_db=chk,
           join_scene=[XA, XB], join_film=[round(ia / SR, 3), round(ib / SR, 3)], join_new_vs_FINAL5_max_dbfs=round(xf_diff, 1),
           identical_to_FINAL5_before_s=round(ia / SR, 3), bit_identical_before_join=bool(np.array_equal(fin[:ia], F5[:ia]) or np.abs(fin[:ia] - F5[:ia]).max() < 2 ** -22),
           length_s=round(NS / SR, 4), frames=NFR, tail_true_peak_dbtp=round(tp_tail, 2), limiter_used=limited, wav=eb(dst), FINAL5_wav=eb(f'{P}/render/film-FINAL5.wav'),
           narrator_film=[round(3569 / FPS + TIM['narrator']['start'] + LAG / SR, 3), round(3569 / FPS + TIM['narrator']['end'] + LAG / SR, 3)],
           fade_film=[round(3569 / FPS + x, 3) for x in TIM['picture']['fade_to_black']])
json.dump(rep, open(f'{HERE}/audio-report.json', 'w'), indent=1); print(json.dumps(rep, indent=1))
