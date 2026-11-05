"""Mummy's "Bai.. bai.." for Scene 8 from existing Scene 4 material (no new credits). Writes media/voice/s7/picks/.
Pick: picks/mummy-s4-cry2.wav (take E3, -3.5 st) from CA s: its two bai tries with the breath between (not in the film so far).
M2: picks/mummy-s4-cry2b.wav (take M2, -2 st) from 1.55 s (breath in, a breathy first bai, then a voiced "bai!"). Breath after his line: smile-breath-4 / -5 (unused in the film)."""
import os, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); S4 = f"{H}/../media/voice/s4/picks"; O = f"{H}/../media/voice/s7/picks"; os.makedirs(O, exist_ok=True)
def cut(f, a, b=None, fa=0.04, fb=0.08):
    x, sr = sf.read(f"{S4}/{f}"); y = x[int(a * sr):int(b * sr) if b else None].copy()
    na, nb = int(fa * sr), int(fb * sr); y[:na] *= np.sin(np.linspace(0, np.pi / 2, na)) ** 2; y[-nb:] *= np.cos(np.linspace(0, np.pi / 2, nb)) ** 2
    return y, sr
CA = 1.42
for name, (f, a, b) in {"mummy-bai-E3": ("mummy-s4-cry2.wav", CA, None), "mummy-bai-M2": ("mummy-s4-cry2b.wav", 1.55, None)}.items():
    y, sr = cut(f, a, b); sf.write(f"{O}/{name}.wav", y, sr, subtype="FLOAT"); print(name, round(len(y) / sr, 2))
