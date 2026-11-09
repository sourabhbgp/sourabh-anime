"""the footfalls of Scene 5 in FINAL5 time. Source: audio-s4-s5/events-S4S5v10.json (film base, sample 0 = film 49.90), mapped through the
trims (FINAL N5-03 0.633 s, FINAL5 C4 1.367 s, C5 0.567 s) and checked against FINAL5's own audio: a matched filter with the very step
sound (fx5-step-a..d) within +-80 ms of the mapped time. Writes footfalls.json (FINAL5 seconds and frame of contact)."""
import json, subprocess, numpy as np
from scipy.signal import fftconvolve
P = 'projects/everyday-ai-totli-zabaan-hi'
def rd(path, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss), '-t', str(t)] if ss is not None else []) + ['-i', path, '-vn', '-ac', '1', '-ar', '48000', '-f', 's16le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float64) / 32768
ev = [e for e in json.load(open(f'{P}/audio-s4-s5/events-S4S5v10.json'))['events'] if 'rubber on tile' in e['what']]
def to_final5(t):                       # film (e6 base) -> FINAL5
    if t < 103.43: return t - 12.85
    if t < 104.07: return None          # FINAL trim
    u = t - 12.85 - 0.6333
    if u < 90.90: return u
    if u < 90.90 + 1.3667: return None  # C4
    u -= 1.3667
    if u < 91.5333: return u
    if u < 91.5333 + 0.5667: return None   # C5 (FINAL4 96.767 -> FINAL5 91.533)
    return u - 0.5667
T0 = 84.0; x = rd(f'{P}/render/film-FINAL5.mp4', T0, 16); SR = 48000
out = []
for e in ev:
    m = to_final5(e['t'])
    if m is None or not 84 < m < 99.5: out.append(dict(film=e['t'], final5=None, note='cut out of FINAL5')); continue
    s = rd(f'{P}/media/sfx/s4-s5/{e["file"].split("/")[-1]}')
    s = s[np.argmax(np.abs(s) > 0.1 * np.abs(s).max()):][:int(0.2 * SR)]   # from the onset of the sound
    i0 = int((m - 0.08 - T0) * SR); seg = x[i0:i0 + int(0.16 * SR) + len(s)]
    c = fftconvolve(seg, s[::-1], 'valid'); en = np.sqrt(fftconvolve(seg * seg, np.ones(len(s)), 'valid')) * np.linalg.norm(s) + 1e-12
    n = np.abs(c) / en; k = int(np.argmax(n)); t = T0 + (i0 + k) / SR
    out.append(dict(film=e['t'], snd=e['file'].split('/')[-1], mapped=round(m, 4), heard=round(t, 4), score=round(float(n[k]), 3),
                    final5=round(t, 4), frame=int(np.floor(t * 30 + 1e-6))))
for o in out: print(o)
json.dump(out, open(f'{P}/build/fix-walk/footfalls.json', 'w'), indent=1)
