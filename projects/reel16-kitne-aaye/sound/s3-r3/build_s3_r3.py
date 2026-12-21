"""Reel 16 scene 3, round 3: s3-r2 with "Papa... agar entrance mein fail ho gaya toh?" (w3-1). Run from sound/s3-r3: bash ../s6/run.sh build_s3_r3.py
The film's own stems (../s3/stems-r2), opened by S = 18 frames after his question: Papa's two lines, shawl, book, room and crickets come exactly S later. 14.200 s = 426 frames.
Room and crickets change from "now" to "S later" under his question (crossfade), so they still run on into scene 4 as before. No music in this scene."""
import sys; sys.path.insert(0, "../s3"); D = __import__("os").getcwd()
from lib345 import *
os.chdir(D); assert not os.path.exists("s3-r3.wav"), "never overwrite"; S = 18 / 30; s = Scene("s3", 13.6 + S); O = "../s3/stems-r2/"; k = round(S * SR); n0 = round(13.6 * SR)
def now(x): y = np.zeros((s.N, 2)); y[:len(x)] = x; return y
def later(x): y = np.zeros((s.N, 2)); y[k:k + len(x)] = x; return y
rd = lambda n: sf.read(f"{O}{n}.wav")[0]; w = np.clip((s.T - 6.30) / .8, 0, 1)[:, None] * np.pi / 2
for n in ("jao", "yawn"): s.lines[n] = now(rd("line-" + n))
for n in ("aisa", "tum"): s.lines[n] = later(rd("line-" + n))
s.line("agar", "../words-r2/takes/w3-1.mp3", [(.15, 4.02, 4.26)], -1.5, .12, -18, None)                # one piece: the wait after "Papa..." is the take's own, uncut
for n in ("finger", "book-drag", "chair"): s.fx[n] = now(rd("fx-" + n))
c = rd("fx-cloth"); m = round(6.5 * SR); a, b = c.copy(), c.copy(); a[m:] = 0; b[:m] = 0; s.fx["cloth"] = now(a) + later(b); s.fx["book-shut"] = later(rd("fx-book-shut"))
for n in ("room", "crickets"): x = rd("bed-" + n); s.beds[n] = now(x) * np.cos(w) + later(x) * np.sin(w)
s.beds["hall-tail-of-scene-2"] = now(rd("bed-hall-tail-of-scene-2"))
V, F, B = (sum(q.values()) for q in (s.lines, s.fx, s.beds))
for f in ("s3-r3.wav", "s3-r3-nomusic.wav"): y = limit(V + F + B)[:s.NE]; sf.write(f, np.round(np.clip(y, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24")
print("len %.3f s %.1f frames, LUFS %.1f, peak %.2f" % (len(y) / SR, len(y) / 1600, I(y), 20 * np.log10(abs(y).max())))
for n, x in {"voice": V, "effects": F, "room": B, **{"line-" + a: b for a, b in s.lines.items()}, **{"fx-" + a: b for a, b in s.fx.items()}, **{"bed-" + a: b for a, b in s.beds.items()}}.items(): sf.write(f"stems/{n}.wav", x[:s.NE].astype("float32"), SR, subtype="FLOAT")
o = sf.read("../s3/s3-r2.wav")[0]; d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); i, j = round(4.2 * SR), round(8.1 * SR); print("same as s3-r2: to 4.20 %.0f dB, from 8.10 (S later) %.0f dB; the scene itself %.0f" % (d(y[:i] - o[:i]), d(y[j + 0:][:n0 + k - j] - o[j - k:]), d(o)))
