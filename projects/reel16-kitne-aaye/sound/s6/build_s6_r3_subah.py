"""s6-r3-subah.wav: s6-r2-subah with the boy's breathing slowed: ONE easy breath out 0.95 to 1.75 of S6-2, Papa smiles, a SECOND from the same sleeper 2.95 to 3.75, over before "Subah." (4.07). bash run.sh build_s6_r3_subah.py [out folder] [level]
Natural speed. Turn and word are r2's stems; room, crickets and piano r1's, not touched. Every sample outside S6-2 (9.20 to 14.40) is copied from s6-r1.wav."""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); O = sys.argv[1] if len(sys.argv) > 1 else "."; LEV = float(sys.argv[2]) if len(sys.argv) > 2 else -11.5; OUT = f"{O}/s6-r3-subah.wav"; ST = f"{O}/stems-r3-subah"; assert not os.path.exists(OUT) and not os.path.exists(ST), "never overwrite"
B, C = 9.20, 14.40; r = lambda k: sf.read(f"stems-r1/{k}.wav")[0]; q = lambda k: sf.read(f"stems-r2-subah/{k}.wav")[0]; r1 = sf.read("s6-r1.wav")[0]; N = len(r1)
def breath(a, L=.80, i=.2, o=.5):                                                       # a slice out of one long breath out of a real sleeper, slow in, slower out; its loudest 0.2 s in the PHONE band sets the level
    x = band(load("src/fs-207116.mp3", a, a + L + .05), 200, 1100)[:round(L * SR)]; e = np.sqrt(np.convolve(x ** 2, np.ones(4800) / 4800, "same")) + 1e-6; x = x * (np.median(e) / e) ** .5
    w = np.ones(len(x)); p, k = round(i * SR), round(o * SR); w[:p] = np.sin(np.linspace(0, np.pi / 2, p)) ** 2; w[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 2; x = x * w; y = band(x, 300, 3800, 4); return x / np.sqrt(np.convolve(y ** 2, np.ones(9600) / 9600, "same").max())
y = np.zeros(N)
for a, t in ((2.2, .95), (7.3, 2.95)): x = breath(a); i = round((B + t) * SR); y[i:i + len(x)] += x
air = pan(room(y * db(V0 + LEV), -9), .3); voice = q("voice"); fx = q("effects") - q("fx-his-breath") + air
m = limit(voice + fx + r("room") + r("music")); out = r1.copy(); w = slice(round(B * SR), round(C * SR)); out[w] = m[w]; sf.write(OUT, out, SR, subtype="PCM_24"); os.makedirs(ST)
for k, x in {"voice": voice, "effects": fx, "line-subah-night": q("line-subah-night"), "fx-turns-over": q("fx-turns-over"), "fx-his-breath": air}.items(): sf.write(f"{ST}/{k}.wav", x.astype("float32"), SR, subtype="FLOAT")
print(OUT, "%.2f s LUFS %.1f peak %.1f" % (N / SR, I(out), 20 * np.log10(abs(out).max())))
