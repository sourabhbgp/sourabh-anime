"""Reel 14 Darwaza, hook r6 (FIX-R6-SOUND-BRIEF.md, 2026-12-05): a copy of mix_hook_short_r2.py (untouched), the
approved 202-frame length (r4's +0.7 s floor-face hold removed). One change: the bell before "aa rahi hoon!" is SHAPED,
not raised (blind viewers did not hear a bell before her line; QA: the bell sat only 3.2 dB under her words and
Whisper dropped "hoon"): the first ding's strike is lifted +5 dB for its first 0.18 s (alone, before the words at
0.20), then the bell rides down 9 dB under the words with its top (over 1.3 kHz) carved out, so her consonants are
clear; it comes back over 0.3 s after "hoon". "hoon" itself (under the foot slap at 0.80) is lifted 3 dB. Writes hook-r6.wav, stems/r6/, hook-r6.json.
r2 docstring follows:
Reel 14 Darwaza, SHORT hook r2 (FIX-HOOK-S2-R2-BRIEF.md, 2026-12-04): 6.73 s. A copy of mix_hook_short.py (r1, left
untouched): identical to the thud and through the H5 hold; then H9f (floor face, 3.167) with the bell muffled and far
to 4.18, where it STOPS before its dong (the boys gone), a far giggle fading, her one faint wet breath, room tone;
then the transition: the room thins out and a soft airy swell rises (fs-880769, CC0) to the cut into scene 2, whose
mix carries the swell's tail under the bright bell on its frame 0. Fixed master = r1's (4.70 dB), no black, no cut.
r1 docstring follows.


Run from this folder:  ../../../../.venv-voice/bin/python mix_hook_short.py
Timeline (30 fps, frames): H1b 0, H1c 5 | H3a 17, H3b 24 (slap), H3c 31 (catch) | fall F1 38, F12 42, F2 45 |
H5 47 = THE THUD (1.567), held | last frame 113 black: everything cut dead on it (3.767).
- The bell: first ding on frame 0, held (every 1.24 s); inside until the thud, then muffled and far (her ears) and
  still ringing; cut dead on the last frame (a fresh ding at 3.72 never gets its dong).
- Her ONE "aa rahi hoon!" (the excited part 2 of the hac-panting take, reel 2.84-3.66 in v8) from 0.20.
- The thud: heavier than v8 (a low body-weight layer under the v8 forehead/body/bang, +3 dB), on the cut frame.
- On the floor: her winded breath, then the muffled giggle through the door rising to the end (the prank hinted).
No music. Room tone and lane as v8. Writes hook-r6.wav, stems/r6/*.wav, hook-r6.json.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
FPS = 30
NF = 202                       # 6.733 s (r2)
END = NF / FPS
F_BLACK = NF                   # r2: no black frame
T_DEAD = NF / FPS + 1.0        # r2: nothing is cut dead
T_H9F = 95 / FPS               # r2: hard cut to the floor face (H5 held 1.6 s after the thud)
T_BELL_STOP = 4.18             # r2: the bell stops (before the 3.72 strike's dong)
T_THIN = 5.30                  # r2: the room starts to thin out, the swell rises
TAIL = 0.5
N = int((END + TAIL) * SR)
S = "src/"
SPEECH = -20.0
MASTER = 7.5                   # retuned below to v8's loudness (-13.5 LUFS integrated)
TARGET_LUFS = -13.5

T = dict(
    words=0.20,                # "aa rahi hoon!" word onset (lip sync on H1c from frame 5)
    slap=24 / FPS,             # H3b LAND
    catch=31 / FPS,            # H3c CATCH
    gasp=40 / FPS,             # her sharp intake as she pitches (F1)
    thud=47 / FPS,             # H5: hard cut ON the thud, frame exact (1.567)
    breath=2.02,               # winded breath on the floor
    breath2=2.86,              # a second, shallower one
    giggle_muff=2.70,          # the boys' giggle through the door, rising, then fading far after the bell stops
    slide=4.05,                # r2: her hand slides toward the light (fb crossfade 122-127)
    wet_breath=4.75,           # r2: her one faint wet breath on fb/fc
    dead=T_DEAD,               # cut to black: all sound dead
)
BELL_PERIOD = 1.24

rng = np.random.default_rng(14)


def load(name, start=0.0, dur=None, ch=1):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
    return x.reshape(-1, ch).T if ch > 1 else x


def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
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


# ---------------- voice: the approved take; part 2 found exactly as v8 does ----------------
VDIR = "../../voice/"
picks = json.load(open(VDIR + "hook/final-picks.json"))
mf = VDIR + "beats/" + picks["_beats"]["01-mummy-aa-rahi"] + "/01-mummy-aa-rahi.wav"
mv = load(mf)
e = e20(mv); pk = e.max(); q = e < pk - 38
best, cur = (0, 0), 0
for i in range(len(e) // 4, 3 * len(e) // 4):
    cur = cur + 1 if q[i] else 0
    if cur > best[0]: best = (cur, i)
split = (best[1] - best[0] / 2 + 0.5) * 0.02
j = int(split / 0.02); w2 = (j + np.argmax(e[j:] > pk - 25)) * 0.02
m_end = (len(e) - np.argmax(e[::-1] > pk - 30)) * 0.02
w1 = (np.argmax(e > pk - 25) * 0.02)
# v8 placed part 2 so file w2 -> reel 2.05; its words were measured at reel 2.84-3.66, i.e. file w2+0.79 .. w2+1.61
P_WORDS = w2 + (2.84 - 2.05)
P_END = min(m_end, w2 + (3.73 - 2.05))
PRE = 0.05                                       # a breath of lead-in before the word onset
WORDS = (T["words"], T["words"] + (3.66 - 2.84))
print("voice: file part-2 words at %.2f s, placed at reel %.2f (words %.2f-%.2f)" % (P_WORDS, T["words"], *WORDS))


def make_ir(rt60, length=1.2, bright=6000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    r = np.random.default_rng(seed); ir = r.normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    for ms, g in ((7, .5), (11, .35), (17, .25), (23, .18)):
        ir[int(ms * SR / 1000)] += g
    return ir


IR_HALL = make_ir(0.7)
IR_FAR = make_ir(1.6, 2.0, 1800, 5)
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, N - i)]
        a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_st(self, l, r, t):
        i = int(round(t * SR)); n = min(len(l), N - i)
        self.L[i:i + n] += l[:n]; self.R[i:i + n] += r[:n]
    def arr(self): return np.stack([self.L, self.R], 1)


def gate(t0, t1, xf=0.02):
    t = np.arange(N) / SR
    up = np.clip((t - (t0 - xf / 2)) / xf, 0, 1); dn = np.clip(((t1 + xf / 2) - t) / xf, 0, 1)
    return np.sin(np.minimum(up, dn) * np.pi / 2)


# =============== 1. THE DOORBELL (fs-709948, Squidems, CC0), held, from frame 0 ===============
craw = load(S + "fs-709948_3199363.mp3")
ce = np.abs(craw); c_on = int(np.argmax(ce > ce.max() * db(-24)))
chime = craw[c_on - int(0.002 * SR): int(2.86 * SR)]
chime = fade(hp(chime, 180, 2), 0.001, 0.35)
seg_ = e20(chime); dong_at = (np.argmax(seg_[10:] - seg_[9:-1] > 6) + 10) * 0.02

bell = np.zeros(N); STRIKES = []
r_ = np.random.default_rng(21); k = 0
while k * BELL_PERIOD < min(T["dead"], T_BELL_STOP):
    i = int(round(k * BELL_PERIOD * SR)); c = chime[: N - i] * db(r_.uniform(-0.6, 0.6)); bell[i:i + len(c)] += c
    STRIKES.append(round(k * BELL_PERIOD, 3)); k += 1
_ref = np.zeros(int(7.51 * SR))                                   # v8's level reference (same gain as v2's 7.51 run)
k = 0
while k * BELL_PERIOD < 7.51:
    i = int(round(k * BELL_PERIOD * SR)); c = chime[: len(_ref) - i]; _ref[i:i + len(c)] += c; k += 1
bell = bell / rms(_ref) * db(SPEECH)
DONGS = [round(s + dong_at, 3) for s in STRIKES if s + dong_at < min(T["dead"], T_BELL_STOP)]

bus_bell = Bus()
inside = lp(bell, 9000, 2); inside = inside + wet(inside, IR_HALL, -8)
muff = lp(lp(bell, 1500, 2), 1900, 2)
muff = wet(muff, IR_FAR, -1) + muff * 0.45
muff = muff / rms(muff[: int(3.0 * SR)]) * rms(inside[: int(3.0 * SR)])
# r6: the strike alone first (0 to 0.18, +5 dB), then 9 dB under her words with the top carved (over 1.3 kHz),
# back over 0.3 s after "hoon"
ride = env([(0, 0), (WORDS[0] - 0.04, 0), (WORDS[0] + 0.06, -9), (WORDS[1], -9), (WORDS[1] + 0.30, 0), (20, 0)], N)
first = env([(0, 5), (0.16, 5), (0.24, 3), (0.75, 3), (1.15, 0), (40, 0)], N)          # frame 0 IS the bell
_carve = np.clip(1 - env([(0, -80), (WORDS[0] - 0.04, -80), (WORDS[0] + 0.04, 0), (WORDS[1], 0), (WORDS[1] + 0.25, -80), (40, -80)], N), 0, 1)
inside = inside * _carve + lp(inside, 1300, 4) * (1 - _carve)
pre_hit = env([(0, 0), (T["thud"] - 0.15, 0), (T["thud"] - 0.05, -5), (T["thud"], -5), (T["thud"] + 0.01, 0), (20, 0)], N)
bus_bell.put(inside * gate(-1, T["thud"], 0.006) * db(-8) * ride * first * pre_hit, 0.0, -0.3)
# her ears after the thud: muffled and far, rising back a little as she lies there (still ringing)
mu_env = env([(0, -80), (T["thud"], -26), (T["thud"] + 0.5, -21), (T["thud"] + 1.2, -18), (20, -18)], N)
bus_bell.put(muff * gate(T["thud"], T_BELL_STOP, 0.006) * mu_env, 0.0, -0.15)      # r2: STOPS (6 ms, no click)

# =============== 2. BEDS ===============
beds = Bus()
room = load(S + "fs-635732_612689.mp3", 86.5, END + TAIL + 0.2)[:N]
room = notch(notch(hp(room, 130), 200), 300)
room = rel_rms(room, -31) * drift(len(room), 2.0, 1.6, 1)
room_in = room * gate(-1, T["thud"], 0.006)
room_mf = lp(room, 400) * db(-3) * gate(T["thud"], 40, 0.006)
room_back = room * db(-5) * gate(T_H9F, 40, 0.3)                 # r2: on the floor face her ears clear a little
THIN = env([(0, 0), (T_THIN, 0), (END - 0.1, -24), (40, -24)], N)   # r2: the old room thins out into the swell
beds.put((room_in + room_mf + room_back) * THIN, 0.0, 0.05)
lane_l = load(S + "fs-689356_1661766.mp3", 21.5, END + TAIL + 0.2)[:N]
lane_r = load(S + "fs-689356_1661766.mp3", 1.0, END + TAIL + 0.2)[:N]
g = drift(N, 2.5, 2.2, 3)
wl = rel_rms(lp(hp(lane_l, 120, 4), 1100, 2), -35) * g
wr = rel_rms(lp(hp(lane_r, 120, 4), 1100, 2), -35) * g
w_in = gate(-1, T["thud"], 0.006) + db(-8) * lp(gate(T["thud"], 40, 0.006), 200, 1)
beds.put_st(wl * w_in * THIN, wr * w_in * 0.85 * THIN, 0.0)

# =============== 3. FOLEY ===============
fx = Bus()
def hit(x, at, lvl, pan=0.0, room_db=-16, ir=IR_HALL, fi=0.002, fo=0.03, thr=-30):
    o = onset(x, thr); x = fade(x[max(0, o - int(0.004 * SR)):], fi, fo)
    x = rel_peak(x, lvl); x = np.concatenate([x, np.zeros(int(0.6 * SR))])
    fx.put(x + (wet(x, ir, room_db) if room_db is not None else 0), at - 0.004, pan)
    return x

# H3a: the lift is silent; H3b LAND: sole + slipper slap; H3c CATCH: dry scuff + the runner rumpling
st = load(S + "fs-260120_1480854.mp3", 2.66, 0.35); sl = load(S + "fs-452865_9101469.mp3", 2.18, 0.30)
hit(st, T["slap"], -4, -0.05, -15, fo=0.08)
hit(shift(sl, -0.5), T["slap"] + 0.035, 2, -0.05, -15, fo=0.08)
sc = load(S + "fs-260114_1480854.mp3", 11.25, 0.30)
hit(sc, T["catch"], 1, -0.12, -15, fo=0.10)
rg = load(S + "fs-154630_2592500.mp3", 2.10, 0.32)
rg = hp(lp(rg, 5000, 2), 250, 2) * env([(0, -30), (0.04, 0), (0.14, -2), (0.32, -40)], len(rg))
fx.put(fade(rel_rms(rg, -10), 0.01, 0.06) + wet(rel_rms(rg, -10), IR_HALL, -16), T["catch"] + 0.02, -0.12)
# F1: her sharp intake as she pitches forward
gp = load(S + "fs-471875_9930452.mp3", 0.18, 0.13)
hit(hp(shift(gp, -1.0), 140, 2), T["gasp"], -3, -0.15, -16, fi=0.005, fo=0.05, thr=-24)

# H5: THE THUD, heavier than v8: v8's forehead + body + floor bang, plus a body-on-stone weight layer (a short
# low knock: noise through a 40-110 Hz band with a falling 72 > 46 Hz body tone, 0.22 s decay), all on the cut.
head = load(S + "fs-181177_2417094.mp3", 1.90, 0.40)
body = load(S + "fs-181177_2417094.mp3", 1.00, 0.55)
bang = load(S + "fs-336490_5866833.mp3", 0.03, 0.35)
def tidy(x, d): return fade(x[onset(x) - int(0.002 * SR):], 0.001, d)
head, body, bang = tidy(head, 0.12), tidy(lp(body, 900, 2), 0.20), tidy(bang, 0.10)
L = max(len(head), len(body) + int(0.012 * SR), len(bang), int(0.45 * SR))
th = np.zeros(L)
th[:len(head)] += head / np.abs(head).max()
th[int(0.012 * SR):int(0.012 * SR) + len(body)] += 0.75 * body / np.abs(body).max()
th[:len(bang)] += 0.9 * bang / np.abs(bang).max()
th = th + 0.3 * np.tanh(4 * lp(th, 1200, 2)) * np.abs(th).max()
_low = lp(th, 150, 4); _mid = bp(th, 150, 3000)
_mid = np.tanh(5 * _mid / np.abs(_mid).max()) / np.tanh(5) * np.abs(th).max()
th = _low * db(+2) + (th - _low) + _mid                          # v8 had the low end at -5
tt = np.arange(L) / SR
wt = np.sin(2 * np.pi * np.cumsum(72 * np.exp(-tt / 0.18) + 46 * (1 - np.exp(-tt / 0.18))) / SR)
wt = wt * np.exp(-tt / 0.15) * np.clip(tt / 0.002, 0, 1)
kn = bp(np.random.default_rng(7).normal(0, 1, L), 40, 110) * np.exp(-tt / 0.09)
weight = wt / np.abs(wt).max() + 0.6 * kn / np.abs(kn).max()
th = th / np.abs(th).max() + 0.95 * weight / np.abs(weight).max()
# Sourabh 2026-12-04: a short DULL crack on top (bone on stone, not a cartoon bonk): the first 30 ms of the floor
# bang, band 700-3200 Hz (no ring, no top), at the contact sample, decaying in 25 ms
cr = bang[: int(0.03 * SR)]
cr = lp(hp(cr, 700, 2), 3200, 2) * np.exp(-np.arange(len(cr)) / SR / 0.025)
th[:len(cr)] += 0.55 * cr / np.abs(cr).max() * np.abs(th).max()
_a = np.abs(th).max(); th = np.tanh(2.5 * th / _a) / np.tanh(2.5) * _a
th = rel_peak(fade(th, 0.0005, 0.15), 10.0)                    # v8: +3.0 (the limiter takes the top: denser, louder)
thz = np.concatenate([th, np.zeros(int(0.6 * SR))])
pk50 = int(np.argmax(np.abs(thz) > 0.5 * np.abs(thz).max()))
fx.put(thz + wet(thz, IR_HALL, -20), T["thud"] + 0.0029 - pk50 / SR, -0.1)

# H5: the boys' giggle through the shut door, heard from her floor, rising to the end (cut dead with the black)
GD = 2.2                                                          # r2: longer: peaks where r1 ended, then fades far
gr = load(S + "fs-480702_2524442.mp3", 1.30 - (3.767 - T["giggle_muff"] + 0.1) + 0.1, GD)
gr = rel_rms(hp(gr, 150, 2), 0)
gm = lp(lp(gr, 900, 2), 1200, 2); gm = wet(gm, IR_FAR, -2) + gm * 0.5
gm = gm * env([(0, -40), (0.12, -22), (0.64, -16), (1.07, -12), (1.45, -17), (1.85, -30), (GD, -60)], len(gm))
gm = gm * 1.0
fx.put(fade(gm, 0.02, 0.15), T["giggle_muff"], -0.2)
# r2: her hand sliding forward on the tile (fs-371032, CC0), very soft, as the bell stops
sd = load(S + "fs-371032_4541240.mp3", 0.0, 0.6)
sd = lp(hp(sd, 700, 2), 7000, 2)
fx.put(fade(rel_rms(sd, -32), 0.08, 0.2), T["slide"], -0.3)

# =============== 4. VOICE ===============
voice = Bus()
def lvl(x, d):
    act = x[np.abs(x) > 0.02 * np.abs(x).max()]; return x / rms(act) * db(SPEECH + d)
mvh = hp(mv, 80, 2)
p2 = fade(lvl(mvh[int((P_WORDS - PRE) * SR):int(P_END * SR)], +1.0), 0.03, 0.06)
# r6: "hoon" (the last 0.24 s of the words, under the foot slap at 0.80) lifted 3 dB so it is not lost
_tp = np.arange(len(p2)) / SR + T["words"] - PRE
p2 = \
     p2 * db(np.interp(_tp, [0, WORDS[1] - 0.28, WORDS[1] - 0.22, WORDS[1] + 0.05, WORDS[1] + 0.12, 99], [0, 0, 3, 3, 0, 0]))
voice.put(p2 + wet(p2, IR_HALL, -19), T["words"] - PRE, 0.0)
# winded breaths on the floor: her own pants (part 1, before the words), a tone and a half down, close to the floor
m1_at = 0.15 - w1
br = mvh[int((0.70 - m1_at) * SR):int((1.12 - m1_at) * SR)]
br1 = fade(lvl(shift(br, -1.5), -12), 0.03, 0.10)
voice.put(br1 + wet(br1, IR_HALL, -24), T["breath"], 0.05)
pa = mvh[int((0.30 - m1_at) * SR):int((0.62 - m1_at) * SR)]
br2 = fade(lvl(lp(shift(pa, -2.0), 2600, 2), -17), 0.05, 0.10)
voice.put(br2 + wet(br2, IR_HALL, -22), T["breath2"], 0.0)
# r2: her one faint wet breath on the floor face (a shaky inhale through tears: the same pant, lower, darker)
br3 = fade(lvl(lp(shift(pa, -2.5), 1800, 2), -21), 0.08, 0.15)
voice.put(br3 + wet(br3, IR_HALL, -22), T["wet_breath"], 0.0)

# =============== 5. MASTER ===============
os.makedirs("stems/r6", exist_ok=True)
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

dead = (np.arange(N) / SR < T["dead"]).astype(float)              # the cut to black: everything dead, frame exact
dead = np.minimum(dead, np.clip((T["dead"] - np.arange(N) / SR) / 0.004, 0, 1))[:, None]   # 4 ms, no click
stems = {"bell": bus_bell.arr() * dead, "beds": beds.arr() * dead, "fx": fx.arr() * dead, "voice": voice.arr() * dead}
stems["voice-mummy"] = stems["voice"]
mix0 = stems["bell"] + stems["beds"] + stems["fx"] + stems["voice"]
gain = 4.70                                                       # r2: r1's master, fixed (r1 unchanged to the H5 cut)
# r2: the transition swell (fs-880769 "Magic Shimmer Swell", CC0), its rise only, darkened to an airy breath (250 Hz to
# 3.5 kHz), added AFTER the master at an absolute level shared with mix_s2_r2.py (which plays its tail)
SW = load("../r2src/fs-880769_19512113.mp3")
SW = lp(lp(hp(SW, 250, 2), 3500, 2), 5000, 2)
SW = SW / rms(SW[int(1.1 * SR):int(2.1 * SR)]) * db(-27.0)           # -27 dBFS RMS at its plateau
SW_SPLIT = 1.60                                                    # file time at the cut into scene 2
rise = SW[: int(SW_SPLIT * SR)].copy(); rise[: int(0.5 * SR)] *= np.linspace(0, 1, int(0.5 * SR)) ** 2
shim = Bus(); shim.put(rise, END - SW_SPLIT, 0.0)
stems["swell"] = shim.arr()
mix0 = mix0 * db(gain) + stems["swell"]
gain_ = gain; gain = 0.0
if True:
    write("stems/r6/_pre.wav", (mix0 * db(gain))[: int(END * SR)], "pcm_f32le")
    limit("stems/r6/_pre.wav", "stems/r6/_lim.wav")
    I, P = lufs("stems/r6/_lim.wav")
    print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain_, I, P))
gain = gain_
print("pre-limiter peak mix dBFS: %.1f" % (20 * np.log10(np.abs(mix0 * db(gain)).max())))
for k_, a in stems.items(): write(f"stems/r6/{k_}.wav", (a * (1 if k_ == "swell" else db(gain)))[: int(END * SR)], "pcm_f32le")
full = load("stems/r6/_lim.wav", ch=2).T

write("hook-r6.wav", full[: int(END * SR)])
for f_ in ("_pre", "_lim"): os.remove(f"stems/r6/{f_}.wav")

r3 = lambda v: round(float(v), 3)  # noqa: E731
meta = {
    "version": "hook r6 (FIX-HOOK-S2-R2-BRIEF.md)", "length_s": END, "fps": FPS, "frames": NF,
    "master_db": r3(gain), "lufs": I, "true_peak_dbfs": P,
    "frames_map": {"H1b": 0, "H1c": 5, "H3a": 17, "H3b": 24, "H3c": 31, "F1": 38, "F12": 42, "F2": 45, "H5": 47,
                   "H9fa": 95, "H9fb": 125, "H9fc": 151, "bloom": 184, "end": NF},
    "lines": [{"id": "01-mummy-aa-rahi (part 2 only)", "speaker": "MUMMY", "text": "aa rahi hoon!",
               "start": r3(T["words"] - PRE), "words": [r3(WORDS[0]), r3(WORDS[1])], "take": "hac-panting",
               "file_from": r3(P_WORDS - PRE), "file_to": r3(P_END)}],
    "sounds": {k_: r3(v) for k_, v in T.items()},
    "bell": {"period_s": BELL_PERIOD, "dings": STRIKES, "dongs": DONGS, "inside": [0.0, r3(T["thud"])],
             "muffled": [r3(T["thud"]), T_BELL_STOP], "stop": T_BELL_STOP},
    "swell": {"source": "fs-880769 (CC0)", "file_rise": [0, SW_SPLIT], "at": r3(END - SW_SPLIT), "rms_dbfs": -27.0},
    "files": {"mix": "hook-r6.wav", "stems": {k_: f"stems/r6/{k_}.wav" for k_ in stems}},
}
json.dump(meta, open("hook-r6.json", "w"), indent=1)
print("wrote hook-r6.wav (%.2f s), thud %.3f, dead %.3f" % (END, T["thud"], T["dead"]))
