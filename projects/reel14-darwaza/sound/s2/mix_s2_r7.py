"""Reel 14 Darwaza, scene 2 r7 (BUILD-R7-BRIEF.md, QA r6 visual #1, 2026-12-05): a copy of mix_s2_r6.py (untouched).
S2-00b-up is gone: the walking shot (00a-up) hard cuts to the over-her-shoulder door shot 02a at frame 35. Her
steps end in a planting scuff at 1.10; the bolt starts ON the cut (click 1.167, clunk 1.382); the outside opens
0.05 s after the cut. Everything else as r6. Writes scene2-r7.wav, stems/r7/, scene2-r7.json.
r6 docstring follows:
Reel 14 Darwaza, scene 2 r6 (FIX-R6-SOUND-BRIEF.md, 2026-12-05): a copy of mix_s2_r4.py (untouched). One addition
(qa-r5b-audio.md issue 6): the jump's CATCH on S2-02d (frame 198, 6.60): a soft backpack rustle (fs-556319, CC0) with
a cloth rustle (fs-334219, CC0) and a light body catch (fs-787456 low, CC0), -16 dB vs speech, the bright hall IR -18;
nothing on the giggle. Writes scene2-r7.wav, stems/r7/, scene2-r7.json.
r4 docstring follows:
Reel 14 Darwaza, scene 2 r4 (BUILD-R4-BRIEF.md, 2026-12-04): a copy of mix_s2_r3.py (untouched). r4: +0.6 s of
silence after the bell dies (5.00 > jump 6.00), 02d held 2.0 s (6.60-8.60), the shoes S2-04b 3.0 s (8.60-11.60),
then a 1.0 s equal-power fade under the dissolve into the time jump (the scene 3 r4 mix takes over). Stems only feed
../r4/mix_r4.py (the reel mix with the score).
r3 docstring follows:
Reel 14 Darwaza, scene 2 r3 (FIX-S2-MATCHCUT-BRIEF.md + Sourabh's order, 2026-12-04): a copy of mix_s2_r2.py
(left untouched), retimed to build_s2_r3.py (8.90 s, 267 frames): empty raised plate 0 (first ding), 00a-up 15 (her
quick steps, right to left, close), 00b-up 39 (planting scuff, the bolt clunk on her hand 1.62), 02a 60 (the door is
open: the afternoon comes in; her line 2.20 to 4.86), 03b 150 (bell dead 5.000 + button click), 02c 162 (giggle as he
springs 5.42), 02d 180 (her chuckle 6.15), 04 210 (voices move inside from 7.05), last 0.9 s room only. Master fixed at
r2's 7.40; same swell tail from the hook on frame 0.
r2 docstring follows:
Reel 14 Darwaza, scene 2 r2 (FIX-HOOK-S2-R2-BRIEF.md, 2026-12-04): a copy of mix_s2.py (r1, left untouched).
r2: shot 1 is a SIDE view (01e > 01f hard cut at 0.80): her steps cross right to left at one distance and she plants
at the door; the latch is a real metal bolt (fs-715659, CC0: click, slide, clunk on 1.80); her chuckle 3 dB down; the
hook's transition swell (fs-880769, CC0) carries its tail under the bright bell on frame 0. Fixed master = r1's 7.40.
r1 docstring follows.
Reel 14 Darwaza, scene 2 sound r1 (BUILD-S2-BRIEF.md, 2026-12-04): 7.40 s, 222 frames, same method as
../hook/mix_hook_short.py (left untouched). Plan: director/PLAN-scene2.md. Voice layout: voice/s2/s2.json (make_s2.py).

Run from this folder:  ../../../../.venv-voice/bin/python mix_s2.py
Scene clock (reel clock = scene + 3.80 after the hook):
- The bell (fs-709948, the hook's recording), bright and close, inside: dings 0 / 1.24 / 2.48 / 3.72, first ding on
  frame 0, 3 dB under her line, STOPS DEAD on frame 144 (4.800) with the button click.
- Shot 1 (0-1.80): her quick slipper steps toward camera on the strides, getting closer; the latch on the 1>2 cut.
- Shot 2 (1.80): the door opens: the bright afternoon (sparrows, a far lane) comes in. Her line 2.00 to 4.66.
- Giggle 4.95, her chuckle 5.25: they move inside (darker, quieter, panning past). Last second: room only, quiet.
No music. Writes scene2-r7.wav, stems/r7/*.wav, scene2-r7.json.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
FPS = 30
NF = 378                       # r4: 12.60 s = scene 2 (348 f) + the 1.0 s fade into the time jump
END = NF / FPS
TAIL = 0.5
N = int((END + TAIL) * SR)
S = "../hook/src/"
S3 = "../s3/src/"
VD = "../../voice/s2/"
SPEECH = -20.0
TARGET_LUFS = -14.0

LAY = json.load(open(VD + "s2.json"))
OFF = 0.20                                  # r3: the line and the switch insert sit 6 frames later than r2
T = dict(
    steps=[0.55, 0.75, 0.95, 1.10],         # r7: her strides on 00a-up (15-34), the last a planting scuff before the cut
    latch=35 / FPS + (3.775 - 3.56),        # r7: the bolt STARTS on the hard cut to 02a (frame 35): click on it, clunk +0.215
    open=35 / FPS + 0.05,                   # r7: the door is open on the cut to 02a (frame 35), outside opens with the bolt
    line=LAY["layout"]["times"]["line"] + OFF,    # "Ghanti" 2.20
    stop=150 / FPS,                         # S2-03b: the finger lifts, the bell dies (5.000)
    giggle=6.02,                            # r4: +0.6 s of silence after the bell dies; 02c at 180
    laugh=6.75,                             # r4: her chuckle as she catches him (02d, 198 = 6.60)
    fade_from=8.65,                         # r4: they go inside on the shoes (04b, 258 = 8.60)
    quiet=9.55,                             # r4: room only under the shoes
)
LINE_END = LAY["layout"]["line_words"]["end"] + OFF    # 4.86
BELL_PERIOD = 1.24


def load(name, start=0.0, dur=None, ch=1):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
    return x.reshape(-1, ch).T if ch > 1 else x


def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def notch(x, f, q=8):
    from scipy.signal import iirnotch, lfilter
    b, a = iirnotch(f, q, fs=SR); return lfilter(b, a, x)
def db(g): return 10 ** (g / 20)
def rms(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
def fade(x, i=0.005, o=0.02):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def rel_peak(x, d): return x / (np.abs(x).max() + 1e-12) * db(SPEECH + 9 + d)
def rel_rms(x, d): return x / rms(x) * db(SPEECH + d)
def shift(x, semis):
    r = 2 ** (semis / 12); idx = np.arange(0, len(x) - 1, r)
    return np.interp(idx, np.arange(len(x)), x)
def drift(n, depth_db, period, seed):
    r = np.random.default_rng(seed); k = int(n / SR / period) + 3
    return db(np.interp(np.arange(n), np.linspace(0, n, k), r.normal(0, depth_db / 2, k)))
def env(points, n):
    t = np.array([p[0] for p in points]) * SR; g = np.array([p[1] for p in points])
    return db(np.interp(np.arange(n), t, g))
def onset(x, thr_db=-30):
    e = np.abs(x); pk = e.max(); return int(np.argmax(e > pk * db(thr_db)))
def e20(x):
    h = int(0.02 * SR); return np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + h] ** 2)) + 1e-12)
                                         for i in range(0, len(x) - h, h)])


def make_ir(rt60, length=1.2, bright=6000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    r = np.random.default_rng(seed); ir = r.normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    for ms, g in ((7, .5), (11, .35), (17, .25), (23, .18)):
        ir[int(ms * SR / 1000)] += g
    return ir


IR_HALL = make_ir(0.7)
IR_BRIGHT = make_ir(0.55, 1.0, 9000, 4)      # the young hall: fresh paint, bright, a little shorter
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, N - i)]
        a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_pan(self, x, t, pans):
        """x with a moving pan (pans: array the length of x, -1..1)."""
        i = int(round(t * SR)); x = x[: max(0, N - i)]; a = (pans[:len(x)] + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_st(self, l, r, t):
        i = int(round(t * SR)); n = min(len(l), N - i)
        self.L[i:i + n] += l[:n]; self.R[i:i + n] += r[:n]
    def arr(self): return np.stack([self.L, self.R], 1)


def gate(t0, t1, xf=0.02):
    t = np.arange(N) / SR
    up = np.clip((t - (t0 - xf / 2)) / xf, 0, 1); dn = np.clip(((t1 + xf / 2) - t) / xf, 0, 1)
    return np.sin(np.minimum(up, dn) * np.pi / 2)


tt = np.arange(N) / SR

# =============== 1. THE DOORBELL (fs-709948, the hook's recording, same level reference) ===============
craw = load(S + "fs-709948_3199363.mp3")
ce = np.abs(craw); c_on = int(np.argmax(ce > ce.max() * db(-24)))
chime = craw[c_on - int(0.002 * SR): int(2.86 * SR)]
chime = fade(hp(chime, 180, 2), 0.001, 0.35)
seg_ = e20(chime); dong_at = (np.argmax(seg_[10:] - seg_[9:-1] > 6) + 10) * 0.02

bell = np.zeros(N); STRIKES = []
r_ = np.random.default_rng(22); k = 0
while k * BELL_PERIOD < T["stop"] - 0.40:          # r3: no ding just before the stop
    i = int(round(k * BELL_PERIOD * SR)); c = chime[: N - i] * db(r_.uniform(-0.6, 0.6)); bell[i:i + len(c)] += c
    STRIKES.append(round(k * BELL_PERIOD, 3)); k += 1
_ref = np.zeros(int(7.51 * SR)); k = 0                             # the hook's level reference
while k * BELL_PERIOD < 7.51:
    i = int(round(k * BELL_PERIOD * SR)); c = chime[: len(_ref) - i]; _ref[i:i + len(c)] += c; k += 1
bell = bell / rms(_ref) * db(SPEECH)
DONGS = [round(s + dong_at, 3) for s in STRIKES if s + dong_at < T["stop"]]

bus_bell = Bus()
bright = lp(bell, 12000, 2); bright = bright + wet(bright, IR_BRIGHT, -10)     # bright, close, inside (box above door)
ride = env([(0, 0), (T["line"] - 0.20, 0), (T["line"] - 0.08, -3), (LINE_END, -3), (LINE_END + 0.1, -3), (20, -3)], N)
first = env([(0, 3), (0.75, 3), (1.15, 0), (40, 0)], N)          # frame 0 IS the bell
bell_dead = gate(-1, T["stop"] + 0.003, 0.006)                             # STOPS DEAD on frame 144 (dry and room together)
bus_bell.put(bright * db(-7) * ride * first * bell_dead, 0.0, -0.25)

# =============== 2. BEDS: the young hall, a bright afternoon outside ===============
beds = Bus()
room = load(S + "fs-635732_612689.mp3", 40.0, END + TAIL + 0.2)[:N]            # a fresh file position (hook used 86.5)
room = notch(notch(hp(room, 130), 200), 300)
room = rel_rms(room, -32) * drift(len(room), 2.0, 1.6, 11)
beds.put(room, 0.0, 0.05)
DOOR = gate(T["open"], 40, 0.20)                                   # r3: open on the cut to 02a
SHUT = 1 - DOOR
ride_o = env([(0, 0), (T["line"] - 0.15, 0), (T["line"], -3), (LINE_END, -3), (T["stop"], -3), (T["stop"] + 0.02, -6),
              (T["stop"] + 0.6, -4), (T["quiet"], -4), (T["quiet"] + 0.5, -10), (20, -10)], N)
# sparrows on a spring street (fs-223659, the scene 3 lane bed, a different stretch): the afternoon outside
sp_l = load(S3 + "fs-223659_525245.mp3", 20.0, END + TAIL + 0.2)[:N]
sp_r = load(S3 + "fs-223659_525245.mp3", 22.3, END + TAIL + 0.2)[:N]
g = drift(N, 2.0, 1.4, 5)
o_l = rel_rms(lp(hp(sp_l, 250, 2), 9000, 2), -24) * g
o_r = rel_rms(lp(hp(sp_r, 250, 2), 9000, 2), -24) * g
thru = lambda x: lp(x, 1200, 2) * db(-9)                                          # noqa: E731  (shut door, walls)
beds.put_st((o_l * DOOR + thru(o_l) * SHUT) * ride_o, (o_r * DOOR + thru(o_r) * SHUT) * ride_o * 0.9, 0.0)
# a far school-time lane (fs-689356, daytime stretch): road wash, far voices, far horn
ln_l = load(S + "fs-689356_1661766.mp3", 60.0, END + TAIL + 0.2)[:N]
ln_r = load(S + "fs-689356_1661766.mp3", 62.3, END + TAIL + 0.2)[:N]
wl = rel_rms(lp(hp(ln_l, 180, 4), 3500, 2), -34)
wr = rel_rms(lp(hp(ln_r, 180, 4), 3500, 2), -34)
beds.put_st((wl * DOOR + thru(wl) * SHUT) * ride_o, (wr * DOOR + thru(wr) * SHUT) * ride_o * 0.9, 0.0)
# chirps on top (fs-562250, as the hook's tail: scene 2 builds on it), only with the door open
bd = load(S + "fs-562250_2674794.mp3", 44.0, END + TAIL + 0.2)[:N]
bd = rel_rms(lp(hp(bd, 1800, 4), 8000, 2), -30) * drift(N, 2.0, 1.3, 9)
beds.put(bd * DOOR * ride_o, 0.0, 0.35)

# =============== 3. FOLEY ===============
fx = Bus()
def hit(x, at, lvl, pan=0.0, room_db=-16, ir=IR_BRIGHT, fi=0.002, fo=0.03, thr=-30, bus=None):
    o = onset(x, thr); x = fade(x[max(0, o - int(0.004 * SR)):], fi, fo)
    x = rel_peak(x, lvl); x = np.concatenate([x, np.zeros(int(0.6 * SR))])
    (bus or fx).put(x + (wet(x, ir, room_db) if room_db is not None else 0), at - 0.004, pan)
    return x

# shot 1: her quick slipper steps toward the door (camera): sole on tile/runner, the slipper slapping her heel;
# each a little closer (louder, drier, more centred); the last one a short planting scuff at the door
SOLE = [(2.66, 0.0), (3.99, 0.6), (2.66, -0.4), (3.99, 0.3), (2.66, 0.2)]
SLAP = [(2.18, -0.5), (2.68, 0.0), (2.18, 0.3), (2.68, -0.3), (2.18, -0.6)]
for j, at in enumerate(T["steps"]):
    near = j / (len(T["steps"]) - 1)
    lvl = -6.5 + 0.5 * near; rdb = -16; pan = 0.40 - 0.60 * near   # r3: close, crossing right to left toward the door
    fs0, se = SOLE[j]; st = load(S + "fs-260120_1480854.mp3", fs0, 0.35)
    hit(shift(st, se), at, lvl - 3, pan, rdb, fo=0.08)
    if j < len(T["steps"]) - 1:
        fs1, se1 = SLAP[j]; sl = load(S + "fs-452865_9101469.mp3", fs1, 0.30)
        hit(shift(sl, se1), at + 0.035, lvl, pan, rdb, fo=0.08)
    else:                                                          # planting at the door: a short scuff, no slap
        sc = load(S + "fs-260114_1480854.mp3", 11.25, 0.22)
        hit(sc, at + 0.02, lvl - 4, pan, rdb, fo=0.08)
# 1>2 cut: the latch. A small iron tower bolt: a dull metal knock (the switch click a fifth down) + its tick back
sw = load(S + "fs-348225_482507.mp3", 0.0, 0.14)
# r2: a real door bolt (fs-715659 "Lock, metal bolt unlock, door", TRP, CC0): click 3.59, slide, clunk 3.775 (file s)
bolt = load("../r2src/fs-715659_97550.mp3", 3.56, 0.42)
bolt = lp(hp(bolt, 120, 2), 6500, 2)
bolt = fade(bolt / np.abs(bolt).max() * db(SPEECH + 9 - 3), 0.01, 0.08)
fx.put(bolt + wet(bolt, IR_BRIGHT, -15), T["latch"] - (3.775 - 3.56), -0.35)
# S2-03b: the finger lifts: the round button springs back (a dry click, close: we are on the insert) on frame 144
hit(lp(sw, 7000, 2), T["stop"] + 0.004, -12, 0.05, -20, fo=0.04)
# r6: the CATCH (02d, frame 198): backpack + cloth rustle, a light body catch under it; -16 vs speech, bright IR -18
T["catch"] = 198 / FPS
bp_ = load("src/fs-556319_12197305.mp3"); o_ = onset(bp_, -24); bp_ = fade(lp(hp(bp_[max(0, o_ - int(0.01 * SR)):], 200, 2), 8000, 2), 0.004, 0.12)
cl_ = load("src/fs-334219_4290188.mp3"); o_ = onset(cl_, -24); cl_ = fade(lp(hp(cl_[o_:o_ + int(0.45 * SR)], 250, 2), 7000, 2), 0.01, 0.15)
bd_ = load(S + "fs-787456_15709975.mp3"); o_ = onset(bd_, -24); bd_ = fade(lp(bd_[o_:o_ + int(0.25 * SR)], 400, 2), 0.002, 0.1)
cat_ = np.zeros(int(0.9 * SR))
for x_, at_, g_ in ((bp_, 0.0, 0.0), (cl_, 0.03, -4.0), (bd_, 0.0, -6.0)):
    x_ = x_[: len(cat_) - int(at_ * SR)]; cat_[int(at_ * SR):int(at_ * SR) + len(x_)] += x_ / rms(x_) * db(g_)
cat_ = rel_rms(cat_[: int(0.7 * SR)], -16)
fx.put(cat_ + wet(cat_, IR_BRIGHT, -18), T["catch"] - 0.01, 0.05)

# =============== 4. VOICE: the approved layout (s2.json), one gain for all three clips ===============
voice = Bus()
mum = load(VD + LAY["mummy"]["file"]); gig = load(VD + LAY["giggle"]["file"])
chk = load(VD + LAY["laugh_s05c"]["file"]) * db(LAY["laugh_s05c"]["gain_db"] - 3.0)   # r2: 3 dB down
act = mum[np.abs(mum) > 0.02 * np.abs(mum).max()]
vg = db(SPEECH + 1.0) / rms(act)
mum, gig, chk = hp(mum, 80, 2) * vg, hp(gig, 80, 2) * vg, hp(chk, 80, 2) * vg
voice.put(mum + wet(mum, IR_BRIGHT, -19), T["line"] - LAY["mummy"]["handle_pre"], -0.08)
# the giggle and her chuckle move inside past camera: from fade_from darker, quieter, more room, panning across
mv = Bus()
mv.put(gig, T["giggle"] - LAY["giggle"]["handle_pre"])
mv.put(chk, T["laugh"] - LAY["laugh_s05c"]["handle_pre"])
m = mv.L + mv.R                                                    # (mono, both centred)
m = m / np.sqrt(2)
mixw = np.clip((tt - T["fade_from"]) / 1.4, 0, 1)
gone = db(np.interp(tt, [0, T["fade_from"], T["fade_from"] + 0.85, T["fade_from"] + 1.6, 11], [0, 0, -9, -14, -18]))
m = (m * (1 - mixw) + lp(m, 2500, 2) * mixw) * gone
m = m + wet(m, IR_HALL, -18) * (1 + 2 * mixw)
pans = np.interp(tt, [0, T["giggle"], T["fade_from"], T["fade_from"] + 1.2, 11], [0.15, 0.15, 0.0, -0.35, -0.35])
voice.put_pan(m, 0.0, pans)

# =============== 5. MASTER ===============
os.makedirs("stems/r7", exist_ok=True)
def write(path, a, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", codec, path], input=a.astype(np.float64).tobytes(), check=True)
def limit(path_in, path_out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path_in, "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", path_out], check=True)
def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])

endf = (np.cos(np.clip((tt - (END - 1.0)) / 1.0, 0, 1) * np.pi / 2) * (tt < END))[:, None]   # r4: 1.0 s equal-power fade under the 04b > b1 dissolve
stems = {"bell": bus_bell.arr() * endf, "beds": beds.arr() * endf, "fx": fx.arr() * endf, "voice": voice.arr() * endf}
mix0 = sum(stems.values())
gain = 7.40                                                       # r2: r1's master, fixed
# r2: the swell's tail from the hook (same file, filter and absolute level as mix_hook_short_r2.py), fading by 0.9 s
SW = load("../r2src/fs-880769_19512113.mp3")
SW = lp(lp(hp(SW, 250, 2), 3500, 2), 5000, 2)
SW = SW / rms(SW[int(1.1 * SR):int(2.1 * SR)]) * db(-27.0)
tail = SW[int(1.60 * SR):int(2.50 * SR)].copy()
tail *= np.cos(np.linspace(0, np.pi / 2, len(tail))) ** 2
sh = Bus(); sh.put(tail, 0.0, 0.0); stems["swell"] = sh.arr()
write("stems/r7/_pre.wav", (mix0 * db(gain) + stems["swell"])[: int(END * SR)], "pcm_f32le")
limit("stems/r7/_pre.wav", "stems/r7/_lim.wav")
I, P = lufs("stems/r7/_lim.wav")
print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain, I, P))
print("pre-limiter peak mix dBFS: %.1f" % (20 * np.log10(np.abs(mix0 * db(gain)).max())))
for k_, a in stems.items(): write(f"stems/r7/{k_}.wav", (a * (1 if k_ == "swell" else db(gain)))[: int(END * SR)], "pcm_f32le")
full = load("stems/r7/_lim.wav", ch=2).T
write("scene2-r7.wav", full[: int(END * SR)])
for f_ in ("_pre", "_lim"): os.remove(f"stems/r7/{f_}.wav")

r3 = lambda v: round(float(v), 3)  # noqa: E731
meta = {
    "version": "scene 2 r7 (BUILD-R7-BRIEF.md)", "length_s": END, "fps": FPS, "frames": NF,
    "master_db": r3(gain), "lufs": I, "true_peak_dbfs": P,
    "frames_map": {"S2-00-plate-up": 0, "S2-00a-up": 15, "S2-02a": 35, "S2-02b": 123,
                   "S2-03a": 141, "S2-03b": 150, "S2-02c": 180, "S2-02d": 198, "S2-04b": 258, "fade_to_b1": 348},
    "sounds": {k_: (r3(v) if not isinstance(v, list) else [r3(x) for x in v]) for k_, v in T.items()},
    "bell": {"period_s": BELL_PERIOD, "dings": STRIKES, "dongs": DONGS, "dead": r3(T["stop"])},
    "files": {"mix": "scene2-r7.wav", "stems": {k_: f"stems/r7/{k_}.wav" for k_ in stems}},
}
json.dump(meta, open("scene2-r7.json", "w"), indent=1)
print("wrote scene2-r7.wav (%.2f s), latch %.3f, stop %.3f" % (END, T["latch"], T["stop"]))
