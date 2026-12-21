"""Reel 16, the push hook: 4.80 s + 0.20 s of silence, then 6 s of the film from the "100 din pehle" shot (film 4.60, the first frame without the phone). bash ../s6/run.sh build_push.py [tag]
Voices and room as scene 5 (../s3/lib345.py); film gain 1.34 dB; peak -1.5 dBTP. Never overwrites: give a new tag."""
import sys; sys.path.insert(0, "../s3"); D = __import__("os").getcwd(); TAG = sys.argv[1] if len(sys.argv) > 1 else "r1"; sys.argv = sys.argv[:1]
from lib345 import *
K = os.environ.get; PRE = K("PRE", ""); BT = K("BT", "takes/beta-2.mp3"); BA = float(K("BA", ".18")); SIS = K("SIS", "118"); CHAIR = float(K("CHAIR", "-7")); SHOVE = float(K("SHOVE", "-2")); FEET = float(K("FEET", "0"))
os.chdir(D); assert not os.path.exists(f"{PRE}hook-push-{TAG}.wav"), "never overwrite"; L, GAP, AFTER = 4.8, .2, 6.0; GAIN = 1.3395
s = Scene("push", L); T = "takes/"; R = "src/"; C3 = "../s3/src/"; C6 = "../s6/src/"; END = float(K("END", "1.24")); SH = float(K("SH", "1.21")); PUSH = 1.45; LAND = float(K("LAND", "1.90")); CL = LAND + .13; PAPER = 4.60; OFF = PAPER - 4.0
s.line("sister", "stems-src/sis-3-t" + SIS + ".wav", [(.03, .03 + END, 0.0)], -2.8, .16, -18, None); s.lines["sister"] *= np.clip((END + .03 - s.T) / .06, 0, 1)[:, None]      # her "over" is torn off by the arm
s.line("beta", BT, [(BA, 1.20, SH - .05)], -1.3, -.14, -17, None)
s.line("her-breath", T + "sisb-1.mp3", [(2.24, 2.70, 2.64)], -13, .12, -18, None)
s.line("his-breath", T + "beta-saans-3.mp3" if os.path.exists(T + "beta-saans-3.mp3") else "../s5/takes/beta-saans-3.mp3", [(3.02, 3.85, 3.72)], -15, -.06, -20, 7500)
# cloth: two pulls on his sleeve, then her hand torn off it
s.hit("cloth", C3 + "fs-481075.mp3", 35.30, 35.70, .06, -19, 300, 6000, .1, -18, .05, .15, .1); s.hit("cloth", C3 + "fs-481075.mp3", 4.75, 5.15, .58, -18, 300, 6000, .1, -18, .06, .18, .1)
s.hit("tear", C3 + "fs-850704.mp3", 2.30, 2.75, SH + .02, -16, 300, 7000, .05, -18, .02, .14, .06)
# r6, the shove (picture: snap 1.20, push 1.45, landed 1.80): the chair scrapes short as he turns; cloth and palm, firm and low, no slap; her feet slip
s.hit("chair", R + "fs-871017.mp3", .13, .44, SH + .02, CHAIR, 120, 1500, -.15, -14, .02, .08)
s.hit("shove", R + "fs-789041.mp3", 3.86, 4.16, PUSH - .02, SHOVE, 70, 1000, .02, -18, .004, .10); s.hit("shove", C6 + "fs-496187.mp3", .05, .30, PUSH, SHOVE - 4, 70, 900, .02, -18, .004, .08)
s.hit("feet", R + "fs-641386.mp3", 1.80, 2.18, 1.54, -13 + FEET, 200, 1800, .12, -14, .03, .10); s.hit("feet", R + "fs-197404.mp3", .46, .80, 1.60, -17 + FEET, 300, 2500, .12, -14, .03, .12)
# she lands sitting, on her hands: a soft small body, cloth round it, no crack
s.hit("land", C6 + "fs-496187.mp3", .05, .32, LAND, -1, 70, 1400, .1, -13, .004, .10); s.hit("land", C3 + "fs-481075.mp3", 34.75, 35.10, LAND - .04, -12, 250, 4000, .1, -16, .03, .15, .08)
# ---- the thali: four recordings of one round steel tray; the strike keeps its own ring, let out slower (first 0.16 s 7.5 dB per 0.1 s given back, then 3.6)
EARLY = 75
def tray(n, rate=1.0, slow=0., d=1.25):
    x = load(R + f"fs-{n}.mp3", 0, 1.5); i = np.arange(0, len(x) - 1, rate); x = np.interp(i, np.arange(len(x)), x); x = filt(x, 180, "high")[:round(d * SR)]; t = np.arange(len(x)) / SR
    pk = np.sqrt(np.convolve(x ** 2, np.ones(1440) / 1440, "same").max()); y = x / pk * db(np.clip(t - .02, 0, .16) * EARLY + np.clip(t - .18, 0, 1.0) * slow); y[-4800:] *= np.linspace(1, 0, 4800); return y
