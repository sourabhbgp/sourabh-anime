"""Reel 14 Darwaza, hook (scene 1, 0.00 to 9.60 s incl. the 1 s dissolve into scene 2): the sound bed.

Run from this folder (all three):
  ../../../../.venv-voice/bin/python mix_hook.py            plan timing, no voices: hook-bed.wav (9.60 s) + hook-tail.wav
  VOICE=A ../../../../.venv-voice/bin/python mix_hook.py    voices from ../../voice/picks.json   -> hook-mix-A.wav
  VOICE=B ../../../../.venv-voice/bin/python mix_hook.py    voices from ../../voice/picks-B.json -> hook-mix-B.wav
Plan: ../../director/PLAN-hook.md (Heard column, times). Sources: src/ (Freesound CC0, CUES.md). No music, no
ElevenLabs. hook-tail.wav = 3.0 s more (the young bell ringing on, the dusk lane fading) for the scene 2 join.
With voices the timeline is VOICE-LED from H6 on: H6 holds the ringleader's whole line, the bell stops right after
"Bhaag, bhaag!", and every later cue (stop, run, moth, scooter, crow, young bell, end) moves by the same SHIFT.

Level reference: the scene's speech = active RMS -20 dBFS before the master gain (reel 11 hook convention). Every level
below is "dB relative to speech". MASTER brings speech to about -14 LUFS.
"""
import os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
END = 9.60            # 8.6 s hook + 1 s dissolve into scene 2
TAIL = 3.0
N = int((END + TAIL) * SR)
S = "src/"
SPEECH = -20.0        # dBFS RMS reference
MASTER = 7.5          # dB: the voiced mixes measure -14 LUFS integrated

VOICE = os.environ.get("VOICE", "")   # "", "A" or "B"

# ---------------- timeline (reel clock, seconds; 30 fps; plan PLAN-hook.md) ----------------
T = dict(
    # voices (the other agent's takes): spaces kept clear here
    v_mummy1=(0.15, 1.20),     # "Aa rahi hoon..."
    v_mummy2=(2.05, 2.95),     # "...aa rahi hoon!" louder
    v_boy=(5.25, 6.30),        # "Aa rahi hai! Bhaag, bhaag!" (laughing)
    creak=1.32,                # H2 cut 1.30: she pushes down on the armrest
    phone=1.72,                # the phone slides off her lap onto the seat
    step1=2.10, slap1=2.20,    # H3a cut 2.00, footfall 3 frames after the cut
    step2=2.70, slap2=2.79,    # H3b cut 2.60
    catch=2.93,                # step two: slipper toe catches the curled runner corner
    gasp=3.24,                 # H4 (3.20): she pitches forward, sharp intake of breath
    thud=4.000,                # H5 hard cut ON the thud, frame exact
    snap=4.900,                # H6 hard cut: sound snaps back sharp, outside
    giggle=4.90,
    stop=6.400,                # H7: the finger lifts, the bell STOPS DEAD (cut sits on the stop)
    run=6.52,                  # chappals slapping away
    moth=7.45,                 # H8 (7.20): moth ticking the porch lamp
    scooter=7.20,              # far scooter, passes ~8.6
    crow=8.20,                 # one far crow
    young_bell=9.05,           # inside the dissolve (8.6 to 9.6): the young bell starts ringing
)

rng = np.random.default_rng(14)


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
def rel_peak(x, d): return x / (np.abs(x).max() + 1e-12) * db(SPEECH + 9 + d)   # speech peaks ~ RMS + 9
def rel_rms(x, d): return x / rms(x) * db(SPEECH + d)
def shift(x, semis):
    r = 2 ** (semis / 12); idx = np.arange(0, len(x) - 1, r)
    return np.interp(idx, np.arange(len(x)), x)
def drift(n, depth_db, period, seed):           # slow random gain ride, never periodic
    r = np.random.default_rng(seed); k = int(n / SR / period) + 3
    return db(np.interp(np.arange(n), np.linspace(0, n, k), r.normal(0, depth_db / 2, k)))
def env(points, n):                              # gain curve from (time, dB) points, reel clock
    t = np.array([p[0] for p in points]) * SR; g = np.array([p[1] for p in points])
    return db(np.interp(np.arange(n), t, g))
