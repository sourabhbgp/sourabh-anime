"""Reel 16 scene 4, round 7 = round 6 with 1.0 s of no voice after "Mummy..." (was 0.34): everything after it sits P = 20 frames later.  Run from sound/s4-r7: bash ../s6/run.sh build_s4_r7.py
r3 clock 22.167 s, r4's head trim out: 21.500 s = 645 frames. Takes are in ../s4-r6/takes. In the pause: room, piano, two needle clicks, his own small breath in (take m1-2, 0.58 to 0.93).
Piano: file 49.87 on, unbroken. Scene 5's hidden join leaves before the note at 67.98 and comes in 0.23 s before 78.41, which lands at 1.97 of scene 5 as now."""
import sys; sys.path.insert(0, "../s3"); H6 = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
import lib_r3; from lib_r3 import *
os.chdir(H6); P = 20 / 30; D = 4.0 + P; s = Scene("s4", 17.5 + D); T_ = "../s4-r6/takes/"; O_ = "../s4/takes/"; OLD = lambda n: sf.read(f"../s4/stems-r3/{n}.wav")[0]
PICK = json.load(open("plan.json"))                                   # parts [file start, file end, second (r3 clock)] of the five new lines
for k in ("ask", "aao", "breath-out"): y = OLD("line-" + k); s.lines[k] = np.vstack([y, np.zeros((s.N - len(y), 2))])
s.line("breath-in", T_ + "m1-2.mp3", [(.58, .93, 8.40)], -20, -.1, -18, 6000)
for k, L in PICK.items(): s.line(k, T_ + L["file"], [tuple(p) for p in L["parts"]], L["gain"], L["pan"], -18, None)
# ---- needles: r3's own clicks and places; the middle ones move off the words, and she stops knitting when she really asks
N = "../s2v5/src/fs-505487.mp3"
for i, (a, t, l) in enumerate([(10.570, 0.10, -22), (11.560, 0.52, -23), (21.435, 0.80, -24), (30.565, 5.30, -23), (52.330, 5.62, -24.5), (58.380, 6.30, -26), (84.570, 7.16, -26), (21.435, 8.02, -26), (11.560, 8.39, -27), (46.240, 10.12+P, -24), (54.160, 10.50+P, -25), (88.875, 13.92+D, -23), (90.375, 14.28+D, -24), (99.180, 14.70+D, -24), (55.540, 15.30+D, -23), (103.380, 15.76+D, -25)]):
    s.hit("needles", N, a - .012, a + .15, t - .012, l + 4, 1000 - 60 * (i % 3), 8000 - 600 * (i % 4), .5 if t < 5 or t > 15 + D else .4, -20, .002, .07, .015)
X = "../s4/src/"; Y = "../s3/src/"
s.hit("cushion", X + "fs-154785.mp3", .55, 1.38, 4.84, -21, 300, 3500, 0, -18, .22, .35, .1)
s.hit("cloth", Y + "fs-481075.mp3", 35.30, 35.95, 5.15, -21, 300, 6000, -.05, -20, .15, .25, .1)
s.hit("cloth", Y + "fs-850704.mp3", 2.30, 2.75, 11.61 + D, -17, 300, 6500, -.1, -20, .05, .18, .1)       # he straightens, with "Kuch nahi", not in the silence
s.hit("cushion-back", X + "fs-154785.mp3", 1.30, 1.90, 15.12 + D, -21, 300, 3500, -.3, -16, .05, .3, .1)
# ---- the air: r3's own to 6.7, then the same recordings run on, matched in level
s.bed("room", flat(ROOM0 + .3 + 13.6, s.N), -33, [(0, 0), (40, 0)])
b = band(load(X + "fs-854272.mp3", 10.0, 34.5), 1500, 6500); q = 20 * np.log10(np.sqrt(np.convolve(b ** 2, np.ones(4800) / 4800, "same")) + 1e-9); b *= db(-np.maximum(q - np.median(q[:int(19.5 * SR)]) - 5, 0) * .7)
s.bed("birds", b, -38, [(0, -8), (.05, 0), (3.6, 0), (5.2, -6), (7.2, -9), (11 + D/2, -10), (15 + D, -16), (16.4 + D, -60), (40, -60)], -.45)
s.bed("children", band(load("../s2v5/src/fs-634978.mp3", 24.0, 43.0), 250, 2200), -36, [(0, -10), (.05, 0), (3.4, 0), (4.5, -40), (4.6, -90), (40, -90)], -.55)
lib_r3.LEAVE, lib_r3.GO, lib_r3.Z5 = LEAVE + D - .23, 78.41 - .23, Z5 + D; lib_r3.DRAWN = [(0, -18), (6.8, -18), (7.15, -21), (17.3 + P, -21), (17.9 + P, -20), (16 + D, -20), (18.8 + D, -28), (20.8 + D, -28), (23.6 + D, -23), (60, -23)]
lm = long_music(Z5 + D + 16.9 + 4); s.mus = lm[:s.N].copy()
def own(new, old, a=6.4, b=6.9, back=False):                                      # r3's own sound before a, the new one after b, level matched where they meet
    i, j = round(a * SR), round(b * SR); g = np.sum(new[i:j] * old[i:j]) / np.sum(new[i:j] ** 2); w = np.clip((s.T - a) / (b - a), 0, 1)[:, None]; o = np.vstack([old, np.zeros((max(0, s.N - len(old)), 2))])[:s.N]
    print("   meets r3 at %.2f dB, corr %.4f" % (20 * np.log10(abs(g)), np.sum(new[i:j] * old[i:j]) / np.sqrt(np.sum(new[i:j] ** 2) * np.sum(old[i:j] ** 2)))); e = db(np.interp(s.T, [b, Z5 + D], [20 * np.log10(g), 0]))[:, None] if back else g; return o * (1 - w) + new * e * w, g
