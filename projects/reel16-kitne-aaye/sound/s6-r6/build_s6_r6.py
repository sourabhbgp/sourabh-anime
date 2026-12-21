"""Reel 16 scene 6, round 6 = s6-r5 with "Entrance hi toh hai." (w6-j3: new first half, the film's own "Subah baat karta hoon.") and a last piano note that dies by itself. Nothing else moves. 34.0 s.
Run from sound/s6-r6: bash ../s6/run.sh build_s6_r6.py . Everything else is stems-r5, untouched."""
import sys; sys.path.insert(0, "../s3"); D = __import__("os").getcwd()
from lib345 import *
from scipy.signal import butter, sosfiltfilt
os.chdir(D); assert not os.path.exists("s6-r6.wav"), "never overwrite"; s = Scene("s6", 34.0); N, NE, t = s.N, s.NE, s.T[:s.NE]; O = "../s6/stems-r5/"; rd = lambda n: sf.read(f"{O}{n}.wav")[0]
R = {n: rd(n) for n in ("line-kisne", "line-khud-diya", "line-khud", "line-subah", "fx-ball", "fx-her-breath", "fx-knees", "fx-roll", "fx-tick", "fx-vessel", "bed-birds", "bed-crickets", "bed-morning-air", "bed-room")}
s.line("exam", "../words-r2/picks/w6-j3-dry.wav", [(0, 2.74, 6.72)], -1.0, -.12, -19, None); new, old = s.lines["exam"][:NE], rd("line-exam")
w = np.clip((t - 8.27) / .06, 0, 1)[:, None]; R["line-exam"] = new * (1 - w) + old * w                                # the second half is the film's own, sample for sample; they meet in the pause
# ---- the last note. r5: the calculated ring falls only 4 dB a second and was then faded in 0.4 s. Now it keeps falling from 32.80 on, faster and darker, to nothing at 34.00
th = rd("music-theme"); f5 = np.interp(t, [0, 33.5, 33.99, 99], [1, 1, 0, 0]) ** 1.5; raw = th / np.maximum(f5, 1e-2)[:, None]; u = np.clip((t - 32.8) / 1.2, 0, 1)[:, None]
dark = sosfiltfilt(butter(1, 900, "low", fs=SR, output="sos"), raw, axis=0); th6 = np.where(u > 0, (raw * (1 - u) + dark * u) * db(-34 * u ** 1.4), th); th6 *= np.clip((33.97 - t) / .05, 0, 1)[:, None]
R["music-theme"] = th6; R["music"] = rd("music") - th + th6
G = lambda p: sum(v for k, v in R.items() if k.startswith(p)); R.update(voice=G("line-"), effects=G("fx-"), room=G("bed-")); V = R["voice"] + R["effects"] + R["room"]; pad = lambda x: np.vstack([x, np.zeros((N - NE, 2))])
for name, x in (("s6-r6.wav", V + R["music"]), ("s6-r6-nomusic.wav", V)):
    y = limit(pad(x))[:NE]; y[-240:] *= np.linspace(1, 0, 240)[:, None]; sf.write(name, y, SR, subtype="PCM_24"); print(name, "%.2f s LUFS %.1f peak %.2f" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max())))
for k, x in R.items(): sf.write(f"stems/{k}.wav", x.astype("float32"), SR, subtype="FLOAT")
y, o = sf.read("s6-r6.wav")[0], sf.read("../s6/s6-r5.wav")[0]; e = abs(y - o).max(1); d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); q = np.flatnonzero(e > 1e-4) / SR
print("differs from r5 only at", [(round(float(g[0]), 2), round(float(g[-1]), 2)) for g in np.split(q, np.flatnonzero(np.diff(q) > .5) + 1)]); a, b = round(9.6 * SR), round(32.7 * SR); print("biggest difference 0 to 6.6: %.6f, 8.6 to 32.7: %.6f" % (e[:round(6.6 * SR)].max(), e[round(8.6 * SR):b].max()))
L = lambda x: " ".join("%.0f" % d(x[round(q * SR):round((q + .1) * SR)]) for q in np.arange(32.3, 33.95, .1)); print("last note from 32.3, 0.1 s: old", L(th)); print("                           new", L(th6))