def onset(x, thr_db=-30):                        # first sample within thr of the peak (skip pre-roll)
    e = np.abs(x); pk = e.max(); return int(np.argmax(e > pk * db(thr_db)))


# ---------------- voices: read the picks, find the phrases, move the timeline ----------------
VDIR = "../../voice/"
VPLAN = None
if VOICE:
    import json
    picks = json.load(open(VDIR + ("picks.json" if VOICE == "A" else "picks-B.json")))
    take = lambda beat: picks.get("_beats", {}).get(beat, picks["s01"])
    def e20(x):
        h = int(0.02 * SR); return np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + h] ** 2)) + 1e-12)
                                             for i in range(0, len(x) - h, h)])
    mf = VDIR + "beats/" + take("01-mummy-aa-rahi") + "/01-mummy-aa-rahi.wav"
    bf = VDIR + "beats/" + take("01-boy-bhaag") + "/01-boy-bhaag.wav"
    mv, bv = load(mf), load(bf)
    # Mummy: split at the longest quiet run in the middle (between "Aa rahi hoon..." and "aa rahi hoon!")
    e = e20(mv); pk = e.max(); q = e < pk - 38
    best, cur, at = (0, 0), 0, 0
    for i in range(len(e) // 4, 3 * len(e) // 4):
        cur = cur + 1 if q[i] else 0
        if cur > best[0]: best = (cur, i)
    split = (best[1] - best[0] / 2 + 0.5) * 0.02
    w1 = (np.argmax(e > pk - 25) * 0.02)
    j = int(split / 0.02); w2 = (j + np.argmax(e[j:] > pk - 25)) * 0.02
    m_end = (len(e) - np.argmax(e[::-1] > pk - 30)) * 0.02
    # Boy: lead laugh, a short gap, then the words; keep 0.3 s of the lead laugh on the snap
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
    b_end = (len(e) - np.argmax(e[::-1] > pk - 25)) * 0.02      # end of "...bhaag!"
    b_at = 4.95                                                  # the take (from b_from) starts just after the snap
    # each entry: (reel time where the slice starts, slice from, slice to) in seconds of the take
    VPLAN = dict(m1=(0.15 - w1, 0.0, split), m2=(2.05 - (w2 - split), split, None), boy=(b_at, b_from, None),
                 files=(mf, bf))
    T["v_mummy1"] = (0.15, 0.15 + split - w1)
    T["v_mummy2"] = (2.05, 2.05 + m_end - w2)
    T["v_boy"] = (b_at + b_words - b_from, b_at + b_end - b_from)
    SHIFT = max(0.0, T["v_boy"][1] + 0.10 - T["stop"])          # finger off right after "bhaag!"
    for k in ("stop", "run", "moth", "scooter", "crow", "young_bell"): T[k] += SHIFT
    T["gasp"] = T["v_mummy2"][1] - 0.07      # sound QA 2026-12-04: the intake as "hoon!" decays; 0.2 s clear before the thud
    T["breath"] = T["thud"] + 0.36           # her own stunned breath on the floor (H5), cut by the snap
    END += SHIFT; N = int((END + TAIL) * SR)
    print("voices %s: mummy %s + %s, boy %s; SHIFT %.2f s, END %.2f" % (VOICE, mf.split("/")[-2], "", bf.split("/")[-2], SHIFT, END))
    print("  T:", {k: (tuple(round(x, 2) for x in v) if isinstance(v, tuple) else round(v, 2)) for k, v in T.items()})


def make_ir(rt60, length=1.2, bright=6000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    r = np.random.default_rng(seed); ir = r.normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    for ms, g in ((7, .5), (11, .35), (17, .25), (23, .18)):   # early taps
        ir[int(ms * SR / 1000)] += g
    return ir


IR_HALL = make_ir(0.7)                  # her hall, tiled floor (same as reel 11 hall)
IR_FAR = make_ir(1.6, 2.0, 1800, 5)     # her stunned ears: far, smeared
IR_PORCH = make_ir(0.35, 0.6, 5000, 7)  # outside at the door: porch walls, open lane


def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):
        i = int(round(t * SR)); x = x[: max(0, N - i)]
        a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_st(self, l, r, t):
        i = int(round(t * SR)); n = min(len(l), N - i)
        self.L[i:i + n] += l[:n]; self.R[i:i + n] += r[:n]
    def arr(self): return np.stack([self.L, self.R], 1)


def gate(t0, t1, xf=0.02):            # 0..1 window over the reel clock, equal-power edges of xf seconds
    t = np.arange(N) / SR
    up = np.clip((t - (t0 - xf / 2)) / xf, 0, 1); dn = np.clip(((t1 + xf / 2) - t) / xf, 0, 1)
    return np.sin(np.minimum(up, dn) * np.pi / 2)


# Voice clearance: the beds and the bell ride down under the planned lines (dB), glide in 120 ms.
def clear_curve(depth):
    pts = [(0, 0)]
    for k in ("v_mummy1", "v_mummy2", "v_boy"):
        a, b = T[k]; pts += [(a - 0.12, 0), (a, depth), (b, depth), (b + 0.25, 0)]
    pts += [(END + TAIL, 0)]
    return env(sorted(pts), N)


# =============== 1. THE BELL: one continuous press, three perspectives ===============
# fs-440870 "Doorbell ringing - Close": an AC mains bell (hammer at 100 Hz = 50 Hz mains, as old Indian doorbells),
# one unbroken press from file 2.36 s to its release at about 9.14 s. Frame 0 is mid-ring; the release lands on H7.
raw = load(S + "fs-440870_1751509.mp3")
h = int(0.020 * SR); hop = int(0.002 * SR)                # 20 ms windows (two hammer cycles), 2 ms hop
e20 = np.array([20 * np.log10(rms(raw[i:i + h])) for i in range(0, len(raw) - h, hop)])
steady = np.median(e20[int(4.0 / 0.002):int(8.5 / 0.002)])
k = int(8.6 / 0.002)
while not np.all(e20[k:k + 30] < steady - 6): k += 1     # release = ring 6 dB under steady and staying under
REL = k * 0.002 - 0.008                                    # last full hammer strike (measured: full ring to 6.395)
RING0 = 2.42                                               # first full ring after the press's attack
if T["stop"] <= REL - RING0:
    B0 = REL - T["stop"]                                   # file time at reel 0.00: one unbroken stretch
    bell = load(S + "fs-440870_1751509.mp3", B0, T["stop"] + 0.6)
    BELL_FILE = (B0, REL)
else:                                                      # voice-led timeline is longer than the press: ONE splice
    extra = T["stop"] - (REL - RING0)                      # inside the steady ring (equal power, 80 ms, phase matched)
    src = load(S + "fs-440870_1751509.mp3", RING0, REL - RING0 + 0.6)
    m = int((REL - RING0) * 0.45 * SR); xf = int(0.08 * SR); b = m - int(extra * SR)
    ref = src[m - xf:m]; best = max(range(-480, 481, 4), key=lambda d: np.dot(ref, src[b - xf + d:b + d]))
    b += best
    w = np.sin(np.linspace(0, np.pi / 2, xf))
    bell = np.concatenate([src[:m - xf], src[m - xf:m] * w[::-1] + src[b - xf:b] * w, src[b:]])
    BELL_FILE = (RING0, REL)
    print("bell spliced once at reel %.2f s (%.2f s of the press reused)" % ((m - xf) / SR, extra))
bell = hp(bell, 150, 2)
nb = int(T["stop"] * SR)
dec = np.ones(len(bell)); tt = np.arange(len(bell) - nb) / SR
dec[nb:] = np.exp(-6.91 * tt / 0.12)                       # STOPS DEAD: gong damped to -60 dB in 0.12 s
bell = bell * dec
bell = bell / rms(bell[: nb]) * db(SPEECH)                 # running ring = speech RMS before perspective gains

bus_bell = Bus()
inside = lp(bell, 9000, 2)
inside = inside + wet(np.pad(inside, (0, 0)), IR_HALL, -8)          # box above the door, hall 5 m: fairly wet
muff = lp(bell, 1600, 2); muff = lp(muff, 2000, 2)                   # her ears after the thud: top gone (bell partials kept),
muff = wet(muff, IR_FAR, -1) + muff * 0.45                           # far and smeared
muff = muff / rms(muff[:nb]) * rms(inside[:nb])                      # same loudness as inside before the gain
door = lp(hp(bell + wet(bell, IR_HALL, -13), 220, 2), 3000, 2)       # through the shut wooden door, from the porch
door = door + wet(door, IR_PORCH, -14)
n = len(bell)
def seg(x, t0, t1): return x * gate(t0, t1, 0.02)[:n]
ride = clear_curve(-2)[:n]
# levels vs speech: inside -7 in the clear, -9 under her lines; muffled far -19; door -6 (-8 under the boy)
pre_hit = env([(0, 0), (T["thud"] - 0.17, 0), (T["thud"] - 0.15, -4), (T["thud"], -4), (T["thud"] + 0.01, 0), (20, 0)], n)
bus_bell.put(seg(inside, -1, T["thud"]) * db(-7) * ride * pre_hit, 0.0, -0.3)
bus_bell.put(seg(muff, T["thud"], T["snap"]) * db(-19), 0.0, -0.15)   # 12 dB under the inside ring
bus_bell.put(seg(door, T["snap"], 20) * db(-6) * ride, 0.0, -0.1)

# the young bell, years earlier: the same bell, the same press, its real start; heard across the lane through the door
yb = load(S + "fs-440870_1751509.mp3", 2.20, 4.2)
yb = hp(yb, 150, 2); yb = yb / rms(yb[int(0.3 * SR):]) * db(SPEECH)
yb = lp(hp(yb + wet(yb, IR_HALL, -10), 220, 2), 3400, 2)
yb = yb + wet(yb, IR_PORCH, -12)
yo = onset(yb, -20)
bus_bell.put(fade(yb[yo - int(0.01 * SR):], 0.01, 0.3) * db(-13), T["young_bell"] - 0.01, -0.05)

# =============== 2. BEDS (unlooped real recordings, slow drift) ===============
beds = Bus()
t = np.arange(N) / SR
# 2a. the hall: night apartment room tone (kyles), hum notched; inside 0 to 4.9 (muffled 4.0 to 4.9)
room = load(S + "fs-635732_612689.mp3", 86.5, END + TAIL + 0.2)[:N]
room = notch(notch(hp(room, 130), 200), 300)
room = rel_rms(room, -31) * drift(len(room), 2.0, 1.6, 1)
room_in = room * gate(-1, T["thud"], 0.03)[:len(room)]
room_mf = lp(room, 400) * db(-4) * gate(T["thud"], T["snap"], 0.02)[:len(room)]
beds.put(room_in + room_mf, 0.0, 0.05)
# 2b. the dusk lane (felix.blume, dusk neighbourhood, far traffic, birds settling). One file position runs the
#     whole hook: through the walls inside (0 to 4.9), open outside from the snap (4.9 on), thinning in the dissolve.
lane_l = load(S + "fs-689356_1661766.mp3", 21.5, END + TAIL + 0.2)[:N]
lane_r = load(S + "fs-689356_1661766.mp3", 1.0, END + TAIL + 0.2)[:N]
g = drift(N, 2.5, 2.2, 3)
def lane_pair(f_lo, f_hi, lvl):
    return (rel_rms(lp(hp(lane_l, f_lo, 4), f_hi, 2), lvl) * g, rel_rms(lp(hp(lane_r, f_lo, 4), f_hi, 2), lvl) * g)
wl, wr = lane_pair(120, 1100, -35)                 # through the walls, far and dark
ol, orr = lane_pair(200, 8000, -24)                # outside, open: the lane at dusk (road rumble cut)
w_in = gate(-1, T["thud"], 0.03) + db(-6) * gate(T["thud"], T["snap"], 0.02)
lane_out = env([(0, 0), (T["snap"], 0), (T["v_boy"][0] - 0.12, 0), (T["v_boy"][0], -4), (T["v_boy"][1], -4),
                (T["v_boy"][1] + 0.3, 0), (T["stop"], 0), (T["stop"] + 0.05, -3),  # the silence after the bell
                (T["stop"] + 1.0, -3), (T["stop"] + 2.0, 0), (END - 1.0, 0), (END, -5), (END + TAIL, -24)], N) * gate(T["snap"], 30, 0.02)
beds.put_st(wl * w_in + ol * lane_out, wr * w_in * 0.85 + orr * lane_out * 0.9, 0.0)
# 2c. birds settling (fs-562250 Alibaug village evening, file 96.3 s + reel time: heard 104.5 to 110 s, chirps only, wash cut at 2 kHz)
bd = load(S + "fs-562250_2674794.mp3", 96.3, END + TAIL + 0.2)[:N]
bd = rel_rms(lp(hp(bd, 2000, 4), 8000, 2), -33) * drift(len(bd), 2.0, 1.3, 9)
bd = bd * env([(0, -80), (T["stop"] + 0.7, -80), (T["stop"] + 1.7, 0), (END - 0.5, 0), (END + TAIL, -12)], N)[:len(bd)]
beds.put(bd, 0.0, 0.3)

# =============== 3. FOLEY AND STORY SOUNDS ===============
fx = Bus()
def hit(x, at, lvl, pan=0.0, room_db=-16, ir=IR_HALL, fi=0.002, fo=0.03, thr=-30):
    """place a hit so its onset (not the file's pre-roll) lands on `at`; lvl = peak vs speech peak (dB)"""
    o = onset(x, thr); x = fade(x[max(0, o - int(0.004 * SR)):], fi, fo)
    x = rel_peak(x, lvl); x = np.concatenate([x, np.zeros(int(0.6 * SR))])
    fx.put(x + (wet(x, ir, room_db) if room_db is not None else 0), at - 0.004, pan)

# H2: chair creak as she pushes down on the armrest (plastic chair: the bright part of the creak only)
cr = load(S + "fs-276473_3327014.mp3", 0.70, 0.50)
hit(hp(shift(cr, 1.0), 350, 2), T["creak"], -3, 0.25, -14, fo=0.12)    # QA: was -8, buried under her words
# H2: the phone's soft drop onto the seat (short knock, top rolled off: soft)
ph = load(S + "fs-723792_8331855.mp3", 0.05, 0.6)
hit(lp(ph, 4500, 2), T["phone"], -6, 0.2, -16, fo=0.1)                 # QA: was -9
# H3: two hurried steps in worn rubber slippers on tile: sole contact + the slipper slapping the heel
st1 = load(S + "fs-260120_1480854.mp3", 2.66, 0.35); st2 = load(S + "fs-260120_1480854.mp3", 3.99, 0.35)
sl1 = load(S + "fs-452865_9101469.mp3", 2.18, 0.30); sl2 = load(S + "fs-452865_9101469.mp3", 2.68, 0.30)
hit(st1, T["step1"], -6, -0.05, -15, fo=0.08)
hit(shift(sl1, -0.5), T["slap1"], -5, -0.05, -15, fo=0.08)
hit(shift(st2, 0.6), T["step2"], -5, -0.1, -15, fo=0.08)
hit(sl2, T["slap2"], -5, -0.1, -15, fo=0.08)
# H3b: the toe catches the curled coir runner (scuff + drag, cut short)
sc = load(S + "fs-260114_1480854.mp3", 11.25, 0.40)
hit(sc, T["catch"], 1, -0.12, -15, fo=0.12)                             # QA: was -4, masked by "aa"
# H4: sharp intake of breath (a woman's gasp, a semitone down for her age)
if VPLAN is None:
    gp = load(S + "fs-471875_9930452.mp3", 0.0, 0.8)
    hit(hp(shift(gp, -1.0), 140, 2), T["gasp"], -5, -0.15, -16, fi=0.01, fo=0.08, thr=-24)
else:                                     # the short sharp intake only; ends before the bell's pre-thud dip
    gp = load(S + "fs-471875_9930452.mp3", 0.18, 0.13)
    hit(hp(shift(gp, -1.0), 140, 2), T["gasp"], -7, -0.15, -16, fi=0.005, fo=0.05, thr=-24)
# H5: THE THUD. Her forehead on the tile (head knock) + her body landing (low) + a floor bang for the 1-3 kHz body.
#     On the floor with her: close, dry, a little hall. Tail cut (family audience). 25 % saturated copy for phones.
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
_low = lp(th, 150, 4); _mid = sosfilt(butter(2, [150, 3000], "band", fs=SR, output="sos"), th)
_mid = np.tanh(5 * _mid / np.abs(_mid).max()) / np.tanh(5) * np.abs(th).max()
th = _low * db(-5) + (th - _low) + _mid                              # QA 2026-12-04: the body a phone can play
_a = np.abs(th).max(); th = np.tanh(2.5 * th / _a) / np.tanh(2.5) * _a  # soft clip on its own stem (denser, same peak)
th = fade(th, 0.0005, 0.08)
th = rel_peak(th, 3.0)
thz = np.concatenate([th, np.zeros(int(0.6 * SR))])
pk50 = int(np.argmax(np.abs(thz) > 0.5 * np.abs(thz).max()))        # the hit's 50 % point lands on the cut + 3 ms
fx.put(thz + wet(thz, IR_HALL, -20), T["thud"] + 0.0029 - pk50 / SR, -0.1)   # 50 % point at the cut + 3 ms   # measured: its 50 % point lands at the cut + 3 ms
# H6: the boys laughing at the door (a group, outdoors) + one boy near, bent double; down under the ringleader's line,
#     then off with the run. Real kids' laughter, no comic sound.
GD = max(2.4, T["stop"] - T["giggle"] + 0.8)
gr = load(S + "fs-480702_2524442.mp3", 1.30, GD)
nb_ = load(S + "fs-371342_5302340.mp3", 1.20, 0.45)   # one near boy's burst, right on the snap, done before the line
lg = env([(0, -9), (T["v_boy"][0] - T["giggle"] - 0.12, -9), (T["v_boy"][0] - T["giggle"], -19),
          (T["v_boy"][1] - T["giggle"], -19), (T["stop"] - T["giggle"], -14), (T["stop"] - T["giggle"] + 0.3, -26),
          (T["stop"] - T["giggle"] + 0.6, -60), (GD, -80)], len(gr))
gr = fade(rel_rms(hp(gr, 150, 2), 0) * lg, 0.01, 0.2)
nb_ = fade(rel_rms(hp(nb_, 150, 2), -11), 0.005, 0.12)
fx.put(gr + wet(gr, IR_PORCH, -14), T["giggle"], -0.2)
fx.put(nb_ + wet(nb_, IR_PORCH, -16), T["giggle"] + 0.03, 0.3)
# H7: the finger lifts off the switch: a small dry click on the stop
sw = load(S + "fs-348225_482507.mp3", 0.0, 0.12)
hit(lp(sw, 6000, 2), T["stop"] + 0.005, -22, 0.05, -20, fo=0.04)
# H7-H8: three pairs of chappals slapping away on the lane, the smallest last; each runs off, darker and fainter
for j, (fs0, dt, pan, lvl) in enumerate(((1.0, 0.00, -0.25, -19), (6.0, 0.10, 0.2, -21), (11.0, 0.42, 0.05, -23))):
    r = load(S + "fs-273100_4181170.mp3", fs0, 2.2)
    m = len(r); tt = np.arange(m) / SR
    away = db(np.interp(tt, [0, 0.4, 1.0, 1.7, 2.2], [0, -4, -12, -22, -40]))
    dark = np.interp(tt, [0, 2.2], [1.0, 0.0])
    r = hp(r, 180, 2); r = r * dark + lp(r, 1400, 2) * (1 - dark)
    r = fade(rel_rms(r, lvl) * away, 0.01, 0.2)
    fx.put(r + wet(r, IR_PORCH, -12), T["run"] + dt, pan)
# H8: a moth ticking the porch lamp (flutter + small taps), fainter as the camera pulls back
mo = load(S + "fs-131340_1513948.mp3", 1.85, 0.95)
mo = hp(mo, 900, 2); mo = fade(rel_peak(mo, -18), 0.01, 0.1)
fx.put(mo, T["moth"], 0.08)
mo2 = load(S + "fs-131340_1513948.mp3", 2.05, 0.75)
fx.put(fade(rel_peak(hp(mo2, 900, 2), -23), 0.01, 0.1), T["moth"] + 0.90, 0.08)
# H8: a far scooter passing on the main road (left to right), gone in the dissolve
sc_ = load(S + "fs-828204_9616576.mp3", 0.2, 4.8)
sc_ = lp(hp(sc_, 150, 2), 2800, 2); sc_ = fade(rel_peak(sc_, -23) * db(np.interp(np.arange(len(sc_)) / SR,
                                     [0, 2.4, 3.2, 4.8], [0, 0, -6, -30])), 0.3, 0.6)
m = len(sc_); a = np.linspace(-0.7, 0.6, m) * np.pi / 4 + np.pi / 4
fx.put_st(sc_ * np.cos(a), sc_ * np.sin(a), T["scooter"])
# H8: one far crow (house crow, Calcutta), one caw
cw = load(S + "fs-249567_2474372.mp3", 9.30, 0.75)
cw = lp(hp(cw, 300, 2), 5000, 2)
hit(cw, T["crow"], -15, -0.45, -18, fi=0.01, fo=0.12, thr=-24)

# =============== 4. VOICES (the voice agent's picked takes, when VOICE is set) ===============
voice = Bus()
have_voice = VPLAN is not None
if have_voice:
    mf, bf = VPLAN["files"]
    def lvl(x, d):
        act = x[np.abs(x) > 0.02 * np.abs(x).max()]; return x / rms(act) * db(SPEECH + d)
    mv = hp(load(mf), 80, 2); bv = hp(load(bf), 80, 2)
    at, a, b = VPLAN["m1"]; p1 = fade(lvl(mv[int(a * SR):int(b * SR)], -0.5), 0.005, 0.04)
    voice.put(p1 + wet(p1, IR_HALL, -19), at, 0.15)                  # H1, her hall, close
    at, a, _ = VPLAN["m2"]; p2 = fade(lvl(mv[int(a * SR):], +1.0), 0.03, 0.04)   # H3, louder (plan)
    voice.put(p2 + wet(p2, IR_HALL, -19), at, 0.0)
    at, a, _ = VPLAN["boy"]; bb = fade(lvl(bv[int(a * SR):], 0.0), 0.02, 0.05)
    voice.put(bb + wet(bb, IR_PORCH, -16), at, 0.1)                      # H6, at the door, porch
    # H5: her stunned breath on the floor = her own pant from the take (reel 0.70 to 1.12 in H1), 1.5 semitones
    # down (slower, winded), close and nearly dry (in her head: not muffled like the bell), ends at the snap
    m1_at = VPLAN["m1"][0]; br = mv[int((0.70 - m1_at) * SR):int((1.12 - m1_at) * SR)]
    br = shift(br, -1.5)[: int((T["snap"] - 0.02 - T["breath"]) * SR)]
    br = fade(lvl(br, -13), 0.04, 0.10)
    voice.put(br + wet(br, IR_HALL, -24), T["breath"], 0.05)          # H5 breath

# =============== 5. MASTER ===============
os.makedirs("stems", exist_ok=True)
def write(path, a, sr=SR):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(sr), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", path], input=a.astype(np.float64).tobytes(), check=True)
def limit(path_in, path_out):   # bus limiter, 4x oversampled, -1.9 dBFS; lookahead trimmed (sample exact)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path_in, "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", path_out], check=True)
g = db(MASTER)
tag = ("-" + VOICE) if VOICE else ""
sd = "stems" + ("/" + VOICE if VOICE else ""); os.makedirs(sd, exist_ok=True)
st = {"bell": bus_bell.arr() * g, "beds": beds.arr() * g, "fx": fx.arr() * g}
for k, a in st.items(): write(f"{sd}/{k}.wav", a[: int(END * SR)])
bed = st["bell"] + st["beds"] + st["fx"]
print("pre-limiter peak bed dBFS: %.1f" % (20 * np.log10(np.abs(bed).max())))
if not VOICE:
    write("stems/_bed_pre.wav", bed); limit("stems/_bed_pre.wav", "stems/_bed_lim.wav")
    full = load("stems/_bed_lim.wav", ch=2).T
    write("hook-bed.wav", full[: int(END * SR)])
    write("hook-tail.wav", full[int(END * SR): int((END + TAIL) * SR)])
else:
    vv = voice.arr() * g; write(f"{sd}/voice.wav", vv[: int(END * SR)])
    mix = bed + vv
    print("pre-limiter peak mix dBFS: %.1f" % (20 * np.log10(np.abs(mix).max())))
    write("stems/_mix_pre.wav", mix); limit("stems/_mix_pre.wav", "stems/_mix_lim.wav")
    full = load("stems/_mix_lim.wav", ch=2).T
    write(f"hook-mix{tag}.wav", full[: int(END * SR)])
    write(f"{sd}/tail.wav", full[int(END * SR): int((END + TAIL) * SR)])
for f in ("_bed_pre", "_bed_lim", "_mix_pre", "_mix_lim"):
    if os.path.exists(f"stems/{f}.wav"): os.remove(f"stems/{f}.wav")
print("bell file %.3f to %.3f s (release lands on %.2f); end %.2f s" % (BELL_FILE[0], BELL_FILE[1], T["stop"], END))
print("voice mixed:", have_voice)
