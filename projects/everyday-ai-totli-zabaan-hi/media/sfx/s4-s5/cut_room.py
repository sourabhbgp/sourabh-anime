"""Room stems for Scenes 4 and 5, no loops. fan-air-s4s5: continues Scene 1 and 2's fan file from film 49.90 (same samples, so the join is
the same room), then runs the same file backwards from a 0.3 s pivot to last past Scene 5 (the trick fan-air-s1s3 already uses).
Run with .venv-voice/bin/python from this folder."""
import numpy as np, soundfile as sf
SR = 48000; x, sr = sf.read("../s2-s3/fan-air-s1s3-long.wav", dtype="float64", always_2d=True); assert sr == SR; x = x[:, 0]
a = x[int(49.9 * SR):]; need = int(66 * SR); n = int(0.3 * SR); r = np.sin(np.linspace(0, np.pi / 2, n))
b = a[::-1].copy(); y = a.copy(); y[-n:] = y[-n:] * r[::-1] + b[:n] * r; y = np.concatenate([y, b[n:]])
if len(y) < need:
    c = x[:need - len(y) + n][::-1] if False else x[int(10 * SR):int(10 * SR) + need - len(y) + n]
    y[-n:] = y[-n:] * r[::-1] + c[:n] * r; y = np.concatenate([y, c[n:]])
sf.write("fan-air-s4s5.wav", y[:need], SR, subtype="PCM_16"); print(len(y) / SR)
