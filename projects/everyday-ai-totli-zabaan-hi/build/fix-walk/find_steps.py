"""find the footfalls in FINAL5's audio (84 to 114 s) by matched filter with the four step sounds"""
import numpy as np, subprocess, json
from scipy.io import wavfile
from scipy.signal import fftconvolve
P = 'projects/everyday-ai-totli-zabaan-hi'
def rd(path, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss), '-t', str(t)] if ss is not None else []) + ['-i', path, '-vn', '-ac', '1', '-ar', '48000', '-f', 's16le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float64) / 32768
T0 = 84.0
x = rd(f'{P}/render/film-FINAL5.mp4', T0, 30)
res = {}
for k in 'abcd':
    s = rd(f'{P}/media/sfx/s4-s5/fx5-step-{k}.wav')
    i0 = np.argmax(np.abs(s) > 0.1 * np.abs(s).max()); s = s[max(0, i0 - 48):]   # template starts at the sound's onset
    s = s[:int(0.25 * 48000)]; s = np.pad(s, (0, int(0.25 * 48000) - len(s)))
    c = fftconvolve(x, s[::-1], 'valid')
    e = np.sqrt(fftconvolve(x * x, np.ones(len(s)), 'valid')) * np.linalg.norm(s) + 1e-9
    n = c / e
    res[k] = n
n = np.max(np.stack([np.abs(res[k]) for k in 'abcd']), 0)
who = np.argmax(np.stack([np.abs(res[k]) for k in 'abcd']), 0)
# peaks over 0.35, 0.3 s apart
pk = []
order = np.argsort(-n)
for i in order:
    if n[i] < 0.3: break
    if all(abs(i - j) > 0.3 * 48000 for j in pk): pk.append(i)
pk.sort()
out = [dict(t=round(T0 + (i + 48) / 48000, 4), score=round(float(n[i]), 3), snd='abcd'[who[i]]) for i in pk]
for o in out: print(o)
json.dump(out, open(f'{P}/build/fix-walk/steps-detected.json', 'w'), indent=1)
print('--- local peaks over 0.15 in 85..98')
from scipy.signal import find_peaks
p, _ = find_peaks(n, height=0.15, distance=int(0.2 * 48000))
for i in p:
    t = T0 + (i + 48) / 48000
    if 85 < t < 98: print(round(t, 3), round(float(n[i]), 3), 'abcd'[who[i]])
