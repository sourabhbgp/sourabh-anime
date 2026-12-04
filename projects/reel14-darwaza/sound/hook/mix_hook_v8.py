"""Reel 14 Darwaza, hook v8 (scene 1, 0.00 to 11.60 s): the full sound mix, from mix_hook_v2.py (left untouched).

Run from this folder:  ../../../../.venv-voice/bin/python mix_hook_v8.py
v8 = the fixes in ../../FIX-HOOK-V8-BUILD-BRIEF.md (blind judges on v7c):
  - new order H6 > H7 > H6c > H8: the finger lifts (and the bell stops DEAD) on the FIRST "Bhaag" (6.33, Whisper word
    onset), the boys turn on the second "bhaag" (7.02), the run (H8) from 7.53, the cut into H9 at 8.53;
  - the boys' giggle stays on until the run and recedes with it (it used to stop with the old late lift);
  - H9 is no longer silent: her faint shallow breathing (her own take's pants, far down) and a slow wall clock
    (Freesound 666582, Greaseball, CC0, one contiguous slice: never looped), the one far crow;
  - no dissolve and no young bell: the hook ends on H9 with a 0.4 s fade to black (picture and sound), 11.20 to 11.60.
Voices: the approved takes at the SAME reel times as hook-final.json (asserted). No music.
Writes hook-v8.wav (11.60 s), stems/v8/*.wav, hook-v8.json (every cue the builder reads). No tail (no dissolve).

Level reference: the scene's speech = active RMS -20 dBFS before the master gain. Every level is "dB vs speech".
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
FPS = 30
END = 11.60           # H9 hold, then the 0.4 s fade to black (11.20 to 11.60)
TAIL = 0.5            # spare samples only (nothing is written past END)
N = int((END + TAIL) * SR)
S = "src/"
SPEECH = -20.0
MASTER = 7.5          # dB, tuned so the mix reads about -14 LUFS integrated (measured below)

# ---------------- timeline (reel clock, seconds, 30 fps; PLAN-hook-v2.md, re-ordered for v8) ----------------
T = dict(
    creak=1.55,          # H2 cut: she pushes on the armrest
    phone=1.93,          # the phone lands on the seat (frame 58)
    slap=2.30,           # H3b LAND: right foot planted, the slipper slaps her heel (frame 69)
    catch=2.70,          # H3c CATCH: toe jammed under the runner corner, the corner bunches (frame 81)
    knee=3.47,           # H4 F3: knees and palms on the tile (frame 104); dull, small, not a thud
    gasp=3.66,           # her gasp on F3, as "hoon!" decays
    thud=4.000,          # H4 > H5 cut ON the thud, frame exact
    breath=4.36,         # her winded breath on the floor (H5)
    giggle_muff=4.55,    # the giggle heard through the door from her floor (J-cut into H6)
    snap=4.900,          # H6 hard cut: outside, the sound snaps back
    giggle=4.90,
    h7=188 / FPS,        # cut to the bell close-up (H7a pressing), in the gap after "hai" (6.16 to 6.32)
    stop=6.33,           # H7: the finger lifts ON the first "Bhaag" (word 6.32 to 6.88): the bell STOPS DEAD (frame 190)
    h6c=211 / FPS,       # back to the porch: the near boys turn on the second "bhaag" (word 7.02 to 7.42)
    scooter=7.10,        # far scooter on the main road, H6c to H8
    h8=226 / FPS,        # H6c > H8 soft cut (4 frames centred here)
    run=226 / FPS - 4 / FPS,  # chappals 4 frames before the H8 cut
    cut_in=256 / FPS,    # H8 > H9: hard cut inside (8.533)
    hand=271 / FPS,      # H9a > H9b: her left hand slides forward on the tile (hard swap, frame 271)
    hand2=286 / FPS,     # H9b > H9c: the fingers reach and stop (frame 286): a smaller, softer slide
    crow=10.40,          # one far crow, through the walls, in the hold
    fade=11.20,          # fade to black (picture and sound) 11.20 to 11.60
)
H9_BREATHS = [8.80, 10.02, 11.10]     # her faint shallow breaths in H9 (alive), about 1.2 s apart, the last into the fade
CLOCK_FIRST = 8.533 + 0.21            # first audible clock tick after the cut in (then the recording's own 1.00 s pace)
BELL_PERIOD = 1.24      # held switch: one "ding-dong" every 1.24 s (ding on frame 0; see CUES.md for the choice)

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
def rel_peak(x, d): return x / (np.abs(x).max() + 1e-12) * db(SPEECH + 9 + d)   # speech peaks ~ RMS + 9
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


# ---------------- voices: the approved takes, sliced exactly as v1 (hook-final.json times) ----------------
VDIR = "../../voice/"
picks = json.load(open(VDIR + "hook/final-picks.json"))
take = lambda beat: picks.get("_beats", {}).get(beat, picks["s01"])  # noqa: E731
mf = VDIR + "beats/" + take("01-mummy-aa-rahi") + "/01-mummy-aa-rahi.wav"
bf = VDIR + "beats/" + take("01-boy-bhaag") + "/01-boy-bhaag.wav"
mv, bv = load(mf), load(bf)
e = e20(mv); pk = e.max(); q = e < pk - 38
best, cur = (0, 0), 0
for i in range(len(e) // 4, 3 * len(e) // 4):
    cur = cur + 1 if q[i] else 0
    if cur > best[0]: best = (cur, i)
split = (best[1] - best[0] / 2 + 0.5) * 0.02
w1 = (np.argmax(e > pk - 25) * 0.02)
j = int(split / 0.02); w2 = (j + np.argmax(e[j:] > pk - 25)) * 0.02
m_end = (len(e) - np.argmax(e[::-1] > pk - 30)) * 0.02
e = e20(bv); pk = e.max(); q = e < pk - 40
gap_s = gap_e = None; cur = 0
for i in range(int(0.2 / 0.02), int(0.45 * len(e))):
    if q[i]:
        cur += 1
        if cur >= 4: gap_e = i + 1; gap_s = gap_e - cur
    else:
        if gap_e is not None and gap_e == i: break
        cur = 0
b_from = max(0.0, gap_s * 0.02 - 0.30)
b_words = gap_e * 0.02
b_end = (len(e) - np.argmax(e[::-1] > pk - 25)) * 0.02
b_at = 4.95
VPLAN = dict(m1=(0.15 - w1, 0.0, split), m2=(2.05 - (w2 - split), split, None), boy=(b_at, b_from, None))
T["v_mummy1"] = (0.15, 0.15 + split - w1)
T["v_mummy2"] = (2.05, 2.05 + m_end - w2)
T["v_boy"] = (b_at + b_words - b_from, b_at + b_end - b_from)
v1 = json.load(open("hook-final.json"))
for ln, key in zip(v1["lines"], ("v_mummy1", "v_mummy2", "v_boy")):
    assert abs(ln["start"] - T[key][0]) < 0.006 and abs(ln["end"] - T[key][1]) < 0.006, (key, ln, T[key])
WORDS = dict(m1=(1.14, 1.88), m2=(2.84, 3.66), boy=T["v_boy"])   # measured (hook-final.json "words")
print("voices: approved takes at the v1 times (asserted):", {k: tuple(round(x, 2) for x in T[k]) for k in ("v_mummy1", "v_mummy2", "v_boy")})


def make_ir(rt60, length=1.2, bright=6000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    r = np.random.default_rng(seed); ir = r.normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    for ms, g in ((7, .5), (11, .35), (17, .25), (23, .18)):
        ir[int(ms * SR / 1000)] += g
    return ir


IR_HALL = make_ir(0.7)
IR_FAR = make_ir(1.6, 2.0, 1800, 5)
IR_PORCH = make_ir(0.35, 0.6, 5000, 7)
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


def gate(t0, t1, xf=0.02):            # 0..1 over the reel clock, equal-power edges of xf seconds
    t = np.arange(N) / SR
    up = np.clip((t - (t0 - xf / 2)) / xf, 0, 1); dn = np.clip(((t1 + xf / 2) - t) / xf, 0, 1)
    return np.sin(np.minimum(up, dn) * np.pi / 2)


def clear_curve(depth):               # beds and bell ride down under the WORDS (not the pants), glide 120 ms
    pts = [(0, 0)]
    for a, b in WORDS.values():
        pts += [(a - 0.12, 0), (a, depth), (b, depth), (b + 0.25, 0)]
    pts += [(END + TAIL, 0)]
    return env(sorted(pts), N)


# =============== 1. THE DOORBELL: a real two-tone "ding-dong" chime, held ===============
# fs-709948 (Squidems, "Doorbell", CC0): one press of a classic falling two-tone chime, ding ~968 Hz then dong ~752 Hz
# (a major third down), 0.52 s apart. The switch is HELD, so the chime repeats every BELL_PERIOD (an electric chime
# repeats identically: one recording, re-struck, each strike +-0.6 dB). First "ding" on frame 0. Press and release
# clicks of the recording are cut off (file 0.02 s and 2.92 s).
craw = load(S + "fs-709948_3199363.mp3")
ce = np.abs(craw); c_on = int(np.argmax(ce > ce.max() * db(-24)))       # the ding's onset (~0.91 s)
chime = craw[c_on - int(0.002 * SR): int(2.86 * SR)]
chime = fade(hp(chime, 180, 2), 0.001, 0.35)
seg_ = e20(chime); dong_at = (np.argmax(seg_[10:] - seg_[9:-1] > 6) + 10) * 0.02   # the dong's onset in the chime
print("chime: ding at file %.3f s, dong %.2f s after it, %.2f s long" % (c_on / SR, dong_at, len(chime) / SR))

def chime_track(t0, t_end, period, seed):
    """the held chime from t0 (a ding on t0), struck every period, cut DEAD at t_end (the switch released)."""
    r = np.random.default_rng(seed); x = np.zeros(N)
    k = 0
    while t0 + k * period < t_end:
        i = int(round((t0 + k * period) * SR))
        if i < N:
            c = chime[: N - i] * db(r.uniform(-0.6, 0.6)); x[i:i + len(c)] += c
        k += 1
    strikes = [round(t0 + m * period, 3) for m in range(k)]
    nb = int(t_end * SR); cut = int(0.025 * SR)                          # power off: gone in 25 ms
    if nb < N:
        x[nb:nb + cut] *= np.cos(np.linspace(0, np.pi / 2, cut))[: len(x[nb:nb + cut])] ** 2; x[nb + cut:] = 0
    return x, strikes

bell, STRIKES = chime_track(0.0, T["stop"], BELL_PERIOD, 21)
_ref, _ = chime_track(0.0, 7.51, BELL_PERIOD, 21)                           # v2's level: same gain as the 7.51 run
bell = bell / rms(_ref[: int(7.51 * SR)]) * db(SPEECH)                    # running chime = speech RMS before gains
DONGS = [round(s + dong_at, 3) for s in STRIKES if s + dong_at < T["stop"]]
print("bell dings:", STRIKES, " dongs:", DONGS)

bus_bell = Bus()
inside = lp(bell, 9000, 2); inside = inside + wet(inside, IR_HALL, -8)      # box above the door, 5 m up the hall
muff = lp(lp(bell, 1500, 2), 1900, 2)                                       # her ears after the thud: far and dull
muff = wet(muff, IR_FAR, -1) + muff * 0.45
muff = muff / rms(muff[: int(T["snap"] * SR)]) * rms(inside[: int(T["snap"] * SR)])
door = lp(hp(bell + wet(bell, IR_HALL, -17), 240, 2), 3200, 2)              # through the shut wooden door, at the porch
door = door + wet(door, IR_PORCH, -17)
# QA v2: the stop must read DEAD: the hall/porch tail after the cut is let ring only 60 ms (20 dB down by stop + 40 ms)
door = door * env([(0, 0), (T["stop"] + 0.02, 0), (T["stop"] + 0.08, -45), (40, -80)], N)
ride = clear_curve(-3)
pre_hit = env([(0, 0), (T["phone"] - 0.06, 0), (T["phone"] - 0.02, -3), (T["phone"] + 0.12, -3), (T["phone"] + 0.25, 0),
               (T["gasp"] - 0.04, 0), (T["gasp"], -4), (T["thud"] - 0.15, -5), (T["thud"], -5), (T["thud"] + 0.01, 0),
               (20, 0)], N)   # QA v2: small dips so the phone drop and the gasp read through the chime
# levels vs speech: inside -8 (the chime is tonal and sits in the phone band: lower than v1's trill), -11 under her
# words; muffled -20; at the door -7 (-10 under the boy's words)
first = env([(0, 3), (0.75, 3), (1.15, 0), (40, 0)], N)   # QA v2: the first ding-dong 3 dB up: frame 0 IS the bell
bus_bell.put(inside * gate(-1, T["thud"], 0.02) * db(-8) * ride * pre_hit * first, 0.0, -0.3)
bus_bell.put(muff * gate(T["thud"], T["snap"], 0.02) * db(-20), 0.0, -0.15)
bus_bell.put(door * gate(T["snap"], 30, 0.02) * db(-7) * ride, 0.0, -0.1)

# v8: no young bell (the dissolve into scene 2 is gone; the hook ends on a fade to black)

# =============== 2. BEDS (unlooped real recordings, slow drift) ===============
beds = Bus()
# 2a. the hall: night apartment room tone (kyles), hum notched. Inside 0 to 4.9 (muffled 4.0 to 4.9); and H9 from the
#     hard cut (9.20), lower and darker (later dusk, "silence"); then the dissolve. One file position all through.
room = load(S + "fs-635732_612689.mp3", 86.5, END + TAIL + 0.2)[:N]
room = notch(notch(hp(room, 130), 200), 300)
room = rel_rms(room, -31) * drift(len(room), 2.0, 1.6, 1)
room_in = room * gate(-1, T["thud"], 0.03)
room_mf = lp(room, 400) * db(-4) * gate(T["thud"], T["snap"], 0.02)
room_h9 = lp(room, 6000, 2) * db(-1) * gate(T["cut_in"], 40, 2 / FPS)   # v8: +2 (judges: "the audio dropped")
beds.put(room_in + room_mf + room_h9, 0.0, 0.05)
# 2b. the dusk lane (felix.blume). Through the walls inside H1 to H5, open outside from the snap, CUT DEAD at 9.20.
lane_l = load(S + "fs-689356_1661766.mp3", 21.5, END + TAIL + 0.2)[:N]
lane_r = load(S + "fs-689356_1661766.mp3", 1.0, END + TAIL + 0.2)[:N]
g = drift(N, 2.5, 2.2, 3)
def lane_pair(f_lo, f_hi, lvl):
    return (rel_rms(lp(hp(lane_l, f_lo, 4), f_hi, 2), lvl) * g, rel_rms(lp(hp(lane_r, f_lo, 4), f_hi, 2), lvl) * g)
wl, wr = lane_pair(120, 1100, -35)
ol, orr = lane_pair(200, 8000, -24)
w_in = gate(-1, T["thud"], 0.03) + db(-6) * gate(T["thud"], T["snap"], 0.02)
wb = T["v_boy"]
lane_out = env([(0, 0), (T["snap"], 0), (wb[0] - 0.12, 0), (wb[0], -4), (wb[1], -4), (wb[1] + 0.3, 0),
                (T["h8"], 0), (T["cut_in"], 1)], N) \
    * gate(T["snap"], T["cut_in"], 2 / FPS)
beds.put_st(wl * w_in + ol * lane_out, wr * w_in * 0.85 + orr * lane_out * 0.9, 0.0)
# 2c. birds settling (fs-562250, chirps only), in after the stop's silence, cut dead with the lane
bd = load(S + "fs-562250_2674794.mp3", 96.3, END + TAIL + 0.2)[:N]
bd = rel_rms(lp(hp(bd, 2000, 4), 8000, 2), -33) * drift(len(bd), 2.0, 1.3, 9)
bd = bd * env([(0, -80), (T["stop"] + 0.7, -80), (T["stop"] + 1.4, 0), (20, 0)], N) * gate(-1, T["cut_in"], 2 / FPS)
beds.put(bd, 0.0, 0.3)
# 2d. H9: a slow wall clock somewhere in the hall (Freesound 666582, Greaseball, CC0, a quartz wall clock at 1.00 s):
#     one contiguous slice of the real recording (every tick is its own, never looped), dark, a little room on it.
#     It was there all along; it is only heard now that everything else is gone.
ck = load(S + "fs-666582_12618274.mp3", 0.0, 12.0)
ce_ = e20(ck); ck_on = [i * 0.02 for i in range(1, len(ce_)) if ce_[i] > ce_.max() - 15 and ce_[i - 1] <= ce_.max() - 15]
k0 = ck_on[2]                                               # start the slice on the third tick of the file
ck = ck[int((k0 - 0.01) * SR): int((k0 - 0.01 + (END - CLOCK_FIRST) + 0.3) * SR)]
ck = lp(hp(ck, 500, 2), 5500, 2)
_r = np.random.default_rng(66)                              # the file's ticks vary 7 dB: even each 1 s tick window to
for _k in range(0, len(ck), SR):                            # one peak +-1 dB (still the recording's own ticks)
    _w = ck[_k:_k + SR]; ck[_k:_k + SR] = _w / (np.abs(_w).max() + 1e-12) * db(_r.uniform(-1, 1))
ck = rel_peak(ck, -21); ck = ck + wet(ck, IR_HALL, -14)
ck = fade(ck, 0.004, 0.05) * db(-80 + 80 * np.clip((np.arange(len(ck)) / SR) / 0.02, 0, 1))
beds.put(ck, CLOCK_FIRST, 0.35)

# =============== 3. FOLEY AND STORY SOUNDS ===============
fx = Bus()
def hit(x, at, lvl, pan=0.0, room_db=-16, ir=IR_HALL, fi=0.002, fo=0.03, thr=-30):
    o = onset(x, thr); x = fade(x[max(0, o - int(0.004 * SR)):], fi, fo)
    x = rel_peak(x, lvl); x = np.concatenate([x, np.zeros(int(0.6 * SR))])
    fx.put(x + (wet(x, ir, room_db) if room_db is not None else 0), at - 0.004, pan)
    return x

# H2: plastic chair creak as she pushes on the armrest (as v1)
cr = load(S + "fs-276473_3327014.mp3", 0.70, 0.50)
hit(hp(shift(cr, 1.0), 350, 2), T["creak"], 2, 0.25, -14, fo=0.12)   # QA v2: +5, under her words
# H2: the phone's soft drop onto the seat, on its landing
ph = load(S + "fs-723792_8331855.mp3", 0.05, 0.6)
hit(lp(ph, 4500, 2), T["phone"], -1, 0.2, -16, fo=0.1)   # QA v2: +4 (the plant for scenes 5 and 7)
# H3b: the LAND: worn rubber sole on tile + the slipper slapping her heel 3 ms later (one footfall)
st = load(S + "fs-260120_1480854.mp3", 2.66, 0.35); sl = load(S + "fs-452865_9101469.mp3", 2.18, 0.30)
hit(st, T["slap"], -4, -0.05, -15, fo=0.08)                        # sole on the landing frame (69)
hit(shift(sl, -0.5), T["slap"] + 0.035, 2, -0.05, -15, fo=0.08)   # QA v2: the slap just after, +5
# H3c: the CATCH: a dry rubber scuff on the coir runner + the runner corner rumpling up over her toe (short drag)
sc = load(S + "fs-260114_1480854.mp3", 11.25, 0.30)
hit(sc, T["catch"], 1, -0.12, -15, fo=0.10)
rg = load(S + "fs-154630_2592500.mp3", 2.10, 0.32)                          # carpet drag, cut to one bunching move
rg = hp(lp(rg, 5000, 2), 250, 2) * env([(0, -30), (0.04, 0), (0.14, -2), (0.32, -40)], len(rg))
fx.put(fade(rel_rms(rg, -10), 0.01, 0.06) + wet(rel_rms(rg, -10), IR_HALL, -16), T["catch"] + 0.02, -0.12)
# H4 F3: knees and palms on the tile: two small dull knocks (palms 25 ms before the knees), no thud
kn = load(S + "fs-369889_1480854.mp3", 6.70, 0.40)                          # hand/elbow on tile, the soft one
hit(lp(kn, 1800, 2), T["knee"], -3, 0.05, -16, fo=0.10, thr=-10)   # QA v2: +7 (it sat 16 dB under her shout); peak ON 3.47
pm = load(S + "fs-787456_15709975.mp3", 0.0, 0.30)                           # palm on a hard surface
hit(lp(hp(pm, 300, 2), 4000, 2), T["knee"] - 0.025, -11, -0.1, -16, fo=0.06)
# H4 F3: her sharp intake (gasp) as "hoon!" decays (v1 QA slice)
gp = load(S + "fs-471875_9930452.mp3", 0.18, 0.13)
hit(hp(shift(gp, -1.0), 140, 2), T["gasp"], -5, -0.15, -16, fi=0.005, fo=0.05, thr=-24)   # QA v2: +2
# H5: THE THUD (as v1 after its QA): forehead on the tile + body + a floor bang; phone-band body; 50 % point on cut+3 ms
head = load(S + "fs-181177_2417094.mp3", 1.90, 0.40)
body = load(S + "fs-181177_2417094.mp3", 1.00, 0.55)
bang = load(S + "fs-336490_5866833.mp3", 0.03, 0.35)
def tidy(x, d): return fade(x[onset(x) - int(0.002 * SR):], 0.001, d)
head, body, bang = tidy(head, 0.12), tidy(lp(body, 900, 2), 0.20), tidy(bang, 0.10)
L = max(len(head), len(body) + int(0.012 * SR), len(bang))
th = np.zeros(L)
th[:len(head)] += head / np.abs(head).max()
th[int(0.012 * SR):int(0.012 * SR) + len(body)] += 0.55 * body / np.abs(body).max()
th[:len(bang)] += 0.9 * bang / np.abs(bang).max()
th = th + 0.3 * np.tanh(4 * lp(th, 1200, 2)) * np.abs(th).max()
_low = lp(th, 150, 4); _mid = bp(th, 150, 3000)
_mid = np.tanh(5 * _mid / np.abs(_mid).max()) / np.tanh(5) * np.abs(th).max()
th = _low * db(-5) + (th - _low) + _mid
_a = np.abs(th).max(); th = np.tanh(2.5 * th / _a) / np.tanh(2.5) * _a
th = rel_peak(fade(th, 0.0005, 0.08), 3.0)
thz = np.concatenate([th, np.zeros(int(0.6 * SR))])
pk50 = int(np.argmax(np.abs(thz) > 0.5 * np.abs(thz).max()))
fx.put(thz + wet(thz, IR_HALL, -20), T["thud"] + 0.0029 - pk50 / SR, -0.1)
# H5 > H6: the boys' laughter. One recording position all through: heard through the shut door from her floor from
#     4.55 (J-cut: dull, far, rising), then open and close at the snap. Peaks follow the drawn laugh bobs (4.95-5.30,
#     6.16-6.30 sit in the boy's word gap); down under his words; v8: on to the run, then receding with it.
G0 = 1.30 - (T["snap"] - T["giggle_muff"])                                   # file position at 4.55
GD = T["h8"] - T["giggle_muff"] + 1.2
gr_raw = load(S + "fs-480702_2524442.mp3", G0, GD)
gr_raw = rel_rms(hp(gr_raw, 150, 2), 0)
rel = lambda t: t - T["giggle_muff"]  # noqa: E731
lg = env([(0, -9), (rel(wb[0]) - 0.12, -9), (rel(wb[0]), -19), (rel(6.14), -19), (rel(6.18), -15), (rel(6.28), -15),
          (rel(6.33), -19), (rel(wb[1]), -19), (rel(wb[1]) + 0.08, -15), (rel(T["h8"]), -16),
          (rel(T["h8"]) + 0.5, -26), (rel(T["h8"]) + 0.95, -60), (GD, -80)], len(gr_raw))
gr = gr_raw * lg
k_snap = int((T["snap"] - T["giggle_muff"]) * SR)
gm = lp(lp(gr, 900, 2), 1200, 2); gm = wet(gm, IR_FAR, -2) + gm * 0.5               # through the door, her ears
gm = gm[:k_snap] * env([(0, -40), (0.08, -17), (k_snap / SR, -9)], k_snap)   # QA v2: +5 to +6          # rises toward the snap
fx.put(fade(gm, 0.02, 0.015), T["giggle_muff"], -0.2)
go = gr[k_snap:]; go = fade(go, 0.004, 0.2)
fx.put(go + wet(go, IR_PORCH, -14), T["snap"], -0.2)
nb_ = load(S + "fs-371342_5302340.mp3", 1.20, 0.45)
nb_ = fade(rel_rms(hp(nb_, 150, 2), -11), 0.005, 0.12)
fx.put(nb_ + wet(nb_, IR_PORCH, -16), T["snap"] + 0.03, 0.3)
# H7: the finger lifts: the round button springs back (a small dry click) on the stop
sw = load(S + "fs-348225_482507.mp3", 0.0, 0.12)
hit(lp(sw, 6000, 2), T["stop"] + 0.005, -22, 0.05, -20, ir=IR_PORCH, fo=0.04)
# H7-H8: a far scooter on the main road, left to right; cut dead with the lane at 9.20
sc_ = load(S + "fs-828204_9616576.mp3", 0.2, 4.8)
sc_ = lp(hp(sc_, 150, 2), 2800, 2); sc_ = fade(rel_peak(sc_, -24) * db(np.interp(np.arange(len(sc_)) / SR,
                                     [0, 2.4, 3.2, 4.8], [0, 0, -6, -30])), 0.3, 0.6)
m = len(sc_); a = np.linspace(-0.7, 0.6, m) * np.pi / 4 + np.pi / 4
cutg = gate(-1, T["cut_in"], 2 / FPS)[int(T["scooter"] * SR):][:m]
fx.put_st(sc_ * np.cos(a) * cutg, sc_ * np.sin(a) * cutg, T["scooter"])
# H8: three boys' chappals slapping away down the lane (toward picture right), out of step, receding: darker and
#     quieter; the smallest (lighter, higher, a step behind) is the last one heard. CUT DEAD at 9.20.
RUN = ((1.0, 0.00, -0.15, 0.45, -19, 0.0, [0, -3, -9, -16]),      # file pos, start offset, pan from/to, level, semis, fade
       (6.0, 0.07, -0.05, 0.55, -20, -0.5, [0, -3, -10, -17]),
       (11.0, 0.21, -0.25, 0.35, -22, 2.0, [0, -2, -6, -10]))     # the smallest: last, fades least
for fs0, dt, p0, p1, lvl, semis, fd in RUN:
    r = load(S + "fs-273100_4181170.mp3", fs0, 1.4)
    if semis: r = shift(r, semis)
    mm = len(r); tt = np.arange(mm) / SR
    away = db(np.interp(tt, [0, 0.35, 0.8, 1.2], fd))
    dark = np.interp(tt, [0, 1.2], [1.0, 0.15])
    r = hp(r, 180, 2); r = r * dark + lp(r, 1400, 2) * (1 - dark)
    r = fade(rel_rms(r, lvl) * away, 0.01, 0.05)
    r = r + wet(r, IR_PORCH, -12)
    t0 = T["run"] + dt; r = r * gate(-1, T["cut_in"], 2 / FPS)[int(t0 * SR):][:len(r)]
    aa = np.linspace(p0, p1, len(r)) * np.pi / 4 + np.pi / 4
    fx.put_st(r * np.cos(aa), r * np.sin(aa), t0)
# H9: her left hand slides forward a hand's width on the tile (skin on stone, very soft), H9a > H9b
hs = load(S + "fs-371032_4541240.mp3", 1.80, 0.50)
hs = lp(hp(hs, 700, 2), 7000, 2) * env([(0, -30), (0.12, 0), (0.38, -2), (0.50, -40)], len(hs))
hs = fade(rel_rms(hs, -32), 0.05, 0.12)
fx.put(hs + wet(hs, IR_HALL, -18), T["hand"], -0.05)
# H9: one far crow, heard through the walls (inside now: top gone, quieter than an outside crow)
cw = load(S + "fs-249567_2474372.mp3", 9.30, 0.75)
cw = lp(hp(cw, 300, 2), 2200, 2)
hit(cw, T["crow"], -21, -0.35, -12, fi=0.01, fo=0.12, thr=-24)
# H9 v8: the fingers reach and stop (H9b > H9c): a shorter, softer slide of the same skin on stone
hs2 = load(S + "fs-371032_4541240.mp3", 2.60, 0.30)
hs2 = lp(hp(hs2, 700, 2), 6000, 2) * env([(0, -30), (0.06, 0), (0.20, -4), (0.30, -40)], len(hs2))
hs2 = fade(rel_rms(hs2, -36), 0.03, 0.08)
fx.put(hs2 + wet(hs2, IR_HALL, -18), T["hand2"], -0.05)

# =============== 4. VOICES (approved takes, v1 times) ===============
voice = Bus(); vm = Bus(); vb = Bus()
def lvl(x, d):
    act = x[np.abs(x) > 0.02 * np.abs(x).max()]; return x / rms(act) * db(SPEECH + d)
mvh = hp(mv, 80, 2); bvh = hp(bv, 80, 2)
at, a_, b_ = VPLAN["m1"]; p1 = fade(lvl(mvh[int(a_ * SR):int(b_ * SR)], -0.5), 0.005, 0.04)
at, a_, _ = VPLAN["m1"]; m1x = (p1 + wet(p1, IR_HALL, -19), at, 0.15)
at, a_, _ = VPLAN["m2"]; p2 = fade(lvl(mvh[int(a_ * SR):], +1.0), 0.03, 0.04); m2x = (p2 + wet(p2, IR_HALL, -19), at, 0.0)
at, a_, _ = VPLAN["boy"]; bb = fade(lvl(bvh[int(a_ * SR):], 0.0), 0.02, 0.05); bx = (bb + wet(bb, IR_PORCH, -16), at, 0.1)
m1_at = VPLAN["m1"][0]; br = mvh[int((0.70 - m1_at) * SR):int((1.12 - m1_at) * SR)]
br = shift(br, -1.5)[: int((T["snap"] - 0.02 - T["breath"]) * SR)]
br = fade(lvl(br, -13), 0.04, 0.10); brx = (br + wet(br, IR_HALL, -24), T["breath"], 0.05)
# H9 v8: her faint, shallow breathing on the floor (alive): her own take's two pants (reel 0.26-0.70, 0.70-1.12), a
#     tone lower, soft onsets, shortened to shallow, dark and far down; alternated so no two are the same
P_A = mvh[int((0.30 - m1_at) * SR):int((0.66 - m1_at) * SR)]; P_B = mvh[int((0.72 - m1_at) * SR):int((1.10 - m1_at) * SR)]
h9b = []
for k_, t_ in enumerate(H9_BREATHS):
    b_ = shift(P_A if k_ % 2 == 0 else P_B, -2.0)
    b_ = lp(b_, 2600, 2) * env([(0, -24), (0.10, 0), (len(b_) / SR * 0.6, -3), (len(b_) / SR, -30)], len(b_))
    b_ = fade(lvl(b_, -25 + (-1.5 if k_ == 2 else 0)), 0.06, 0.10)
    h9b.append((b_ + wet(b_, IR_HALL, -20), t_, 0.0))
for x_, t_, p_ in (m1x, m2x, brx, *h9b): voice.put(x_, t_, p_); vm.put(x_, t_, p_)
voice.put(*bx); vb.put(*bx)

# =============== 5. MASTER ===============
os.makedirs("stems/v8", exist_ok=True)
def write(path, a, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", codec, path], input=a.astype(np.float64).tobytes(), check=True)
def limit(path_in, path_out):   # bus limiter, 4x oversampled, -1.9 dBFS; lookahead compensated
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path_in, "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", path_out], check=True)
gm_ = db(MASTER)
st = {"bell": bus_bell.arr(), "beds": beds.arr(), "fx": fx.arr(), "voice": voice.arr(),
      "voice-mummy": vm.arr(), "voice-boy": vb.arr()}
for k_, a in st.items(): write(f"stems/v8/{k_}.wav", (a * gm_)[: int(END * SR)], "pcm_f32le")
mix = (st["bell"] + st["beds"] + st["fx"] + st["voice"]) * gm_
fo_ = np.cos(np.clip((np.arange(N) / SR - T["fade"]) / (END - T["fade"]), 0, 1) * np.pi / 2)[:, None] ** 2
mix = mix * fo_                                       # the fade to black, sound with picture (11.20 to 11.60)
print("pre-limiter peak mix dBFS: %.1f" % (20 * np.log10(np.abs(mix).max())))
write("stems/v8/_pre.wav", mix, "pcm_f32le"); limit("stems/v8/_pre.wav", "stems/v8/_lim.wav")
full = load("stems/v8/_lim.wav", ch=2).T
write("hook-v8.wav", full[: int(END * SR)])
for f_ in ("_pre", "_lim"): os.remove(f"stems/v8/{f_}.wav")

r3 = lambda v: round(float(v), 3)  # noqa: E731
meta = {
    "version": "hook v8 (v2 plan, re-ordered and fixed per FIX-HOOK-V8-BUILD-BRIEF.md)",
    "length_s": END, "fps": FPS,
    "note": "Reel clock, seconds. Order H6 > H7 > H6c > H8 > H9; the hook ends on a 0.4 s fade to black (picture and "
            "sound) from 'fade' to length_s. No dissolve, no young bell, no tail. Voice lines and their times are "
            "unchanged from hook-final.json.",
    "lines": [dict(ln) for ln in v1["lines"]],
    "words": v1["words"] + " Boy's words (Whisper, v8): 'Aa rahi hai' 5.22-6.16, 'Bhaag' 6.32-6.88, 'bhaag' 7.02-7.42.",
    "sounds": {k_: r3(T[k_]) for k_ in ("creak", "phone", "slap", "catch", "knee", "gasp", "thud", "breath",
                                         "giggle_muff", "snap", "giggle", "h7", "stop", "h6c", "scooter", "h8", "run",
                                         "cut_in", "hand", "hand2", "crow", "fade")},
    "h9_breaths": H9_BREATHS,
    "h9_clock": "Freesound 666582 (Greaseball, CC0), first tick %.2f, then every 1.00 s (the recording's own)" % CLOCK_FIRST,
    "bell": {"kind": "two-tone ding-dong chime, held: repeats every period", "period_s": BELL_PERIOD,
             "dong_after_ding_s": r3(dong_at), "dings": STRIKES, "dongs": DONGS,
             "perspective": {"inside (H1-H4)": [0.0, T["thud"]], "muffled, her ears (H5)": [T["thud"], T["snap"]],
                             "through the door, porch (H6-H7)": [T["snap"], T["stop"]]},
             "stop": T["stop"], "stop_note": "the 'ding' struck at %.2f is cut dead at the lift (25 ms): the dong never comes" % STRIKES[-1]},
    "sound_notes": {
        "thud": "her forehead hits the floor (H4 > H5 hard cut ON it, 50 % point at the cut + 3 ms)",
        "knee": "H4 F3, knees and palms on the tile: small dull knocks, not a thud",
        "giggle_muff": "the boys' laughter through the shut door from her floor, J-cut into H6 (rises to the snap)",
        "snap": "cut outside: the bell and the laughter snap open; a fresh 'ding' at %.2f" % min(s for s in STRIKES if s >= T["snap"]),
        "stop": "H7: the finger lifts on the first 'Bhaag': the bell STOPS DEAD, the button clicks back",
        "h6c": "back on the porch: the near boys turn on the second 'bhaag'; the giggle goes on",
        "run": "chappals 4 frames before H8, three runners out of step, receding; the smallest last; the giggle recedes",
        "cut_in": "H8 > H9 hard cut inside: lane, birds, scooter and chappals cut dead (2-frame fade); room tone, clock, her breath",
        "hand": "H9a > H9b, her hand slides on the tile (very soft)",
        "hand2": "H9b > H9c, the fingers reach and stop (softer still)",
        "crow": "one far crow through the walls",
        "fade": "fade to black, picture and sound together"},
    "files": {"mix": "hook-v8.wav", "stems": {k_: f"stems/v8/{k_}.wav" for k_ in st}},
}
json.dump(meta, open("hook-v8.json", "w"), indent=1)
print("wrote hook-v8.wav (%.2f s), hook-v8.json, stems/v8/" % END)