def lay(k, x, t, lev, p): s.fx[k] = s.fx.get(k, 0) + pan(room(s.put(x * db(V0 + lev), t), -12), p)
lay("thali", tray(820061, 1.0, 36), CL, 0, .08); lay("thali", tray(820062, 1.0, 36), CL, -3, .08)      # one strike and its ring; bounces made it a drum (clang_ab.py)
# the thali bus: pressed gently by itself, so that the loudest thing needs no limiter that would duck the room
TH = 10 ** (-1.75 / 20) / db(GAIN); X = s.fx["thali"]; s.fx["thali"] = TH * np.tanh(X / abs(X).max() * db(8)) / np.tanh(db(8))
# ---- the ball: one small bounce, then it rolls off
s.hit("ball", C6 + "fs-394355.mp3", 3.54, 3.64, 2.29, -8, 250, 5000, .35, -14, .002, .05); s.hit("ball", C6 + "fs-394355.mp3", 4.22, 4.30, 2.53, -13, 250, 5000, .45, -14, .002, .04)
s.hit("roll", C6 + "fs-579680.mp3", .60, 1.45, 2.57, -17, 200, 4500, .55, -12, .06, .5, .1)
# ---- room and crickets of scene 5; the quiet comes down after the plate
s.bed("room", flat(ROOM0 + .3 + 13.6 + 17.5, s.N), -33, [(0, 0), (1.9, 0), (2.8, -8), (4.8, -8), (9, -8)]); s.bed("crickets", crickets(1.0, s.N), -42, [(0, 0), (1.9, 0), (2.7, -12), (9, -12)], .3)
G = lambda d: sum(d.values()); os.makedirs(f"{PRE}stems-{TAG}", exist_ok=True)
for k, v in {**{"line-" + k: v for k, v in s.lines.items()}, **{"fx-" + k: v for k, v in s.fx.items()}, **{"bed-" + k: v for k, v in s.beds.items()}}.items(): sf.write(f"{PRE}stems-{TAG}/{k}.wav", v[:s.NE].astype("float32"), SR, subtype="FLOAT")
N = round((L + GAP + AFTER) * SR); y = np.zeros((N, 2)); a = round(L * SR); g = round((L + GAP) * SR); fade_ = np.ones(s.N); k = round(.03 * SR); fade_[a - k:a] = np.linspace(1, 0, k); fade_[a:] = 0
y[:a] += ((G(s.lines) + G(s.fx) + G(s.beds)) * fade_[:, None])[:a]; air = s.beds["room"][round(3.4 * SR):round(3.4 * SR) + g - a + 2 * k] * db(-6); w = np.ones(len(air)); w[:k] = np.linspace(0, 1, k); w[-k:] = np.linspace(1, 0, k); y[a - k:g + k] += air * w[:, None]      # a trace of air, not a dead file
S1 = "../s1r7/stems/"; q = round(AFTER * SR); n = q; o = round(OFF * SR)
for f in ("voice", "effects", "new-sounds", "room", "music-with-tail"):
    x = sf.read(S1 + f + ".wav", always_2d=True)[0][o:o + n].copy()
    m = round((.03 if f == "room" else .25 if f == "music-with-tail" else .002) * SR); x[:m] *= np.linspace(0, 1, m)[:, None]; y[g:g + n] += x
def lim(x, c=-1.62):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", f"aresample=192000,alimiter=limit={db(c)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    z = np.frombuffer(p, "<f8").reshape(-1, 2); return np.vstack([z, np.zeros((max(0, len(x) - len(z)), 2))])[:len(x)]
z = lim(y * db(GAIN)); print("peak before limiter %.1f dB" % (20 * np.log10(abs(y * db(GAIN)).max()))); e = z.copy(); e[-round(.15 * SR):] *= np.linspace(1, 0, round(.15 * SR))[:, None]
W24 = lambda f, x: sf.write(f, np.round(np.clip(x, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24"); W24(f"{PRE}hook-push-{TAG}.wav", z[:g]); W24(f"{PRE}hook-push-{TAG}-into-film.wav", e)
