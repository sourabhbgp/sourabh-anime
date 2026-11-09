#!/usr/bin/env python3
"""UNCUT reference, Scenes 1 and 2: C17 audio with J1's breath fix only (her four Scene 2 breath layers br1, br1b, br2, br3 -7 dB),
no picture cut, nothing shifted. Same chain as build/s1s2_j1.py (C17 bus limiter, +3.8 dB, limiter 0.75); before 39.50 and after 45.50
copied sample for sample from mix-S1S2C17M8-final.wav. Writes audio-s1-test/mix-S1S2-C17breath-final.wav. Run with .venv-voice python."""
import os, subprocess, tempfile, json
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000; P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A = f"{P}/audio-s1-test"; ST = f"{A}/stems-S1S2C17M8"
S1, S2, NEND = int(39.5 * SR), int(45.5 * SR), int(round(49.9 * SR)); g = 10 ** (-7.0 / 20)
rd = lambda n: sf.read(f"{ST}/{n}.wav", dtype="float64", always_2d=True)[0]
def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        return sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)[0]
music, nomusic = rd("music"), rd("nomusic")
br = sum(rd(f"layer-s2-{k}") for k in ("br1", "br1b", "br2", "br3"))
nz = np.nonzero(np.abs(br).max(1) > 1e-6)[0]; span = (nz[0] / SR, nz[-1] / SR)
pre = nomusic - (1 - g) * br + music
lim = 10 ** (-2.4 / 20); pad = np.pad(pre, ((0, SR // 10), (0, 0)))
post = ff(pad, f"aresample={SR*4},alimiter=limit={lim:.4f}:attack=1:release=150:asc=1:level=0,aresample={SR}")
lag = int(np.argmax(signal.correlate(post[:SR, 0], pad[:SR, 0], "full", "fft")) - (SR - 1)); mix = post[max(lag, 0):max(lag, 0) + len(pre)]
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/m.wav", mix.astype(np.float32), SR, subtype="PCM_24")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/m.wav", "-af", "volume=3.8dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000",
                    "-c:a", "pcm_s24le", f"{d}/f.wav"], check=True)
    newf = sf.read(f"{d}/f.wav", dtype="int32", always_2d=True)[0]
orig = sf.read(f"{A}/mix-S1S2C17M8-final.wav", dtype="int32", always_2d=True)[0]
out = np.concatenate([orig[:S1], newf[S1:S2], orig[S2:NEND]])
lsb = lambda a, b: int(np.abs((a.astype(np.int64) - b) // 256).max())
print(json.dumps(dict(breath_span_s=[round(v, 2) for v in span], lag=lag, join39_lsb=lsb(newf[S1 - 4800:S1], orig[S1 - 4800:S1]), join45_lsb=lsb(newf[S2:S2 + 4800], orig[S2:S2 + 4800]),
                      chain_vs_orig_before_lsb=lsb(newf[:S1], orig[:S1]), len_s=len(out) / SR)))
sf.write(f"{A}/mix-S1S2-C17breath-final.wav", out, SR, subtype="PCM_24")
