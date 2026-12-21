"""film-end-listen.wav: last 20 s of hook-to-s5-r3.mp4 into s6-<v>.wav. s5-r3 fades to zero in its last 2 ms; those are rebuilt from its stems, so nothing dips at the cut. bash run.sh join_s6.py <v> <out>"""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); v, out = sys.argv[1:3]; assert not os.path.exists(out)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "../../video/join/hook-to-s5-r3.mp4", "-vn", "-ac", "2", "-ar", str(SR), "-f", "f64le", "-"], capture_output=True, check=True).stdout; a = np.frombuffer(raw, "<f8").reshape(-1, 2)
s5 = sf.read("../s5/s5-r3.wav")[0]; n = round(96.2 * SR); m = lambda x: x.mean(1); ref = m(s5[-4 * SR:-2 * SR]); g = m(a[n - 4 * SR - 4800:n - 2 * SR + 4800]); c = np.correlate(g, ref[:SR], "valid") if False else np.array([np.dot(g[4800 + k:4800 + k + SR], ref[:SR]) for k in range(-3000, 3000)]); off = int(c.argmax()) - 3000
print("video sound", len(a) / SR, "s; scene 5 sits", off, "samples from 96.20, match %.4f" % (c.max() / np.sqrt((ref[:SR] ** 2).sum() * (g[4800 + off:4800 + off + SR] ** 2).sum())))
st = sum(sf.read(f"../s5/stems-r3/{k}.wav")[0] for k in ("voice", "effects", "room", "music")); e = n + off; a = a[:e].copy(); k = 960; f = np.linspace(0, 1, k // 2)[:, None]; r = st[-k:]; print("stems vs s5-r3 before its fade: %.6f" % abs(st[-4800:-200] - s5[-4800:-200]).max())
a[-k:-k // 2] = a[-k:-k // 2] * (1 - f) + r[:k // 2] * f; a[-k // 2:] = r[k // 2:]
y = np.vstack([a[-20 * SR:], sf.read(f"s6-{v}.wav")[0]]); sf.write(out, y, SR, subtype="PCM_24"); t = 20 * SR; q = np.abs(np.diff(y[t - 2400:t + 2400], axis=0)).max(1); d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
print(out, "%.2f s LUFS %.1f peak %.1f | join step %.6f, usual %.6f | 0.1 s levels" % (len(y) / SR, I(y), 20 * np.log10(abs(y).max()), q[2399], np.percentile(q, 99)), [round(float(d(y[t + i * 4800:t + (i + 1) * 4800])), 1) for i in range(-6, 7)])
