"""Layer measures from stems-<V> (after the final gain (+0.9 since the 2 dB drop; was +3.6), before the limiter): momentary max (0.4 s) and integrated per window."""
import sys, numpy as np, soundfile as sf
sys.argv = sys.argv[:1] + ["A"] if len(sys.argv) < 2 else sys.argv
from scipy import signal
SR = 48000; V = sys.argv[1]; g = 10 ** (0.9 / 20)
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]; KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kp(x): return (signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x, axis=0), axis=0) ** 2).sum(1)
def mmax(x, a, b): y = kp(x[int(a*SR):int(b*SR)] * g); c = np.convolve(y, np.ones(int(.4*SR)) / int(.4*SR), "valid"); return -0.691 + 10*np.log10(c.max() + 1e-30)
def li(x, a, b): return -0.691 + 10*np.log10(kp(x[int(a*SR):int(b*SR)] * g).mean() + 1e-30)
S = {n: sf.read(f"stems-{V}/{n}.wav", always_2d=True)[0] for n in ["tape", "foley", "room", "music", "voices"]}
nv = S["tape"] - S["voices"]
for k, (n, f, a, b) in dict(flip=("foley", mmax, 0.5, 1.7), play=("foley", mmax, 1.65, 1.85), motor=("foley", li, 2.5, 18), motor_end=("foley", li, 21, 24),
                            room=("room", li, 0, 24), tape_no_voice_up=(None, li, 2.9, 3.0), tape_amb_hold=(None, li, 15.6, 17.0), tape_amb_face=(None, li, 19, 22), tape_amb_end=(None, li, 22.5, 24)).items():
    x = nv if n is None else S[n]; print(f"{k:16s} {f(x, a, b):6.1f}")
