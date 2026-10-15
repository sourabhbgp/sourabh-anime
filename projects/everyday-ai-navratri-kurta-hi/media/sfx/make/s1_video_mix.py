"""S1 video audio: media/voice/s1-mix.wav (voice + festival bed, approved, left untouched) plus a soft cloth whoosh
for the whip pan from the shoes to the reveal. Writes video/assets/audio/mix.wav.
The whoosh is our own synthesized sound (pink noise, band 250 Hz to 3.5 kHz, a sweep up and back), onset-aligned to
the whip's first frame. Usage: .venv-parler/bin/python media/sfx/make/s1_video_mix.py [whip_start] [whip_dur] [lu_under]"""
import sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
R = Path(__file__).resolve().parents[3]
whip_t = float(sys.argv[1]) if len(sys.argv) > 1 else 0.80
whip_d = float(sys.argv[2]) if len(sys.argv) > 2 else 0.20
under = float(sys.argv[3]) if len(sys.argv) > 3 else 13.0     # LU under the speech reference (-20 LUFS track)
sr, x = wavfile.read(R / "media/voice/s1-mix.wav")
x = x.astype(np.float64) / (32768.0 if x.dtype == np.int16 else 1.0)
rng = np.random.default_rng(7)
L = int((whip_d + 0.25) * sr)
w = rng.standard_normal((L, 2))
f = np.fft.rfft(w, axis=0); fr = np.fft.rfftfreq(L, 1 / sr); f[1:] /= np.sqrt(fr[1:, None]); w = np.fft.irfft(f, L, axis=0)
u = np.arange(L) / sr
# a swept band: brighter at the middle of the whip (cloth passing close), duller at the ends
lo = butter(2, [250, 1200], "bandpass", fs=sr, output="sos"); hi = butter(2, [1200, 3500], "bandpass", fs=sr, output="sos")
peak = whip_d * 0.55
env = np.where(u < peak, (u / peak) ** 2, np.exp(-(u - peak) / 0.09))
bright = np.exp(-((u - peak) / (whip_d * 0.35)) ** 2)
y = sosfilt(lo, w, axis=0) * env[:, None] + 0.7 * sosfilt(hi, w, axis=0) * (env * bright)[:, None]
pan = np.clip(0.5 + 0.12 * np.sin(np.pi * u / whip_d), 0, 1)   # tiny movement, centred
y[:, 0] *= np.sqrt(1 - pan) * np.sqrt(2); y[:, 1] *= np.sqrt(pan) * np.sqrt(2)
# level: RMS loudness of the whoosh body set to (speech ref - under); speech ref = -20 LUFS (s1-timing.json)
body = y[int(0.6 * peak * sr):int((peak + 0.08) * sr)]
cur = 20 * np.log10(np.sqrt((body ** 2).mean()) + 1e-12) - 0.691 + 3
y *= 10 ** (((-20 - under) - cur) / 20)
a = int(whip_t * sr); out = x.copy(); n = min(L, len(out) - a); out[a:a + n] += y[:n]
pk = np.abs(out).max(); print(f"whoosh at {whip_t}s, {whip_d}s, ~{under} LU under speech; mix peak {20*np.log10(pk):.1f} dBFS")
if pk > 0.97: out *= 0.97 / pk
dst = R / "video/assets/audio/mix.wav"; dst.parent.mkdir(parents=True, exist_ok=True)
wavfile.write(dst, sr, (out * 32767).astype(np.int16)); print(dst)
