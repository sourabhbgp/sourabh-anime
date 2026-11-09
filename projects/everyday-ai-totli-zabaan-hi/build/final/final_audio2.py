#!/usr/bin/env python3
"""film-FINAL2 audio (2026-11-06): final_audio.py without the MED press-1 excision (both presses play); all other cuts, the dip and +1.3 dB as before.
Run: ../../.venv-voice/bin/python build/final/final_audio2.py FINAL
Old doc: film-FINAL / film-UNCUT audio: scene mixes joined end to end (sample to sample), S4-5 excisions as build/final/edl.py, then +1.3 dB (QA fault 5).
Run from the project: ../../.venv-voice/bin/python build/final/final_audio.py FINAL|UNCUT"""
import sys, json, re, subprocess, os
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from edl import *
CUTS_S45 = [c for c in CUTS_S45 if not c[0].startswith('MED')]
SR = 48000; SPF = 1600; MODE = sys.argv[1]; GAIN_DB = 1.3
rd = lambda p: sf.read(p, dtype='float64', always_2d=True)[0]
s12 = rd('audio-s1-test/mix-S1S2-J2-final.wav' if MODE == 'FINAL' else 'audio-s1-test/mix-S1S2-C17breath-final.wav')
s45 = rd('audio-s4-s5/mix-film-F2-final.wav')[int(round(49.9 * SR)):]; assert len(s45) == 1890 * SPF
s6 = rd('audio-s6/scene6-mix.wav'); s78 = rd('audio-s7/scene78n-mix.wav')
def excise(x, c, n, xf):
    h = int(xf * SR) // 2; th = (np.arange(2 * h) + .5) / (2 * h) * np.pi / 2
    mid = x[c - h:c + h] * np.cos(th)[:, None] + x[c + n - h:c + n + h] * np.sin(th)[:, None]
    return np.concatenate([x[:c - h], mid, x[c + n + h:]])
log = []
if MODE == 'FINAL':
    ops = [(A * SPF, (B - A) * SPF, xf, nm) for nm, A, B, k, xf in CUTS_S45] + [(int(round(DIP_S45['audio_t'] * SR)), (DIP_S45['f1'] - DIP_S45['f0'] - len(DIP_S45['keep'])) * SPF, DIP_S45['xf'], 'dip')]
    for c, n, xf, nm in sorted(ops, reverse=True):
        st = float(np.abs(np.diff(s45[c - 200:c + 200], axis=0)).max())
        s45 = excise(s45, c, n, xf); log.append(dict(cut=nm, local_s=round(c / SR, 3), len_s=round(n / SR, 3)))
film = np.concatenate([s12, s45, s6, s78]) * 10 ** (GAIN_DB / 20)
assert len(film) % SPF == 0
out = 'render/film-FINAL2.wav'; assert MODE == 'FINAL'; sf.write(out, film, SR, subtype='PCM_24')
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
print(json.dumps(dict(mode=MODE, frames=len(film) // SPF, seconds=len(film) / SR, scenes_s=[len(s12) / SR, len(s45) / SR, len(s6) / SR, len(s78) / SR],
                      I=I, TP=tp, sample_peak_dB=round(20 * np.log10(np.abs(film).max()), 2), cuts=log)))
