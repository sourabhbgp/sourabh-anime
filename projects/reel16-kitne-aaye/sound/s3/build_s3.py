"""Reel 16 scene 3 "The first try", 13.6 s, no music. Plan: director/PLAN-S3-R3.md. Run from sound/s3:
uv run --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm python build_s3.py"""
from lib345 import *
os.chdir(HERE); s = Scene("s3", 13.6); T_ = "takes/"
s.line("jao", T_ + "papa-jao-5.mp3", [(.10, 1.75, 1.39)], -4, -.35, -9, 5500, ["PAPA Ab so jao,", "PAPA beta."])                        # from the door, 3 m, a little roomy
s.line("yawn", T_ + "papa-yawn-1.mp3", [(.08, .98, 3.50)], -11, -.25, -15, 6000, ["PAPA (yawn)"])
s.line("agar", T_ + "beta-agar-1.mp3", [(.15, 1.20, 4.25), (1.60, 3.45, 5.70)], -1.5, .12, -18, None, ["BETA Papa...", "BETA agar nahi hua toh?"])
s.line("aisa", T_ + "papa-aisa-4.mp3", [(.20, 2.10, 7.73)], -1.5, -.2, -17, None, ["PAPA Aisa sochte bhi nahi."])
s.line("tum", T_ + "papa-tum-2.mp3", [(.12, 1.45, 9.87)], -1.5, -.15, -17, None, ["PAPA Tum kar loge."])
s.hit("finger", "src/fs-850704.mp3", .52, 1.00, .44, -25, 1200, 8000, .1, -22, .06, .12, .1)
s.hit("book-drag", "src/fs-683413.mp3", .24, .74, 1.86, -17, 250, 7000, .05, -20, .05, .10, .1)
s.hit("chair", "src/fs-680571.mp3", 11.68, 12.08, 3.42, -24, 300, 5000, .05, -18, .06, .12)
s.hit("cloth", "src/fs-481075.mp3", 4.75, 5.35, 4.98, -25, 300, 6000, -.05, -20, .12, .25, .1)
s.hit("cloth", "src/fs-481075.mp3", 34.75, 35.28, 7.92, -24, 300, 6000, 0, -20, .12, .20, .1)
s.hit("book-shut", "src/fs-232167.mp3", 7.95, 8.32, 9.50, -23, 400, 6000, .1, -20, .13, .15, .1)
s.hit("book-shut", "src/fs-481075.mp3", 18.25, 18.45, 9.70, -23, 220, 2500, .1, -20, .02, .12)                                     # the soft cover settles: cloth on card, no knock
n = s.N + round(.3 * SR); pre = round(.3 * SR); r = flat(ROOM0, n); k = np.sin(np.clip(np.arange(n) / (.6 * SR), 0, 1) * np.pi / 2)       # from -0.30, full at +0.30
c = crickets(29.7, n); lead = {}
for nme, x, lev, p in (("room", r, -33, 0.), ("crickets", c, -42, .35)):
    y = pan(x / np.sqrt(np.mean(x ** 2)) * db(V0 + lev) * k, p); s.beds[nme] = y[pre:]; lead[nme] = y[:pre]
sf.write("s3-lead-in.wav", sum(lead.values()), SR, subtype="PCM_24")                                                                # the 0.30 s that lies under the end of scene 2
t2 = sf.read("../s2r3b/stems/room.wav")[0]; a = round((48.866667 - 29.8) * SR); q = round(.4 * SR); y = np.zeros((s.N, 2)); y[:q] = t2[a:a + q] * np.cos(np.linspace(0, np.pi / 2, q))[:, None]; s.beds["hall-tail-of-scene-2"] = y
s.write()
