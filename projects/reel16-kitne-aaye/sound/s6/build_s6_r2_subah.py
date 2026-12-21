"""s6-r2-subah.wav: s6-r1 with a new night door (S6-2, 9.20 to 14.40): no "So gaya", the turn at 0.15, two easy breaths 0.80 to 1.90. Spec: director/NIGHT-LINE-OPTIONS.md, option 1. bash run.sh build_s6_r2_subah.py [out folder]
Made from stems-r1/; every sample outside S6-2 is copied from s6-r1.wav. The room, crickets and piano stems are not touched, so nothing can dip where the words were."""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); O = sys.argv[1] if len(sys.argv) > 1 else "."; OUT = f"{O}/s6-r2-subah.wav"; ST = f"{O}/stems-r2-subah"; assert not os.path.exists(OUT) and not os.path.exists(ST), "never overwrite"
B, C = 9.20, 14.40; r = lambda k: sf.read(f"stems-r1/{k}.wav")[0]; r1 = sf.read("s6-r1.wav")[0]; N = len(r1)
# ---- "Subah.": the same take through the same chain and gain as in r1 (Scene.line), "So gaya" silenced BEFORE the room is added (the take is digitally silent between the words)
z = lambda q: pl.Meter(SR, block_size=.2).integrated_loudness(q)
y = np.zeros(N + SR); x = fade(load("takes/papa-sogaya-2.mp3", .07, 2.30), .005, .04); a = round((B + 2.42) * SR); y[a:a + len(x)] = x
y = filt(y, 85, "high"); y *= db(-20 - z(y)); y = tame(comp(y, -19), -6); g = V0 - 2.0 - z(pan(room(y, -16), -.12))
y[:round((B + 3.90) * SR)] = 0; line = (pan(room(y, -16), -.12) * db(g))[:N]
# ---- the boy behind the shut door
def norm(x, sec): n = round(sec * SR); return x / np.sqrt(np.convolve(x ** 2, np.ones(n) / n, "same").max())
def behind(ps, lev):
    y = np.zeros(N)
    for x, t in ps: i = round((B + t) * SR); y[i:i + len(x)] += x
    return pan(room(y * db(V0 + lev), -9), .3)
turn = behind([(norm(fade(band(load("src/fs-856380.mp3", 29.18, 29.76), 160, 3000), .05, .15), .03), .15)], -12)
def breath(a, L=.52, i=.2, o=.27):                                                       # a slice of a real sleeper, evened out (no snort bump), slow in and slow out
    x = band(load("src/fs-735296.mp3", a, a + .65), 260, 1100); e = np.sqrt(np.convolve(x ** 2, np.ones(4800) / 4800, "same")) + 1e-6; x = (x * (np.median(e) / e) ** .7)[:round(L * SR)]
    w = np.ones(len(x)); p, q = round(i * SR), round(o * SR); w[:p] = np.sin(np.linspace(0, np.pi / 2, p)) ** 2; w[-q:] = np.cos(np.linspace(0, np.pi / 2, q)) ** 2; return norm(x * w, .2)
air = behind([(breath(.55) * db(-1), .80), (breath(2.75) * db(1.5), 1.38)], -7.5)       # his breath in, his breath out, evened by the phone band; a little over r1's one breath
voice = r("voice") - r("line-sogaya") + line; fx = r("effects") - r("fx-turns-over") - r("fx-his-breath") + turn + air
m = limit(voice + fx + r("room") + r("music")); out = r1.copy(); w = slice(round(B * SR), round(C * SR)); out[w] = m[w]; sf.write(OUT, out, SR, subtype="PCM_24")
os.makedirs(ST)
for k, x in {"voice": voice, "effects": fx, "line-subah-night": line, "fx-turns-over": turn, "fx-his-breath": air}.items(): sf.write(f"{ST}/{k}.wav", x.astype("float32"), SR, subtype="FLOAT")
print(OUT, "%.2f s LUFS %.1f peak %.1f" % (N / SR, I(out), 20 * np.log10(abs(out).max())))
