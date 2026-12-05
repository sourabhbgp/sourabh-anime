"""Reel 14 Darwaza, time jump + scene 3 r7 (BUILD-R7-BRIEF.md, qa-r6-audio.md #1, 2026-12-05): a copy of mix_s3_r6.py
(untouched). Only change: the two trolley thumps over the threshold 6 dB down (-5 > -11, -8 > -14 vs speech), so they
no longer drive the bus limiter 8 dB. Writes scene3-r7.wav, stems/r7/, scene3-r7.json.
r6 docstring follows:
Reel 14 Darwaza, time jump + scene 3 sound r6 (FIX-R6-SOUND-BRIEF.md, 2026-12-05): a copy of mix_s3_r4.py
(untouched) with every fix in reviews/qa-r5b-audio.md that lives in this scene:
- CLOCK: b3 is cut 0.65 s shorter: S3-01a now starts ON the first honk (3.95; was 4.60); everything from 01a on is
  0.65 s earlier. The second honk is dropped (it would run into "Beta, ek baar"); the honk on the cut is the outside
  one; the trolley thumps over the threshold play ON 01a (+0.10 / +0.26), where it is seen (#10).
- #1 + #8 his cab line: line gain 0 dB (was -2.5); close and full band on the cab-window close-up 04f/04g; the
  distance (low-pass blend to 4.5 kHz, at most -2 dB, the pan left) starts on the wide 04c; the idle -6/-6/-4/-10 from
  the slam to "ungli" on a base of SPEECH - 13 (was -1/+1/+3/-4 on SPEECH - 10); the lane 4 dB lower under L4.
- #2 beds: the lane base SPEECH - 15 (was - 7), +3 dB only on 01a's head before her line; idle base SPEECH - 13.
- #6 the sneaker on b2 (2.00): a soft rubber-sole slip and a heel tap on tile (fs-260114 + fs-260120, the hook's CC0
  recordings), -14 dB vs speech, hall IR -16, ending before his first word (2.10).
- #9 the breath catch is gone (no catch frames). #12 the lane over 4 kHz -5 dB from 05b on a 2.5 s ramp.
- END: no black. The scene ends with a 0.7 s equal-power fade under the S3 > S4 dissolve (t = out to out + 0.7);
  scene 4's clock starts at "out".
Run: ../../../../.venv-voice/bin/python mix_s3_r6.py  Writes scene3-r7.wav, stems/r7/, scene3-r7.json.
r4 docstring follows:
Reel 14 Darwaza, time jump + scene 3 sound r4 (BUILD-R4-BRIEF.md, 2026-12-04): a copy of mix_s3_r3.py (untouched).
t = 0 is the first frame of the soft fade S2-04b > S2S3-b1 (reel 19.033). No time-lapse. The hall in the cool morning:
room tone and the lane through the open door fade in under the fade (the score carries it alone, in the reel mix), the
cab idling outside from 0.6; S2S3-b2 (foot in) 2.0 with his rushing "Mummy, flight chhoot jayegi!" (03-beta-flight
split at its pause: part A), S2S3-b3 (the step) on "flight", the trolley rolling, a honk as he steps; wheels over the
threshold; S3-01a with the second honk, her "Beta, ek baar gale toh..."; S3-02f her arms open (2.0 s, no line); the
feet S3-02b/02c with "Pahunch ke phone karta hoon." (part B); S3-03a the empty step 2.5 s, wheels away; the SLAM;
S3-03c > 03c-cu (lane + idle only, 2.2 s); the tease on 03b; the cab close 04f/04g then the wide 04c (the cab drives
off left); "ungli" on S3-05a, 05b > 05b-cu > 05c-cu with one breath catch; 12-frame dissolve to black, 1.0 s black.
Run: ../../../../.venv-voice/bin/python mix_s3_r4.py  Writes scene3-r7.wav, stems/r7/, scene3-r7.json.
r3 docstring follows:
Reel 14 Darwaza, scene 3 sound r3 (BUILD-JOIN-R2-BRIEF.md, 2026-12-04): a copy of mix_s3_r2.py (untouched).
r3: t = 0 is the hard cut from S2-04 into the time-lapse on the hall (2.93 s): room tone under it, one soft half-second
per day (children far in the lane, crickets at night, rain on the window on the monsoon day, sparrows into the morning
lane), the cab idling from 2.2, wheels on the step 2.45/2.61, honks 2.77/2.93, the cut to S3-01a ON the second honk.
The cab scene: close (04f/04g) from the laugh, hard cut to the wide (04c) on "Jab tak", the cab drives off LEFT (pan
and idle follow it left), his voice further. Run: ../../../../.venv-voice/bin/python mix_s3_r3.py
Writes scene3-r3.wav, stems/r3/, scene3-r3.json.
r2 docstring follows:
Reel 14 Darwaza, scene 3 sound r2 (BUILD-JOIN-H-S3-BRIEF.md, 2026-12-04): a copy of mix_s3.py (r1, untouched).
r2: the scene clock starts on the 1.0 s S2-04 > S3-00 dissolve (t = 0 is its first frame). The morning lane (sparrows)
fades in under it, the trolley wheels thump over the step and the cab honks twice on S3-00, the cut to S3-01a at 1.80;
the empty-step beat (S3-03a) 0.5 s longer. Writes scene3-r2.wav, stems/r2/, scene3-r2.json.
r1 docstring follows:
Reel 14 Darwaza, scene 3 sound r1 (BUILD-S3-BRIEF.md, 2026-12-04): the new shot ORDER (feet touch before he walks
off) and tightened pauses, 13.93 s. Same mastering as ../s2/mix_s2.py (-14 LUFS, limiter). Voice: the approved cuts in
voice/s3/ (take s03-a, s3.json); his line 2 has its two inner pauses shortened by 0.08 s each, nothing else edited.

Run from this folder:  ../../../../.venv-voice/bin/python mix_s3.py
Writes scene3-r2.wav, stems/r2/*.wav (voice-mummy / voice-beta feed the lip flap), scene3-r2.json (times + frames).
Sounds: Freesound CC0 in src/ (ids in voice/s3/s3.json). No music.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR, FPS = 48000, 30
SPEECH, TARGET_LUFS = -20.0, -14.0
S = "src/"
VD = "../../voice/s3/"
LAY = json.load(open(VD + "s3.json"))


def load(name, start=0.0, dur=None, ch=1):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
    return x.reshape(-1, ch).T if ch > 1 else x
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def db(g): return 10 ** (g / 20)
def rms(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
def fade(x, i=0.005, o=0.02):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def drift(n, depth_db, period, seed):
    r = np.random.default_rng(seed); k = int(n / SR / period) + 3
    return db(np.interp(np.arange(n), np.linspace(0, n, k), r.normal(0, depth_db / 2, k)))
def make_ir(rt60, length=1.0, bright=7000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    r = np.random.default_rng(seed); ir = r.normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    return ir
IR_OUT = make_ir(0.35, 0.6, 6000, 5)                 # outside: short, open
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)


# ---------------- voice clips (speech starts at handle_pre inside each file) ----------------
V = {k: load(VD + LAY[k]["file"]) for k in ("03-mummy-gale", "03-beta-flight", "03-mummy-aaram-se", "03-beta-bilkul-nahi")}
PRE = {k: LAY[k]["handle_pre"] for k in V}
SP = {k: LAY[k]["speech"] for k in V}
# r4: his line 2 split at its pause: part A "Mummy, flight chhoot jayegi!" (file 0 to PRE+1.90), part B "Pahunch ke
# phone karta hoon." (from PRE+1.90; speech at PRE+2.08). Nothing else edited.
ph = LAY["03-beta-flight"]["measure"]["phrases_s"]
x = V["03-beta-flight"]; p0 = PRE["03-beta-flight"]
cut = p0 + (ph[1][1] + ph[2][0]) / 2 - 0.015
VA = fade(x[:int(cut * SR)], 0.0, 0.04); VB = fade(x[int(cut * SR):], 0.02, 0.02)
PRE_A, SP_A = p0, ph[1][1]                                  # speech 0 to 1.75
PRE_B, SP_B = p0 + ph[2][0] - cut, ph[2][1] - ph[2][0]     # speech starts 0.11 into part B, 0.96 s long
P4 = LAY["03-beta-bilkul-nahi"]["measure"]["phrases_s"]

# ---------------- the clock (t = 0: the S2-04b > S2S3-b1 fade starts) ----------------
T = {}
T["fade"], T["b1"], T["b2"] = 0.0, 1.0, 2.0
T["LA"] = 2.10                                          # "Mummy, flight chhoot jayegi!" (b2, foot in the sneaker)
T["b3"] = T["LA"] + ph[1][0]                            # on "flight": the step toward the door
T["LA_end"] = T["LA"] + SP_A
T["honk1"] = T["LA_end"] + 0.10                         # a honk as he steps
T["roll_in"] = T["b3"] + 0.10                           # the trolley rolling on the tile
T["s01a"] = T["honk1"]                                  # r6: cut to 01a ON the honk (b3 0.65 s shorter)
T["thump1"], T["thump2"] = T["s01a"] + 0.10, T["s01a"] + 0.26   # r6: wheels over the threshold, seen on 01a
T["sneaker"] = T["b2"]                                  # r6: his foot pushes into the sneaker
T["L1"] = T["s01a"] + 0.85                              # "Beta, ek baar gale toh..." (0.5 s more lane before it)
T["L1_end"] = T["L1"] + SP["03-mummy-gale"]
T["s02f"] = T["L1_end"] - 0.50                          # her arms open, hope stalling (2.0 s, no line)
T["s02b"] = T["s02f"] + 2.00                            # the feet: his hand to her feet
T["LB"] = T["s02b"] + 0.15                              # "Pahunch ke phone karta hoon."
T["touch"] = T["LB"] + 0.40                             # fingertips touch (S3-02c)
T["LB_end"] = T["LB"] + SP_B
T["wheels_away"] = T["LB_end"] + 0.15
T["s03a"] = T["s02b"] + 2.00                            # her back, arms open on the EMPTY step, 2.5 s
T["cab_door"] = T["s03a"] + 2.50                        # SLAM: front, her face breaks (S3-03c)
T["zoom03"] = T["cab_door"] + 0.40                      # push through to 03c-cu (0.6 s), cu from zoom03 + 0.6
T["pull03"] = T["cab_door"] + 2.10                      # cu > the wide 03b: she covers it (pull out 0.5 s)
T["L3"] = T["cab_door"] + 2.50                          # "Aaoge toh ghanti aaram se bajana!"
T["L3_end"] = T["L3"] + SP["03-mummy-aaram-se"]
T["L4"] = T["L3_end"] + 0.10                            # his laugh, "Bilkul nahi! Jab tak daantogi nahi,"
T["s04"] = T["L4"] + 0.30                               # the close at the cab window (04f/04g)
T["wide"] = T["L4"] + P4[1][0]                          # hard cut to the wide (04c) on "Jab tak"
T["cab_roll"] = T["wide"] + 0.20                        # the cab pulls away, off LEFT
T["ungli"] = T["L4"] + P4[2][0]                         # "ungli nahi hataunga!" on S3-05a
T["L4_end"] = T["L4"] + SP["03-beta-bilkul-nahi"]
T["smile"] = T["L4_end"] + 0.02                         # 05a > 05b (features)
T["zoom05"] = T["smile"] + 0.60                         # 05b > 05b-cu push through (0.7 s)
T["s05c"] = T["smile"] + 2.00                           # 05b-cu > 05c-cu: the smile fails
T["out"] = T["s05c"] + 3.50                             # 12-frame dissolve to black
T["end"] = T["out"] + 0.70                             # r6: the 0.7 s S3 > S4 dissolve (scene 4 starts at out)
T = {k: round(v, 3) for k, v in T.items()}
NF = int(round(T["end"] * FPS))
END = NF / FPS
N = int((END + 0.5) * SR)
tt = np.arange(N) / SR


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, N - i)]; a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_st(self, l, r, t):
        i = int(round(t * SR)); n = min(len(l), N - i); self.L[i:i + n] += l[:n]; self.R[i:i + n] += r[:n]
    def arr(self): return np.stack([self.L, self.R], 1)


# ---------------- voices: one gain for all (her first line as the reference) ----------------
g1 = V["03-mummy-gale"]; ref = g1[int(PRE["03-mummy-gale"] * SR):int((PRE["03-mummy-gale"] + SP["03-mummy-gale"]) * SR)]
act = ref[np.abs(ref) > 0.02 * np.abs(ref).max()]
vg = db(SPEECH + 1.0) / rms(act)
vm, vb = Bus(), Bus()
IR_HALLM = make_ir(0.55, 0.9, 7000, 8)                     # the hall inside (b1-b3)
ya = hp(VA, 80) * vg * db(-1.0)                            # part A: inside the hall, rushing, close-ish (legs in frame)
vb.put(ya + wet(ya, IR_HALLM, -17), T["LA"] - PRE_A, 0.05)
y1 = hp(V["03-mummy-gale"], 80) * vg                       # her line, her back to us at the door
vm.put(y1 + wet(y1, IR_OUT, -22), T["L1"] - PRE["03-mummy-gale"], -0.15)
yb = hp(VB, 80) * vg * db(-1.5)                            # part B: bent at her feet, on the step, close
vb.put(yb + wet(yb, IR_OUT, -19), T["LB"] - PRE_B, 0.1)
y3 = hp(V["03-mummy-aaram-se"], 80) * vg                   # front porch camera: close, calling out
vm.put(y3 + wet(y3, IR_OUT, -20), T["L3"] - PRE["03-mummy-aaram-se"], 0.0)
y4 = hp(V["03-beta-bilkul-nahi"], 80) * vg                  # r6: close and full band at the cab window (04f/04g)
t4 = np.arange(len(y4)) / SR + T["L4"] - PRE["03-beta-bilkul-nahi"]
y4 = y4 * db(np.interp(t4, [T["wide"], T["L4_end"]], [0, -2]))      # r6: distance from the wide 04c, at most -2 dB
w = np.clip((t4 - T["wide"]) / 1.2, 0, 1); y4 = y4 * (1 - w) + lp(y4, 4500) * w
y4 = y4 + wet(y4, IR_OUT, -16) * (1 + w)
pan4 = np.interp(t4, [T["wide"], T["ungli"]], [0.05, -0.65])          # the cab leaves left
a4 = (pan4 + 1) * np.pi / 4
vb.put_st(y4 * np.cos(a4), y4 * np.sin(a4), T["L4"] - PRE["03-beta-bilkul-nahi"])

# ---------------- beds: the cool morning hall, the lane through the open door, the cab idling ----------------
beds = Bus()
rt = load(S + "fs-635732_612689.mp3", 86.5, T["s01a"] + 1.5)
rt = hp(rt, 130); rt = rt / rms(rt) * db(SPEECH - 31)
rt = rt * np.interp(np.arange(len(rt)) / SR, [0, 0.3, 1.0, T["s01a"] - 0.2, T["s01a"] + 0.1, 99], [0, 0, 1, 1, 0.3, 0.3])
beds.put(rt, 0.0)
def padn(x): return np.pad(x, (0, max(0, N - len(x))))[:N]
_sp = load(S + "fs-223659_525245.mp3")                                   # r4: longer than the file from 4.0: loop
bl = padn(np.concatenate([_sp[int(4.0 * SR):], _sp[int(1.0 * SR):]]))   # once; the seam (30.1 s) is after the picture is black (stems are 0 there)
br = padn(np.concatenate([_sp[int(6.3 * SR):], _sp[int(1.0 * SR):]]))
g = drift(N, 2.0, 1.4, 7)
inside = np.clip((tt - T["s01a"] + 0.05) / 0.1, 0, 1)                    # through the door until the cut outside
ride = db(np.interp(tt, [0, 0.4, 1.4, T["s01a"], T["s01a"] + 0.15, T["L1"] - 0.3, T["L1"], T["L1_end"] - 0.3, T["L1_end"] + 0.2,
                         T["s03a"] - 0.3, T["s03a"] + 0.5, T["cab_door"], T["cab_door"] + 0.05,
                         T["L3"], T["L4"] - 0.3, T["L4"], T["L4_end"], T["L4_end"] + 1.0, T["out"], END],
                    [-40, -40, -6, -6, 3, 3, 0, 0, -8, -8, 0, -1.5, 0, 0, 0, -4, -4, 0, 0, -12]))
# r6: +3 on 01a head; -8 from her arms open (02f) through the feet so the score is heard (#2); -4 under L4
def lane(x): return x * inside + lp(x, 4500) * db(-3) * (1 - inside)
bl = lane(bl / rms(bl) * db(SPEECH - 15) * g) * ride; br = lane(br / rms(br) * db(SPEECH - 15) * g) * ride * 0.9   # r6: -15 (was -7)
top = db(np.interp(tt, [0, T["smile"], T["smile"] + 2.5, 99], [0, 0, -5, -5]))     # r6 #12: darker lane on the sad hold
def darker(x): lo = lp(x, 4000, 4); return lo + (x - lo) * top
beds.put_st(darker(hp(bl, 150)), darker(hp(br, 150)), 0.0)
IDLE0 = 0.6
idle = load(S + "fs-429405_4437257.mp3", 20.3 - T["cab_roll"] + IDLE0, END + 0.6)[:N]   # its pull-away sits at 20.3 s
idle = lp(hp(idle, 60), 4000); idle = idle / rms(idle) * db(SPEECH - 13)   # r6: -13 (was -10)
ti = tt[:len(idle)] + IDLE0
idle = idle * db(np.interp(ti, [IDLE0, IDLE0 + 1.6, T["s01a"] - 0.05, T["s01a"], T["cab_door"], T["cab_roll"],
                                T["cab_roll"] + 0.8, T["ungli"], T["out"], END], [-30, -9, -7, -6, -6, -6, -4, -10, -12, -30]))   # r6 #1, #2 (01a-02f -6: the score over it)
idle = idle * (1 - (1 - np.clip((ti - T["s01a"] + 0.05) / 0.1, 0, 1)) * 0.5)   # duller inside
pan_c = np.interp(ti, [0, T["cab_roll"], T["ungli"], END], [0.25, 0.1, -0.65, -0.75])
a = (pan_c + 1) * np.pi / 4
beds.put_st(fade(idle * np.cos(a), 0.5, 0.6), fade(idle * np.sin(a), 0.5, 0.6), IDLE0)

# ---------------- foley ----------------
fx = Bus()
def lvl(x, rel): return x / rms(x) * db(SPEECH + rel)
sc = load(S + "fs-423707_8455865.mp3")
th = [fade(sc[int(5.82 * SR):int(6.12 * SR)], 0.002, 0.08), fade(sc[int(5.24 * SR):int(5.40 * SR)], 0.002, 0.06)]   # r2: ends before the slice's wheel tick (alone now)
fx.put(lvl(th[0], -11), T["thump1"], 0.15); fx.put(lvl(th[1], -14), T["thump2"], 0.15)   # r7: 6 dB down (limiter, qa-r6-audio #1)
roll = fade(lp(sc[int(7.5 * SR):int(9.3 * SR)], 3000), 0.15, 0.8)
roll = lvl(roll, -17) * np.linspace(1, db(-10), len(roll))
fx.put(roll, T["wheels_away"], 0.3)
r_in = fade(lp(sc[int(7.5 * SR):int(8.7 * SR)], 3500), 0.08, 0.5)          # r4: the trolley rolling on the hall tile (b3)
fx.put(lvl(r_in, -16), T["roll_in"], 0.1)
hn = load(S + "fs-719428_15107322.mp3")
h1 = fade(lp(hn[int(0.98 * SR):int(1.30 * SR)], 5000), 0.003, 0.06)
h2 = fade(lp(hn[int(1.98 * SR):int(2.42 * SR)], 5000), 0.003, 0.08)
fx.put(lvl(h2, -9) + wet(lvl(h2, -9), IR_OUT, -14), T["honk1"], 0.3)       # r6: ONE honk, outside, on the cut to 01a
# r6 #6: the sneaker on b2: a soft rubber-sole slip and a heel tap on the tile, gone before his first word
HS = "../hook/src/"
slip = load(HS + "fs-260114_1480854.mp3", 11.25, 0.16); o_ = int(np.argmax(np.abs(slip) > np.abs(slip).max() * 0.1))
slip = fade(lp(hp(slip[o_:], 200), 6000), 0.004, 0.04)
tap = load(HS + "fs-260120_1480854.mp3", 2.66, 0.12); o_ = int(np.argmax(np.abs(tap) > np.abs(tap).max() * 0.1))
tap = fade(lp(tap[max(0, o_ - int(0.002 * SR)):], 3000), 0.002, 0.03)
snk = np.zeros(int(0.10 * SR)); a_ = slip[: len(snk)]; snk[:len(a_)] += a_ / rms(a_)
b_ = tap[: len(snk) - int(0.055 * SR)]; snk[int(0.055 * SR):int(0.055 * SR) + len(b_)] += b_ / rms(b_) * db(-3)
snk = fade(lvl(snk, -14), 0.002, 0.02)
fx.put(snk + wet(snk, IR_HALLM, -16), T["sneaker"] + 0.0, 0.05)
dr = fade(lp(load(S + "fs-778421_8927049.mp3"), 4500), 0.002, 0.1)
e = np.abs(dr); dr = dr[max(0, int(np.argmax(e > e.max() * 0.1)) - int(0.004 * SR)):]   # the slam lands on its frame
fx.put(lvl(dr, -9) + wet(lvl(dr, -9), IR_OUT, -12), T["cab_door"] - 0.004, 0.3)

# ---------------- master (as scene 2) ----------------
os.makedirs("stems/r7", exist_ok=True)
def write(path, a, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", codec, path], input=a.astype(np.float64).tobytes(), check=True)
def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pi, "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", po], check=True)
def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])

startf = np.clip(tt / 0.01, 0, 1)[:, None]
endf = np.cos(np.clip((tt - T["out"]) / 0.70, 0, 1) * np.pi / 2)[:, None]   # r6: equal-power under the S3 > S4 dissolve
stems = {"voice-mummy": vm.arr(), "voice-beta": vb.arr(), "beds": beds.arr(), "fx": fx.arr()}
stems = {k: v * startf * endf for k, v in stems.items()}
mix0 = sum(stems.values())
gain = 4.0
for it in range(6):
    write("stems/r7/_pre.wav", (mix0 * db(gain))[: int(END * SR)], "pcm_f32le")
    limit("stems/r7/_pre.wav", "stems/r7/_lim.wav")
    I, P = lufs("stems/r7/_lim.wav")
    print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain, I, P))
    if abs(I - TARGET_LUFS) < 0.2: break
    gain += TARGET_LUFS - I
for k, a_ in stems.items(): write(f"stems/r7/{k}.wav", (a_ * db(gain))[: int(END * SR)], "pcm_f32le")
full = load("stems/r7/_lim.wav", ch=2).T
write("scene3-r7.wav", full[: int(END * SR)])
for f_ in ("_pre", "_lim"): os.remove(f"stems/r7/{f_}.wav")
meta = {"version": "time jump + scene 3 r7 (BUILD-R7-BRIEF.md)", "length_s": END, "fps": FPS, "frames": NF,
        "master_db": round(gain, 2), "lufs": I, "true_peak_dbfs": P, "times": T,
        "frames_map": {k: int(round(v * FPS)) for k, v in T.items()},
        "files": {"mix": "scene3-r7.wav", "stems": {k: f"stems/r7/{k}.wav" for k in stems}}}
json.dump(meta, open("scene3-r7.json", "w"), indent=1)
print(json.dumps(meta["frames_map"]))
print("wrote scene3-r7.wav (%.2f s, %d frames)" % (END, NF))
