"""Round 4: s4-r3.wav with 20 frames (0.667 s) of dead air out of the head; nothing re-voiced or re-mixed. Run from sound/s4, packages as ../s3/build_s3.py
Voice and needles: first 6 frames out (0.000 to 0.200, with the one needle in them), 14 frames out of the wait after "Mummy..." (scene r3 1.200 to 1.667).
Room, birds, children: run on unbroken from scene 3 and cross over once (0.90 to 1.10) to their place 20 frames later. From JOIN on it is s4-r3.wav, sample for sample."""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s4"); assert not os.path.exists("s4-r4.wav"), "never overwrite"
F = 1600; A, B = 6 * F, 20 * F; rd = lambda n: sf.read(n)[0]; st = lambda n: rd(f"stems-r3/{n}.wav")
r3 = rd("s4-r3.wav"); fg, bed = st("voice") + st("effects"), st("room"); n = len(r3) - B; JOIN = round(1.233 * SR); t = np.arange(n) / SR
ramp = lambda a, b: np.clip((t - a) / (b - a), 0, 1)[:, None]
a = np.vstack([fg[A:], np.zeros((A, 2))])[:n] * ramp(0, .01) * (1 - ramp(1.10, JOIN / SR - .01))      # "Mummy...", its needles and room tail, gone before the question
b = fg[B:] * (t >= 1.0)[:, None]                                                                       # silence (under -100 dB) there: the question starts at 1.23
w = ramp(.90, 1.10) * np.pi / 2; x = a + b + bed[:n] * np.cos(w) + bed[B:] * np.sin(w)
y = limit(x[:round(1.6 * SR)]); print("step to the r3 samples at JOIN, dB:", 20 * np.log10(np.abs(y[JOIN - 200:JOIN + 200] - r3[B + JOIN - 200:B + JOIN + 200]).max() + 1e-12))
o = np.vstack([y[:JOIN], r3[B + JOIN:]]); assert len(o) == n
sf.write("s4-r4.wav", np.round(np.clip(o, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24"); print("len %.4f s, %d frames, LUFS %.2f (r3 %.2f)" % (n / SR, n // F, I(o), I(r3)))
