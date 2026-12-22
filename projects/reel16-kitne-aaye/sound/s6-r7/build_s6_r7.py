"""Reel 16 scene 6, round 7 = s6-r6; only the piano before "Khud?" and the first 0.3 s of air are new. Scene 5 is 3.50 s longer now, so the piano comes in 3.50 s further on and steps back 3.50 s once, exactly on a struck note:
the C sharp chord at file 101.779 and the C sharp chord at 98.284 (4 beats earlier, 5 ms off). From 4.94 on the piano is r6's own, sample for sample, so the last chord and the stop at 16.75 stay. Run from sound/s6-r7: bash ../s6/run.sh build_s6_r7.py"""
import sys; sys.path.insert(0, "../s3"); D = __import__("os").getcwd()
from lib345 import *
import glob
os.chdir(D); assert not os.path.exists("s6-r7.wav"), "never overwrite"; O = "../s6-r6/stems/"; R = {f.split("/")[-1][:-4]: sf.read(f)[0] for f in glob.glob(O + "*.wav")}; NE = round(34 * SR); T = np.arange(NE) / SR; d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
# ---- the piano
STEP = round(3.5 * SR); r6 = R["music"].copy(); m5 = sf.read("../s4-r8/stems/music-for-s5.wav")[0][round(20.4 * SR):]; k = round(.45 * SR)
a, b = m5[:k, 0], r6[STEP:STEP + k, 0]; print("scene 5's piano against r6 3.50 s later: corr %.5f, level %.2f dB" % (a @ b / np.sqrt((a @ a) * (b @ b)), 20 * np.log10((a @ b) / (b @ b)))); g = (a @ b) / (b @ b)
i, j = round(4.86 * SR), round(4.94 * SR); pre = r6[STEP:STEP + j].copy() * np.interp(np.arange(j), [0, 4 * SR], [g, 1])[:, None]; w = np.linspace(0, 1, k)[:, None]; pre[:k] = m5[:k] * (1 - w) + pre[:k] * w
new = r6.copy(); th = np.linspace(0, np.pi / 2, j - i)[:, None]; new[:i] = pre[:i]; new[i:j] = pre[i:j] * np.cos(th) + r6[i:j] * np.sin(th); R["music"] = new
print("50 ms levels 4.5 to 5.5:", " ".join("%.0f" % d(new[round(t * SR):round((t + .05) * SR)]) for t in np.arange(4.5, 5.5, .05)))
# ---- the air: scene 5's own runs out over the cut (0 to 0.30), as before
i0 = np.sin((1 - np.clip((T - .15) / .3 + .5, 0, 1)) * np.pi / 2)[:, None]; tail = np.load("../s5-r4/check/tail.npy"); pad = lambda x: np.vstack([x, np.zeros((NE, 2))])[:NE]; rms = lambda x: np.sqrt(np.mean(x ** 2))
z = round(16.9 * SR); old = lambda x, lev: x / rms(x[:z]) * db(V0 + lev); rt = pan(old(flat(ROOM0 + .3 + 13.6 + 17.5, round(19.4 * SR)), -33)[z:], 0); ct = pan(old(crickets(1.0, round(17.9 * SR)), -42)[z:], .3)
for key, o, n in (("bed-room", rt, tail[:, :2]), ("bed-crickets", ct, tail[:, 2:])): q = R[key]; print(key, "old head found again: rest %.0f dB of %.0f" % (d(q[:480] - (pad(o) * i0)[:480]), d(q[:480]))); R[key] = q - pad(o) * i0 + pad(n) * i0
G = lambda p: sum(v for k, v in R.items() if k.startswith(p)); R.update(room=G("bed-")); V = R["voice"] + R["effects"] + R["room"]; p = np.zeros((SR, 2))
for n, x in (("s6-r7.wav", V + R["music"]), ("s6-r7-nomusic.wav", V)):
    y = limit(np.vstack([x, p]))[:NE]; y[-240:] *= np.linspace(1, 0, 240)[:, None]; sf.write(n, y, SR, subtype="PCM_24"); print(n, "%.2f s LUFS %.1f peak %.2f" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max())))
for k, x in R.items(): sf.write(f"stems/{k}.wav", x.astype("float32"), SR, subtype="FLOAT")
y, o = sf.read("s6-r7.wav")[0], sf.read("../s6-r6/s6-r6.wav")[0]; e = abs(y - o).max(1); print("after 5.00 s the biggest difference from r6: %.6f" % e[5 * SR:].max())
# the listening file with scenes 4 and 5: ../s5-r4/join_s4_s5_s6.py