for k in ("room", "birds"): s.beds[k], _ = own(s.beds[k], OLD("bed-" + k))
s.beds["children"] = np.vstack([OLD("bed-children"), np.zeros((s.N, 2))])[:s.N]; s.mus, gm = own(s.mus, OLD("music"), back=True)      # the 1.3 dB between the two leveling ways is given back over 14 s, so scene 5 meets its own level
# ---- r4's head trim, on every stem
F = 1600; A, B = 6 * F, 20 * F; n = s.NE - B; t = np.arange(n) / SR; J = 1.233; ramp = lambda a, b: np.clip((t - a) / (b - a), 0, 1)[:, None]; w = ramp(.90, 1.10) * np.pi / 2
def fg(x): x = np.vstack([x, np.zeros((s.N - len(x), 2))]) if len(x) < s.N else x; return x[A:A + n] * ramp(0, .01) * (1 - ramp(1.10, J - .01)) + x[B:B + n] * (t >= 1.0)[:, None]
def bg(x): return x[:n] * np.cos(w) + x[B:B + n] * np.sin(w)
R = {**{"line-" + k: fg(v) for k, v in s.lines.items()}, **{"fx-" + k: fg(v) for k, v in s.fx.items()}, **{"bed-" + k: bg(v) for k, v in s.beds.items()}, "music": fg(s.mus)}
G = lambda p: sum(v for k, v in R.items() if k.startswith(p)); R.update(voice=G("line-"), effects=G("fx-"), room=G("bed-")); os.makedirs("stems", exist_ok=True)
for k, v in R.items(): sf.write(f"stems/{k}.wav", v.astype("float32"), SR, subtype="FLOAT")
def out(f, x): y = limit(x)[:n]; sf.write(f, np.round(np.clip(y, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24"); print(f, "len %.3f s %.1f frames, LUFS %.1f, peak before limiter %.1f" % (n / SR, n / F, I(y), 20 * np.log10(abs(x).max()))); return y
y = out("s4-r7.wav", R["voice"] + R["effects"] + R["room"] + R["music"]); out("s4-r7-nomusic.wav", R["voice"] + R["effects"] + R["room"])
o = sf.read("../s4/s4-r4.wav")[0]; k = round(5.6 * SR); print("same as r4 to 5.60 s: residual %.0f dB" % (20 * np.log10(np.abs(y[:k] - o[:k]).max() + 1e-9)))
z = round((Z5 + D) * SR); m5 = lm[z:z + round(20.9 * SR)] ; sf.write("stems/music-for-s5.wav", m5.astype("float32"), SR, subtype="FLOAT"); r5 = sf.read("../s5/stems-r3/music-with-4s-more.wav")[0]; i, j = round(4 * SR), round(16 * SR)
print("scene 5 piano, 4 to 16 s, new against the present one: level %.2f dB, corr %.5f" % (20 * np.log10(np.sum(m5[i:j] * r5[i:j]) / np.sum(r5[i:j] ** 2)), np.corrcoef(m5[i:j, 0], r5[i:j, 0])[0, 1]))

A6 = lambda f: sf.read("../s4-r6/" + f)[0]; p = round(P * SR); n6 = len(A6("s4-r6.wav")); d = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); a, b = round(7.18 * SR), round(7.55 * SR)
print("lines and effects against r6: before the pause %.0f dB, after it (0.667 s later) %.0f dB, themselves %.0f" % (d((R["voice"] + R["effects"])[:a] - (A6("stems/voice.wav") + A6("stems/effects.wav"))[:a]), d((R["voice"] + R["effects"])[b + p:n6 + p] - (A6("stems/voice.wav") + A6("stems/effects.wav"))[b:]), d(R["voice"])))
