"""Whisper (hi) on single syllables of fs-395198 dry and through the camcorder speaker band (as build_s6.speaker). Usage: baby_tapetest.py a:b ..."""
import sys, numpy as np, soundfile as sf, mlx_whisper
from scipy import signal
from indic_transliteration import sanscript as S
SR = 48000; x, _ = sf.read("../media/sfx/s6/src/fs-395198.wav"); x = x.mean(1) if x.ndim > 1 else x
def butter(x, f, kind, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x)
def peq(x, f0, gdb, q):
    a_ = 10 ** (gdb / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q)
    return signal.lfilter([1 + al * a_, -2 * np.cos(w), 1 - al * a_], [1 + al / a_, -2 * np.cos(w), 1 - al / a_], x)
def speaker(x):
    y = butter(butter(x, 320, "high"), 300, "high"); y = butter(y, 5000, "low", 4); y = peq(y, 850, 3, 1.4); y = peq(y, 2800, 2, 1); return peq(y, 180, -3, .8)
def hear(y):
    y = np.concatenate([np.zeros(SR // 3), y / np.abs(y).max() * .5, np.zeros(SR // 3)]); y = signal.resample_poly(y, 1, 3).astype(np.float32)
    r = mlx_whisper.transcribe(y, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False, temperature=0)
    return S.transliterate(r["text"].strip(), S.DEVANAGARI, S.ITRANS)[:24]
for arg in sys.argv[1:]:
    if arg.endswith(".wav"):
        y = sf.read(arg)[0]; print(f"{arg.split('/')[-1]:22s} dry={hear(y):24s} tape={hear(speaker(y))}"); continue
    a, b = map(float, arg.split(":")); y = x[int(a * SR):int(b * SR)]
    print(f"{arg:14s} dry={hear(y):24s} tape={hear(speaker(y))}")
# files: baby_tapetest.py file.wav -> whole file dry and through the speaker band
