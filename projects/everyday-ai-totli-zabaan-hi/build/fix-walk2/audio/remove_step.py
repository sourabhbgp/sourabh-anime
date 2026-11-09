"""walk3 audio: film-FINAL5.wav with the second footstep after the camcorder (FINAL5 96.817, cue s11 fx5-step-d) taken out.
The step is its own layer in the Scene 4/5 stems (audio-s4-s5/stems-S4S5v10/layer-s11.wav, step + its house room, film 112.14 on).
FINAL5's later chain (music F, final gains) changed the bed, so the mix is not rebuilt; instead the layer is fitted into FINAL5 itself
(per channel gain, sub-sample lag by least squares, quiet section: the limiters are idle) and subtracted. Everything outside the
layer's 0.76 s is FINAL5 sample for sample. Writes audio/film-FINAL5-walk3.wav (24 bit, as FINAL5) and audio/remove_step.json.
Run: .venv-parler/bin/python projects/everyday-ai-totli-zabaan-hi/build/fix-walk2/audio/remove_step.py"""
import os, json, numpy as np, soundfile as sf
from scipy import signal
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(os.path.dirname(H))); SR = 48000
F, _ = sf.read(f'{P}/render/film-FINAL5.wav', dtype='float64', always_2d=True)
S, _ = sf.read(f'{P}/audio-s4-s5/stems-S4S5v10/layer-s11.wav', dtype='float64', always_2d=True)
n = len(S); a0 = int(round(96.7173 * SR))
# coarse lag on the mono sum
best = max(((np.dot(S.sum(1), F[a0 + l:a0 + l + n].sum(1)) / np.sqrt(np.dot(S.sum(1), S.sum(1)) * np.dot(F[a0 + l:a0 + l + n].sum(1), F[a0 + l:a0 + l + n].sum(1))), l) for l in range(-4800, 4801)))
lag = best[1]
# fractional lag: shift S by d in [-1, 1] samples (FFT delay), per channel gain; pick the lowest residual
def shifted(x, d):
    N = len(x) + 64; k = np.fft.rfftfreq(N); X = np.fft.rfft(np.pad(x, ((0, 64), (0, 0))), axis=0)
    return np.fft.irfft(X * np.exp(-2j * np.pi * k * d)[:, None], n=N, axis=0)[:len(x)]
Y = F[a0 + lag:a0 + lag + n]
res = []
for d in np.linspace(-1, 1, 41):
    Sd = shifted(S, d); g = (Sd * Y).sum(0) / (Sd * Sd).sum(0); r = ((Y - Sd * g) ** 2).sum()
    res.append((r, d, g))
r, d, g = min(res, key=lambda t: t[0])
Sd = shifted(S, d) * g
# the layer's tail fades to zero by its own end; a 20 ms raised-cosine at both ends of the subtraction keeps it click free
w = np.ones(n); f = int(0.02 * SR); w[:f] = 0.5 - 0.5 * np.cos(np.pi * np.arange(f) / f); w[-f:] = w[:f][::-1]
O = F.copy(); O[a0 + lag:a0 + lag + n] -= Sd * w[:, None]
sf.write(f'{H}/film-FINAL5-walk3.wav', O, SR, subtype='PCM_24')
e = lambda z, a, b: float(10 * np.log10((z[int(a * SR):int(b * SR)] ** 2).mean() + 1e-20))
t0 = (a0 + lag) / SR
rep = dict(layer='layer-s11 (fx5-step-d, cue t 112.24)', start_s=round(t0, 5), lag_samples=int(lag), frac=round(float(d), 3), gain=[round(float(x), 4) for x in g],
           corr=round(float(best[0]), 4), residual_vs_window=round(float(10 * np.log10(r / (Y ** 2).sum())), 2),
           levels_dB_before_after={f'{a:.2f}-{b:.2f}': [round(e(F, a, b), 1), round(e(O, a, b), 1)] for a, b in [(96.3, 96.7), (96.7, 96.8), (96.8, 96.9), (96.9, 97.0), (97.0, 97.2), (97.2, 97.5)]},
           max_abs_change_outside=float(np.abs(np.delete(O - F, np.s_[a0 + lag:a0 + lag + n], 0)).max()))
json.dump(rep, open(f'{H}/remove_step.json', 'w'), indent=1); print(json.dumps(rep, indent=1))
