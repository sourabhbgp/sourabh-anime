"""Darwaza Scene 1 (packing and leaving): the complete audio. Run from this folder:
    ../../../../.venv-voice/bin/python mix_s1.py            (both music candidates)

Clock: the REEL clock. This file starts at reel 5.50 s, where the Hook's muffled tail (H-tail-room.wav) begins, so her
first word sits under H-04 as the konte asks. S1-01's picture starts at reel 6.00 (file 0.50).
Voices: take A (takes/take-a.mp3) for every line except "Bas two-three saal..." (takes/fix-f.mp3: all three full takes said
Hindi "do teen"; the fix spells the English numbers in Devanagari, recorded inside its scene). Sounds: sfx/src (Freesound
CC0) and the Hook's room tone and fan (../H/sfx/src). Music: music/src (Scott Buckley, CC BY 4.0), two candidates.
Writes S1-mix.wav/.mp3 (candidate A, Midvinter), S1-mix-B.wav/.mp3 (candidate B, The Long Way Home), S1-tail.wav and
S1-tail-B.wav (the scene running 4 s past its end, for the S2 join), stems/, timing.json, and the joined Hook + S1 files
for the listening page (listen/).
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, iirnotch, lfilter

SR = 48000
R0 = 5.50          # reel time of this file's first sample
TAIL = 4.0
S = "sfx/src/"
H = "../H/"
rng = np.random.default_rng(21)


def load(name, start=0.0, dur=None, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", name] + \
          (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)


def load_st(name, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", name, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64).reshape(-1, 2)


def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def notch(x, f, q=8): b, a = iirnotch(f, q, fs=SR); return lfilter(b, a, x)
def db(g): return 10 ** (np.asarray(g) / 20)
def rms(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
def fade(x, i=0.005, o=0.02):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def peak_to(x, d): return x / (np.abs(x).max() + 1e-12) * db(d)
def rms_to(x, d): return x / rms(x) * db(d)
def drift(n, depth_db, period, seed):  # slow random gain ride, never periodic
    r = np.random.default_rng(seed); k = int(n / SR / period) + 3
    return db(np.interp(np.arange(n), np.linspace(0, n, k), r.normal(0, depth_db / 2, k)))
def make_ir(rt60, length=1.2, bright=6000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    ir = np.random.default_rng(seed).normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    return ir
IR_HALL = make_ir(0.7)                    # the hall, tiled floor (the Hook's)
IR_FAR = make_ir(1.4, 2.0, 2500, 5)       # the Hook's far, muffled world
IR_OUT = make_ir(0.35, 0.8, 5000, 7)      # the lane: house fronts, short and bright
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)


# ---------- voices: (id, speaker, text, file, cut in, cut out, speech on, speech off, tempo) ----------
A, F = "takes/take-a.mp3", "takes/fix-f.mp3"
LINES = [
    ("l1a", "MUMMY", "Haan... ekdum naap ka bana hai.", A, 0.00, 2.74, 0.00, 2.658, 0.95),
    ("l1b", "MUMMY", "Wahan ki thand alag hoti hai, beta.", A, 3.13, 5.36, 3.195, 5.281, 0.95),
    ("l2", "BETA", "(laughs) Mummy, wahan heater hai, jacket hai... itna bhaari sweater kaun pehnega?", A, 5.46, 11.31, 5.517, 11.223, 1.0),
    ("l3", "BETA", "Yahin rehne do. Aake pehnunga.", A, 11.67, 13.42, 11.735, 13.337, 0.95),
    ("l4", "MUMMY", "Jao, beta. Khoob bada banna. Meri chinta mat karna.", A, 13.70, 17.57, 13.762, 17.486, 0.95),
    ("l5", "BETA", "Bas two-three saal, Mummy. Phir wapas aa jaunga.", F, 3.95, 6.90, 4.009, 6.814, 1.0),
    ("l6", "MUMMY", "(laughs) Mudna nahi! Jaate waqt peeche nahi dekhte!", A, 20.84, 24.86, 20.897, 24.776, 1.0),
]
V = {}
for lid, spk, txt, f, a, b, on, off, tempo in LINES:
    x = load(f, a, b - a, None if tempo == 1.0 else f"atempo={tempo}")
    x = hp(x, 80, 2)
    act = x[np.abs(x) > 0.02 * np.abs(x).max()]
    x = fade(x / rms(act) * db(-20), 0.012, 0.04)   # every line to the same speech level first
    V[lid] = dict(x=x, spk=spk, txt=txt, f=f, a=a, b=b, lead=(on - a) / tempo, body=(off - on) / tempo, tempo=tempo)

# ---------- timeline (reel seconds); the voices decide it ----------
T = {}
def on(lid, t): T[lid] = t; return t + V[lid]["body"]          # place a line by its first sound; returns its last
e = on("l1a", 5.50)                     # "Haan..." under H-04, half a second before S1-01
T["dissolve"] = (6.00, 6.80)            # S1-01: the floor melts into the gold morning
e = on("l1b", e + 0.48)                 # "Wahan ki thand..." (S1-02 cut just before)
T["cut_s1_02"] = T["l1b"] - 0.30
T["pat1"] = T["l1b"] + (3.62 - 3.195) / 0.95   # pats on "thand" and "beta" (just before the words)
T["pat2"] = T["l1b"] + (4.84 - 3.195) / 0.95
T["fold"] = e + 0.10                    # she folds it and presses it flat into the suitcase
e = on("l2", e + 0.72)                  # his laugh as he lifts it straight back out
T["lift"] = T["l2"] + 0.05
T["cut_s1_03"] = e + 0.32               # on his turn to the chair
T["chair"] = T["cut_s1_03"] + 0.06      # the sweater lands on the chair back, a creak
e = on("l3", T["cut_s1_03"] + 0.32)     # "Yahin rehne do. Aake pehnunga." (face hidden)
T["hurt_hold"] = (e, e + 1.0)           # HOLD 1.0: her face, near quiet
T["horn"] = e + 1.05                    # two short toots from the lane, through the window
T["zip"] = T["horn"] + 0.62             # he zips the suitcase shut: time to go
T["door_open"] = T["zip"] + 0.70        # latch and swing of the front door
T["cut_s1_04"] = T["door_open"] + 0.30  # at the open door: outside opens up
T["clink1"] = T["cut_s1_04"] + 0.14     # bangles as her fingers finish the collar
e = on("l4", T["cut_s1_04"] + 0.55)     # "Jao, beta. Khoob bada banna. Meri chinta mat karna."
T["cut_s1_05"] = e + 0.38               # he bends (cut on action)
T["bend"] = T["cut_s1_05"] - 0.12
T["clink2"] = T["cut_s1_05"] + 0.72     # her hand lands on his head
T["koel"] = T["cut_s1_05"] + 1.05       # one far koel through the open door
T["cut_s1_06"] = T["cut_s1_05"] + 1.80
e = on("l5", T["cut_s1_06"] + 0.30)     # "Bas two-three saal, Mummy. Phir wapas aa jaunga."
T["cut_s1_07"] = e + 0.34               # from the lane; he walks to the taxi
T["wheels"] = (T["cut_s1_07"], T["cut_s1_07"] + 2.9)
e = on("l6", T["cut_s1_07"] + 0.22)     # "(laughs) Mudna nahi! Jaate waqt peeche nahi dekhte!" from the doorway
T["car_door"] = e + 0.42                # the taxi door thuds shut (off right)
T["pull"] = T["car_door"] + 0.30        # the engine pulls away to the right; the camera pulls back
T["crow"] = T["pull"] + 1.25            # a far crow as the lane settles
T["cut_s1_08"] = T["pull"] + 1.70       # inside, the master; on the engine fading
T["door_shut"] = T["cut_s1_08"] + 0.60  # the first door sound of the reel
T["end"] = T["door_shut"] + 1.30        # HOLD 1.0 on the shut, then the scene's last breath
END = T["end"]
N = int(round((END + TAIL - R0) * SR))
def ix(t): return int(round((t - R0) * SR))
tt = R0 + np.arange(N) / SR             # reel time of every sample


def env(points, default=None):
    """piecewise-linear dB envelope over the reel clock: [(t, dB), ...]"""
    p = sorted(points); return db(np.interp(tt, [q[0] for q in p], [q[1] for q in p]))
def ramp(a, b, t0, t1):  # 0 before t0, 1 after t1, equal-power in between
    x = np.clip((tt - t0) / max(1e-6, t1 - t0), 0, 1); return np.sin(x * np.pi / 2) ** 2 if a == 0 else x


def full(x):   # any layer to the file's length (trim or pad with silence); sources are long enough by design
    if len(x) < N: print(f"  note: a layer is {len(x) / SR:.1f} s, padded to {N / SR:.1f} s")
    return x[:N] if len(x) >= N else np.pad(x, (0, N - len(x)))
def at(x, t):  # a segment placed at reel time t inside a full-length silent layer
    out = np.zeros(N); i = ix(t); n = min(len(x), N - i); out[i:i + n] = x[:n]; return out


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):
        i = ix(t);
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, N - i)]; a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_full(self, x, pan=0.0, g=None):   # a full-length mono layer, optional gain curve
        x = x[:N] if len(x) >= N else np.pad(x, (0, N - len(x)))
        if g is not None: x = x * g
        a = (pan + 1) * np.pi / 4; self.L += x * np.cos(a); self.R += x * np.sin(a)
    def arr(self): return np.stack([self.L, self.R], 1)


# ---------- voice bus ----------
voice = Bus()
VPK = max(20 * np.log10(np.abs(v["x"]).max()) for v in V.values())
def place(lid): return T[lid] - V[lid]["lead"]
for lid in V:
    x = V[lid]["x"]; t0 = place(lid)
    if lid == "l1a":
        # her young voice starts under the floor frame as a soft memory (top rolled off, a little of the far room)
        # and opens fully as the picture melts into the gold morning
        loc = np.arange(len(x)) / SR + t0
        k = np.clip((loc - T["dissolve"][0] + 0.1) / (T["dissolve"][1] - T["dissolve"][0] + 0.1), 0, 1)[:]
        k = np.sin(k * np.pi / 2) ** 2
        mem = lp(x, 2400, 2) * db(-1.5) + wet(x, IR_FAR, -16)
        y = mem * (1 - k) + x * k
        voice.put(y, t0); voice.put(wet(np.pad(x, (0, SR)), IR_HALL, -19) * np.pad(k, (0, SR), constant_values=1), t0)
    elif lid in ("l4", "l5"):
        # at the open door: the hall behind, the lane in front: less room
        voice.put(x, t0); voice.put(wet(np.pad(x, (0, SR)), IR_HALL, -23), t0)
    elif lid == "l6":
        # from the doorway, heard from the lane on the taxi's side: a little distant, house fronts, top softened
        y = lp(x, 7000, 2) * db(-3)
        voice.put(y, t0, 0.15); voice.put(wet(np.pad(y, (0, SR)), IR_OUT, -12), t0, 0.15)
    else:
        voice.put(x, t0); voice.put(wet(np.pad(x, (0, SR)), IR_HALL, -19), t0)

speech = [(T[l], T[l] + V[l]["body"]) for l in V]

# ---------- sections (where the listener is) ----------
c_open, c_door, c_lane, c_in, c_shut = T["door_open"] + 0.15, T["cut_s1_06"], T["cut_s1_07"], T["cut_s1_08"], T["door_shut"]
def sect(vals, glide=0.25):
    """dB per section: inside shut door, door open (S1-04/05), doorway (S1-06), lane (S1-07), inside door open (S1-08),
    after the shut. Door changes glide; picture cuts get a 2-frame crossfade."""
    pts = [(R0, vals[0]), (c_open - 0.20, vals[0]), (c_open + 0.45, vals[1]),     # the door swings open (gradual)
           (c_door - 0.04, vals[1]), (c_door + 0.04, vals[2]), (c_lane - 0.04, vals[2]), (c_lane + 0.04, vals[3]),
           (c_in - 0.04, vals[3]), (c_in + 0.04, vals[4]), (c_shut, vals[4]), (c_shut + 0.12, vals[5]), (END + TAIL, vals[5])]
    return env(pts)

# ---------- beds: unlooped real recordings, slow drift ----------
beds = Bus()
L = (END + TAIL - R0) + 0.2
# the hall's room tone and the ceiling fan: the Hook's own files (same hall), morning: softer fan
room = full(load(H + "sfx/src/fs-635732_612689.mp3", 4.0, L))
room = notch(notch(hp(room, 130), 200), 300)
in_g = sect([0, 0, -4, -60, 0, 0])
beds.put_full(rms_to(room, -20 - 31) * drift(N, 2.5, 1.7, 1), -0.1, in_g)
# the fan file is 30.7 s: its start covers the hall up to the lane cut (S1-07, inside muted there); S1-08 gets a
# different stretch of it, swapped while the hall is muted, so nothing repeats in earshot
fan = full(load(H + "sfx/src/fs-803447_15375955.mp3", 0.5, L))
fan2 = at(load(H + "sfx/src/fs-803447_15375955.mp3", 9.0, 15.0), T["cut_s1_07"] + 1.0)
kf = np.clip((tt - T["cut_s1_07"] - 1.2) / 0.5, 0, 1)
fan = fan * (1 - kf) + fan2 * kf
fan = notch(hp(fan, 160), 200)
beds.put_full(rms_to(fan, -20 - 37) * drift(N, 2.0, 1.3, 2), 0.15, in_g)

# birds through the right-wall window (North India countryside, chirpy stretches), then the open door, then the lane
bl = full(load(S + "fs-690626_15050538.mp3", 12.0, L)); br = full(load(S + "fs-690626_15050538.mp3", 24.0, L))
def outside_versions(x):
    return dict(wall=lp(hp(x, 250), 2600), open=lp(hp(x, 180), 7500), out=hp(x, 120))
bv_l, bv_r = outside_versions(bl), outside_versions(br)
gd = drift(N, 3.0, 2.3, 3)
w_wall = sect([0, -60, -60, -60, -60, 0]) ; w_open = sect([-60, 0, 0, -60, 0, -60]); w_out = sect([-60, -60, -60, 0, -60, -60])
lvl = sect([-31, -27, -25, -27, -27, -33])   # under speech
for v, pan in ((bv_l, 0.55), (bv_r, 0.85)):
    for k, w in (("wall", w_wall), ("open", w_open), ("out", w_out)):
        beds.put_full(rms_to(v[k], -20) * gd * 0.8, pan, w * lvl)

# the lane waking: Mumbai 7 am (far traffic, kids); only as a far wash, voices in it never intelligible
lane = full(load(S + "fs-612272_13578264.mp3", 5.0, L))
lw = dict(wall=lp(hp(lane, 150), 900), open=lp(hp(lane, 120), 2500), out=lp(hp(lane, 100), 4500))
lvl = sect([-40, -34, -31, -32, -34, -44])
for k, w in (("wall", w_wall), ("open", w_open), ("out", w_out)):
    beds.put_full(rms_to(lw[k], -20) * drift(N, 2.5, 2.9, 4), 0.35, w * lvl)

# the taxi idling in the lane, right of the gate: from just before the horn until it pulls away
t_i0, t_i1 = T["horn"] - 1.6, T["pull"] + 0.25
idle = at(load(S + "fs-577503_97550.mp3", 0.5, t_i1 - t_i0 + 1.0), t_i0)
iv = dict(wall=lp(hp(idle, 60), 500), open=lp(hp(idle, 50), 2200), out=lp(hp(idle, 40), 5000))
ig = env([(R0, -80), (t_i0, -80), (t_i0 + 1.2, 0), (t_i1 - 0.1, 0), (t_i1 + 0.35, -80), (END + TAIL, -80)])
lvl = sect([-41, -31, -28, -29, -33, -60])
for k, w in (("wall", w_wall), ("open", w_open), ("out", w_out)):
    beds.put_full(rms_to(iv[k], -20), 0.6, w * lvl * ig)

# beds thin while people talk and swell back in the gaps (3 dB, slow 0.4 s rides; 4 dB in the open where birds are bright)
spm = np.zeros(N)
for l in V: spm[max(0, ix(T[l] - 0.15)):ix(T[l] + V[l]["body"] + 0.1)] = 1
spm = np.convolve(spm, np.ones(int(0.4 * SR)) / int(0.4 * SR), "same")
bed_duck = db(-spm * (3 + 1.5 * (tt >= c_open)))
beds.L *= bed_duck; beds.R *= bed_duck

# ---------- foley and story sounds ----------
fx = Bus()
def hit(x, t, pk, pan=0.0, roomg=-20, fi=0.003, fo=0.04, ir=IR_HALL):
    x = fade(peak_to(x, VPK + pk), fi, fo)
    fx.put(x, t, pan)
    if roomg is not None: fx.put(wet(np.pad(x, (0, SR)), ir, roomg), t, pan)

# the far pressure cooker in a neighbour's flat: one long soft whistle as the morning opens (bed level, a texture)
ck = load(S + "fs-536520_8268006.mp3", 23.3, 4.2)
ck = lp(hp(ck, 1200), 7200, 2)
ck = rms_to(ck, -20 - 33) * np.interp(np.arange(len(ck)) / SR, [0, 0.9, 2.6, 4.2], [0, 1, 0.8, 0])
fx.put(wet(np.pad(ck, (0, SR)), IR_FAR, -8) + np.pad(ck, (0, SR)) * 0.6, T["dissolve"][0] - 0.1, 0.7)

# two soft pats on denim (pat cloth), varied
pt = load(S + "fs-513428_3953729.mp3", 0.13, 0.22); pt2 = load(S + "fs-513428_3953729.mp3", 0.48, 0.22)
hit(lp(pt, 5000), T["pat1"] - 0.03, -21, 0.1, -20, 0.002, 0.08)
hit(lp(pt2, 5000), T["pat2"] - 0.03, -20, 0.1, -20, 0.002, 0.08)
# knit cloth folded and pressed into the suitcase; then lifted straight back out
fo = load(S + "fs-481075_6652872.mp3", 1.70, 0.85)
hit(bp(fo, 200, 9000), T["fold"], -22, 0.15, -20, 0.05, 0.2)
li = load(S + "fs-481075_6652872.mp3", 9.80, 0.75)
hit(bp(li, 200, 9000), T["lift"], -21, -0.1, -20, 0.03, 0.2)
# the chair takes the sweater: one wooden creak (it lands on the cut)
cr = load(S + "fs-590171_8198141.mp3", 0.25, 0.55)
hit(bp(cr, 180, 7000), T["chair"], -19, -0.35, -18, 0.02, 0.15)
# the taxi horn: two short toots in the lane, through the window (real and small)
hn = load(S + "fs-254678_1835926.mp3", 0.95, 0.55)
hn = lp(hp(hn, 300), 3200)
hit(hn, T["horn"] - 0.05, -17, 0.7, -14, 0.005, 0.06)
# he zips the suitcase shut
zp = load(S + "fs-838763_13183432.mp3", 7.65, 0.95)
hit(bp(zp, 250, 10000), T["zip"], -15, -0.2, -19, 0.01, 0.12)
# the front door: latch and swing open (the same door that shuts at the end, same recording family)
do = load(S + "fs-237403_1502374.mp3", 0.05, 1.05)
hit(hp(do, 90), T["door_open"] - 0.05, -13, 0.45, -18, 0.004, 0.15)
# bangles: at the collar, and as her hand lands on his head
bg = load(S + "fs-646777_11830391.mp3", 0.0, 0.7)
hit(hp(bg, 1500), T["clink1"], -25, 0.1, -22, 0.002, 0.2)
bg2 = load(S + "fs-175435_3263046.mp3", 3.85, 0.55)
hit(hp(bg2, 1500), T["clink2"], -26, 0.1, -22, 0.002, 0.2)
# cloth as he bends to her feet
bd = load(S + "fs-481075_6652872.mp3", 18.20, 0.75)
hit(bp(bd, 200, 9000), T["bend"], -22, -0.1, -21, 0.04, 0.2)
# one far koel through the open door (Indian koel, a single call)
ko = load(S + "fs-460466_923357.mp3", 2.10, 0.85)
ko = lp(hp(ko, 500), 5000)
fx.put(fade(rms_to(ko, -20 - 30), 0.02, 0.2), T["koel"], 0.75); fx.put(wet(np.pad(rms_to(ko, -20 - 30), (0, SR)), IR_OUT, -8), T["koel"], 0.75)
# the lane: suitcase wheels on the paving as he walks toward us (approaching: louder, brighter)
wh = load(S + "fs-468517_5547533.mp3", 8.0, T["wheels"][1] - T["wheels"][0])
wh = hp(wh, 120) * np.interp(np.arange(len(wh)) / SR, [0, 1.5, 2.6, 2.9], [db(-8), 1, 1, 0])
hit(hp(wh, 250), T["wheels"][0], -24, 0.25, -14, 0.25, 0.3, IR_OUT)   # under her line: kept low
# the taxi door thuds shut, off frame right
cd = load(S + "fs-778421_8927049.mp3", 0.0, 0.42)
hit(lp(cd, 6000), T["car_door"] - 0.01, -10, 0.8, -12, 0.002, 0.12, IR_OUT)
# the engine pulls away to the right and fades (starting and pulling away: the pull-off part only)
pa = load(S + "fs-175836_2507638.mp3", 8.2, 6.0)
pa = lp(hp(pa, 45), 6000) * np.interp(np.arange(len(pa)) / SR, [0, 0.25, 1.2, 3.0, 6.0], [db(-6), 1, db(-4), db(-16), db(-40)])
pa_l = fade(peak_to(pa, VPK - 13), 0.25, 0.8)
# pan travels right as it leaves; inside the hall (S1-08, door still open) it is far and filtered, the shut cuts it
pan_t = np.clip(np.arange(len(pa_l)) / SR / 3.0, 0, 1)
pa_in = lp(pa_l, 1400, 2)
k_in = np.clip((np.arange(len(pa_l)) / SR + T["pull"] - (c_in - 0.02)) / 0.04, 0, 1)
shut_k = np.clip(1 - (np.arange(len(pa_l)) / SR + T["pull"] - c_shut) / 0.12, 0, 1)
pa_mix = (pa_l * (1 - k_in) + pa_in * db(-8) * k_in) * shut_k
a_ = (0.55 + 0.4 * pan_t + 1) * np.pi / 4
i0 = ix(T["pull"]); n_ = min(len(pa_mix), N - i0)
fx.L[i0:i0 + n_] += (pa_mix * np.cos(a_))[:n_]; fx.R[i0:i0 + n_] += (pa_mix * np.sin(a_))[:n_]
fx.put(wet(np.pad(pa_mix, (0, SR)), IR_OUT, -14), T["pull"], 0.8)
# a far crow as the taxi has gone
cw = load(S + "fs-249567_2474372.mp3", 1.0, 0.65)
cw = lp(hp(cw, 400), 4500)
fx.put(fade(rms_to(cw, -20 - 31), 0.01, 0.15), T["crow"], -0.6); fx.put(wet(np.pad(rms_to(cw, -20 - 31), (0, SR)), IR_OUT, -8), T["crow"], -0.6)
# THE DOOR: inside, she pushes it shut: a solid wooden close with the latch (the reel's first door sound)
ds = load(S + "fs-237405_1502374.mp3", 0.0, 1.2)
ds = hp(ds, 60)
ds = ds + 0.15 * np.tanh(3 * ds / (np.abs(ds).max() + 1e-9)) * np.abs(ds).max()   # phone-readable body
hit(ds, T["door_shut"] - 0.01, -9, 0.45, -15, 0.002, 0.3)


# ---------- the Hook's muffled tail, melting into the morning ----------
subj = Bus()
tail = load_st(H + "H-tail-room.wav")            # starts at reel 5.50 (the Hook's file is already limited: gain back below)
tail = tail[:N] if len(tail) >= N else np.pad(tail, ((0, N - len(tail)), (0, 0)))
HG = json.load(open(H + "timing.json"))["master_gain_db"]
k_out = 1 - ramp(0, 1, T["dissolve"][0], T["dissolve"][1])
subj.L += tail[:, 0] * db(-HG) * k_out; subj.R += tail[:, 1] * db(-HG) * k_out
# the morning arrives on the dissolve: everything except the voice and the tail fades in under it
k_in_morn = ramp(0, 1, T["dissolve"][0] - 0.15, T["dissolve"][1])
for b in (beds, fx):
    b.L *= k_in_morn; b.R *= k_in_morn


# ---------- music: her theme ----------
CANDS = {
    "A": dict(file="music/src/Midvinter.mp3", first=1.60, trim=0.0, title="Midvinter", artist="Scott Buckley",
              url="https://www.scottbuckley.com.au/library/midvinter/"),
    "B": dict(file="music/src/sb_thelongwayhome.mp3", first=0.90, trim=-2.0, title="The Long Way Home", artist="Scott Buckley",
              url="https://www.scottbuckley.com.au/library/the-long-way-home/"),
}
M_IN = T["dissolve"][0] + 0.05          # her theme's first note, on the dissolve


def music_env():
    """dB of the theme against the speech level: 16 to 18 under lines, rises in gaps (capped for short gaps),
    near nothing in the hurt hold, back warm under 'Jao, beta', up a little with the pull back, thin on the door."""
    pts = [(R0, -60), (M_IN - 0.05, -60), (M_IN + 0.9, -21)]
    under = {"l1a": -21, "l1b": -21, "l2": -21, "l3": -23, "l4": -22, "l5": -21, "l6": -25}   # measured 4 to 5 dB hot at -16/-17
    sp = sorted((T[l], T[l] + V[l]["body"], l) for l in V)
    for (s0, e0, l0), (s1, e1, l1) in zip(sp, sp[1:]):
        pts += [(max(s0, M_IN + 0.95), under[l0]), (e0, under[l0])]
        gap = s1 - e0
        if l0 == "l3":       # the hurt: the theme falls away to almost nothing, then returns warm under her line
            pts += [(e0 + 0.5, -34), (T["cut_s1_04"], -34), (s1 - 0.1, under[l1])]
        elif gap >= 2.0:
            pts += [(e0 + 0.45, -13), (s1 - 0.45, -13), (s1 - 0.05, under[l1])]
        elif gap >= 0.9:
            pts += [(e0 + 0.3, under[l0] + 5), (s1 - 0.3, under[l0] + 5), (s1 - 0.05, under[l1])]
    e6 = T["l6"] + V["l6"]["body"]
    pts += [(T["l6"], -25), (e6, -25), (e6 + 0.9, -12), (T["cut_s1_08"], -13), (T["door_shut"], -15),
            (T["door_shut"] + 0.9, -20), (END, -23), (END + TAIL, -27)]
    return env(pts)


def music_bus(c):
    m = load_st(c["file"], max(0.0, c["first"] - 0.05), (END + TAIL - M_IN) + 0.2)
    act = m.mean(1)[: int(20 * SR)]
    m = m / rms(act[np.abs(act) > 0.01 * np.abs(act).max()]) * db(-20)     # its playing level = speech level
    # a 2.5 dB wide dip around 1 to 4 kHz under the voices (carved, not ducked harder)
    mid = np.stack([bp(m[:, ch], 1000, 4000, 1) for ch in (0, 1)], 1)
    out = np.zeros((N, 2)); i0 = ix(M_IN - 0.05); n = min(len(m), N - i0)
    out[i0:i0 + n] = m[:n]; mid_full = np.zeros((N, 2)); mid_full[i0:i0 + n] = mid[:n]
    sp_mask = np.zeros(N)
    for s, e in speech: sp_mask[max(0, ix(s - 0.1)):ix(e + 0.1)] = 1
    sp_mask = np.convolve(sp_mask, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    out = out - mid_full * (1 - db(-2.5)) * sp_mask[:, None]
    # thin on the door: the top of the theme closes with the door (a few soft notes left)
    k = np.clip((tt - T["door_shut"]) / 1.2, 0, 1)[:, None]
    dark = np.stack([lp(out[:, ch], 1600, 2) for ch in (0, 1)], 1)
    out = out * (1 - k) + dark * k
    g = music_env()[:, None] * db(c["trim"] * sp_mask)[:, None]   # B is brighter: 2 dB more under the lines
    out = out * g
    out[: ix(M_IN - 0.05)] = 0
    return out


# ---------- write ----------
def wav(name, a, sec=None):
    a = a[: int(sec * SR)] if sec else a
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", name], input=a.astype(np.float32).tobytes())

os.makedirs("stems", exist_ok=True); os.makedirs("listen", exist_ok=True)
FILE_LEN = END - R0
# master gain: the Hook's (its voice stem is -14 LUFS integrated; S1's lines are levelled to the same speech level),
# then checked: S1's voice stem integrated is printed and must sit within 1 LU of -14
G = HG
wav("stems/_v.wav", voice.arr() * db(G), FILE_LEN)
Iv = float(subprocess.run(["ffmpeg", "-i", "stems/_v.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True,
                          text=True).stderr.split("I:")[-1].split("LUFS")[0])
os.remove("stems/_v.wav")
G = G + (-14.0 - Iv)       # S1 voice stem to exactly -14 LUFS (the Hook's level)
lim = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000"
SUBJ = subj.arr() * db(HG - G)   # the Hook's tail keeps exactly its own level, so the join is seamless
base = voice.arr() + beds.arr() + fx.arr() + SUBJ
for nm, a in [("voice", voice.arr()), ("beds", beds.arr()), ("fx", fx.arr()), ("subjective", SUBJ)]:
    wav(f"stems/{nm}.wav", a * db(G), FILE_LEN)

def edge(a, n_end):   # quiet edges: 5 ms in (the file starts on the Hook's quiet muffled tail), 120 ms out
    a = a.copy(); k = int(0.005 * SR); a[:k] *= np.sin(np.linspace(0, np.pi / 2, k))[:, None] ** 2
    k = int(0.12 * SR); e0 = int(n_end * SR); a[e0 - k:e0] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 2
    return a[:e0]

for tag, c in CANDS.items():
    mb = music_bus(c)
    suf = "" if tag == "A" else "-B"
    wav(f"stems/music{suf}.wav", mb * db(G), FILE_LEN)
    mix = (base + mb) * db(G)
    wav("_pre.wav", edge(mix, FILE_LEN))
    wav("_tail.wav", mix[int((FILE_LEN - 0.5) * SR):])
    for src, dst in [("_pre.wav", f"S1-mix{suf}.wav"), ("_tail.wav", f"S1-tail{suf}.wav")]:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", lim, "-c:a", "pcm_s24le", dst]); os.remove(src)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"S1-mix{suf}.wav", "-c:a", "libmp3lame", "-b:a", "256k", f"S1-mix{suf}.mp3"])
    # joined for the listening page: the Hook up to 5.50 s, then Scene 1 (which starts on the Hook's own tail)
    h = load_st(H + "H-mix.wav")[: int(R0 * SR)]
    s1 = load_st(f"S1-mix{suf}.wav")
    x = int(0.01 * SR); w = np.linspace(0, 1, x)[:, None]
    j = np.concatenate([h[:-x], h[-x:] * (1 - w) + s1[:x] * w, s1[x:]])
    wav("_j.wav", j)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "_j.wav", "-c:a", "libmp3lame", "-b:a", "256k", f"listen/H+S1-{tag}.mp3"])
    os.replace("_j.wav", f"listen/H+S1-{tag}.wav")


# ---------- timing.json ----------
heard = {}
for f, hf in (("takes/take-a.mp3", "takes/heard-a.txt"), ("takes/fix-f.mp3", "takes/heard-fix-f.txt")):
    heard[f] = [(float(l.split()[0].split("-")[0]), float(l.split("-", 1)[1].split()[0]), l.split()[-1]) for l in open(hf) if l.strip()]
def words(lid):
    v = V[lid]; ws = [w for w in v["txt"].split() if not w.startswith("(")]
    on_t, off_t = v["a"] + v["lead"] * v["tempo"], v["a"] + (v["lead"] + v["body"]) * v["tempo"]   # take clock
    hw = [h for h in heard[v["f"]] if on_t - 0.4 <= (h[0] + h[1]) / 2 <= off_t + 0.15]
    merged = []   # "tu" "-thari": Whisper splits the hyphenated English number; join it back to one word
    for h in hw:
        if merged and h[2].startswith("-"): merged[-1] = (merged[-1][0], h[1], merged[-1][2] + h[2])
        else: merged.append(h)
    hw = merged
    laugh = v["txt"].startswith("(laughs)")
    if hw and not laugh:   # Whisper's word times run early by up to 0.3 s: stretch them onto the line's real first and last sound
        h0, h1 = hw[0][0], hw[-1][1]; sc = (off_t - on_t) / max(1e-3, h1 - h0)
        hw = [(on_t + (a - h0) * sc, on_t + (b - h0) * sc, w) for a, b, w in hw]
    elif hw:               # a laugh before the words: anchor on the last sound only, the laugh keeps its own time
        sh = off_t - hw[-1][1]; hw = [(a + sh, b + sh, w) for a, b, w in hw]
        if hw[0][1] - hw[0][0] > 0.7: hw[0] = (hw[0][1] - 0.5, hw[0][1], hw[0][2])   # Whisper folded the laugh into the first word
        hw[0] = (max(hw[0][0], on_t + 0.3), hw[0][1], hw[0][2])
    t0 = place(lid); out = []
    if v["txt"].startswith("(laughs)") and hw:
        out.append({"w": "(laughs)", "s": round(T[lid], 2), "e": round(t0 + (hw[0][0] - v["a"]) / v["tempo"] - 0.05, 2)})
    if len(hw) == len(ws):
        out += [{"w": w, "s": round(t0 + (h[0] - v["a"]) / v["tempo"], 2), "e": round(t0 + (h[1] - v["a"]) / v["tempo"], 2)} for w, h in zip(ws, hw)]
    else:
        out += [{"w": h[2] + " (heard)", "s": round(t0 + (h[0] - v["a"]) / v["tempo"], 2), "e": round(t0 + (h[1] - v["a"]) / v["tempo"], 2)} for h in hw]
    return out
cuts = ["cut_s1_02", "cut_s1_03", "cut_s1_04", "cut_s1_05", "cut_s1_06", "cut_s1_07", "cut_s1_08"]
cut_t = [6.00] + [T[c] for c in cuts] + [END]
timing = {
    "scene": "Darwaza S1 (packing and leaving)", "clock": "reel seconds (the Hook starts at 0)",
    "file_starts_at": R0, "file_ends_at": round(END, 3), "file_length": round(FILE_LEN, 3),
    "scene_picture_length": round(END - 6.0, 3), "sample_rate": SR, "master_gain_db": round(G, 2),
    "files": {"A": "S1-mix.wav", "B": "S1-mix-B.wav"},
    "join_in": "Hook H-mix.wav up to reel 5.50, then this file (it starts on the Hook's own muffled tail, H-tail-room.wav)",
    "tail_for_join": {"A": "S1-tail.wav", "B": "S1-tail-B.wav", "starts_at": round(END - 0.5, 3),
                      "note": "the scene running on 4 s past its end (room, outside thin, the theme low); crossfade S2 in over it"},
    "music": {k: {"title": c["title"], "artist": c["artist"], "licence": "CC BY 4.0", "url": c["url"],
                  "first_note_at": round(M_IN, 2), "track_offset_at_file_end": round(c["first"] + (END - M_IN), 2)}
              for k, c in CANDS.items()},
    "lines": [{"id": "S1-" + lid, "speaker": V[lid]["spk"], "text": V[lid]["txt"], "file": V[lid]["f"],
               "take_cut": [V[lid]["a"], V[lid]["b"]], "tempo": V[lid]["tempo"], "placed_at": round(place(lid), 3),
               "start": round(T[lid], 2), "end": round(T[lid] + V[lid]["body"], 2), "words": words(lid)} for lid in V],
    "beats": {k: (round(v, 3) if not isinstance(v, tuple) else [round(v[0], 3), round(v[1], 3)]) for k, v in T.items() if k not in V},
    "cuts_planned_from_audio": {f"S1-0{i + 1}": [round(cut_t[i], 2), round(cut_t[i + 1], 2)] for i in range(8)},
}
timing["beats"]["end"] = round(END, 3)
json.dump(timing, open("timing.json", "w"), indent=1)
print(f"S1 file {R0} to {END:.2f} (reel), picture {END - 6.0:.2f} s; master gain {G:.2f} dB (Hook {HG}); voice stem was {Iv:.2f} LUFS at Hook gain")
for i in range(8): print(f"  S1-0{i + 1}  {cut_t[i]:6.2f} to {cut_t[i + 1]:6.2f}  ({cut_t[i + 1] - cut_t[i]:.2f} s)")
