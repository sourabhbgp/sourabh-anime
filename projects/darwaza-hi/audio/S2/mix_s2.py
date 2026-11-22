"""Darwaza Scene 2 (two calls, two bells): the complete audio. Run from this folder:
    ../../../../.venv-voice/bin/python mix_s2.py

Clock: the REEL clock. This file starts at reel 40.91 s, where Scene 1 ends (its door shut and hold); Scene 1's own tail
(../S1/S1-tail.wav) runs on under the first 0.8 s dissolve, so the join is seamless. S2-01's picture starts here.
Voices (ElevenLabs Text to Dialogue, three full takes of the scene, best per line by measurement): see LINES. BETA is a
phone voice (band-limited in the mix, recorded clean). Her soft laugh under "salary" is a spare laugh of hers from Scene
1's unused take C (same voice, same years). Sounds: sfx/src (Freesound CC0), Scene 1's and the Hook's files (same hall,
same door, same bell). Ringtone, call-drop pips and phone line hiss are synthesized here. Music: Scene 1's candidate A
("Midvinter", Scott Buckley, CC BY 4.0) as its own stem (stems/music.wav), so a swap to B changes only that stem.
Writes S2-mix.wav/.mp3, S2-tail.wav (4 s past the end, for the S3 join), stems/, timing.json, listen/S1+S2.wav/.mp3.
"""
import json, os, subprocess
from difflib import SequenceMatcher
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, iirnotch, lfilter

SR = 48000
R0 = 40.91         # reel time of this file's first sample (Scene 1's end)
TAIL = 4.0
S, S1D, H = "sfx/src/", "../S1/", "../H/"
S1T = json.load(open(S1D + "timing.json"))
assert abs(S1T["file_ends_at"] - R0) < 1e-6, "Scene 1 changed length: move R0"
G1 = S1T["master_gain_db"]


def load(name, start=0.0, dur=None, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", name] + \
          (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)


def load_st(name, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", name, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64).reshape(-1, 2)


def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x, axis=0)
def hp(x, f, o=4): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x, axis=0)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x, axis=0)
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
IR_HALL = make_ir(0.7)                    # the hall, tiled floor (the Hook's and Scene 1's)
IR_FAR = make_ir(1.4, 2.0, 2500, 5)       # far, muffled (a neighbour's flat)
IR_OUT = make_ir(0.35, 0.8, 5000, 7)      # the lane: house fronts, short and bright
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)
def phone_band(x, lo=320, hi=3400):
    """a phone call: narrow band, a small lift around 1.5 to 2.5 kHz, a touch of soft clipping (the codec's grit)"""
    y = lp(hp(x, lo, 4), hi, 4)
    y = y + 0.35 * bp(y, 1500, 2500, 2)
    pk = np.abs(y).max() + 1e-12
    return np.tanh(1.8 * y / pk) * pk / np.tanh(1.8)


# ---------- voices ----------
# (id, speaker, text, take, cut in, cut out); speech on/off are measured inside the cut (first and last 10 ms frame within
# 40 dB of the line's loudest). Picked by measurement (tools/lines.py, tools/voicequal.py), every word heard by Whisper:
#   l1 take C: the most excited (highest, brightest); l2, l3 take A: her laugh the longest and most sheepish, his amused;
#   l4 take B: the fastest, "[hurried] ... [concerned]"; l5 take C: "a heavy tired voice, forcing a bright smile", the
#   steadiest pitch (the lie is in how steady it is); l6 take B: the quickest "Achha", rushed.
TK = {t: f"takes/take-{t}.mp3" for t in "abc"}
CUTS = {t: json.load(open(f"takes/cuts-{t}.json"))["cuts"] for t in "abc"}
LINES = [
    ("l1", "BETA", "Mummy! Aaj pehli salary aayi hai!", "c", 0, 1.0),
    ("l2", "MUMMY", "(laughs softly) Ghanti baji toh laga... tum aa gaye.", "a", 1, 1.06),
    ("l3", "BETA", "(laughs) Main nahi hoon, Mummy! Parcel hai, maine bheja hai.", "a", 2, 1.08),
    ("l4", "BETA", "Mummy, two minutes mein meeting hai. Awaaz bhaari lag rahi hai... tabiyat theek hai?", "b", 3, 1.10),
    ("l5", "MUMMY", "Bilkul theek hoon, beta. Abhi so ke uthi thi.", "c", 4, 1.0),
    ("l6", "BETA", "Achha. Main call back karta hoon.", "b", 5, 1.05),
]
# tempo: the rushed and the laughing lines a little quicker (atempo keeps the pitch); her lie untouched (it is steady)
def speech_span(x):
    fr = int(0.01 * SR); e = 20 * np.log10(np.sqrt(np.mean(x[: len(x) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-9)
    idx = np.flatnonzero(e > e.max() - 40); return idx[0] * 0.01, (idx[-1] + 1) * 0.01
V = {}
for lid, spk, txt, t, k, tempo in LINES:
    a, b = CUTS[t][k], CUTS[t][k + 1]
    x = hp(load(TK[t], a, b - a, None if tempo == 1.0 else f"atempo={tempo}"), 80, 2)
    on, off = speech_span(x)
    act = x[np.abs(x) > 0.02 * np.abs(x).max()]
    x = fade(x / rms(act) * db(-20), 0.012, 0.04)   # every line to the same speech level first (as Scene 1)
    V[lid] = dict(x=x, spk=spk, txt=txt, f=TK[t], a=a, b=b, lead=on, body=off - on, tempo=tempo)
# her soft happy laugh while he tells her (Scene 1 take C, the laugh before "Mudna nahi", unused in Scene 1)
laugh = hp(load(S1D + "takes/take-c.mp3", 21.46, 0.97), 80, 2)
laugh = fade(laugh / rms(laugh[np.abs(laugh) > 0.02 * np.abs(laugh).max()]) * db(-20), 0.01, 0.25)

# ---------- timeline (reel seconds); the voices decide it ----------
T = {}
def on(lid, t): T[lid] = t; return t + V[lid]["body"]          # place a line by its first sound; returns its last
T["dissolve"] = (R0, R0 + 0.8)          # S2-01: Scene 1's shut door melts into midday, weeks later
e = on("l1", R0 + 0.15)                 # his voice on her phone, under the dissolve: "Mummy! Aaj pehli salary aayi hai!"
T["her_laugh"] = T["l1"] + 1.25         # her soft happy laugh under "salary"
T["plate"] = R0 + 2.10                  # she draws his plate back to her side: the small steel clink
T["bell3"] = R0 + 3.00                  # BELL 3 (S2-02: the bell box, first seen); the cut lands on the ding
T["cut_s2_02"] = T["bell3"]
T["dong3"] = T["bell3"] + 0.50
T["cut_s2_03"] = T["dong3"] + 0.08      # cut on the second tone, her rise already under way
T["chair"] = T["cut_s2_03"] + 0.10      # her chair slides back on the tiles (the Hook's scrape, softer)
e = on("l2", T["cut_s2_03"] + 0.40)     # "(laughs softly) Ghanti baji toh laga... tum aa gaye."
e = on("l3", e - 0.35)                  # "(laughs) Main nahi hoon..." (phone): his laugh starts under her "gaye"
T["cut_s2_04"] = e - 1.50               # soft cut under his line: the door, just opened
T["door_open"] = T["cut_s2_04"] - 0.05  # the latch's tail and a soft swing
T["scooter"] = T["cut_s2_04"] + 0.30    # far off in the lane, through the open door
T["box_take"] = T["cut_s2_04"] + 0.90   # the courier's hands give her the box (cardboard, a soft scrape)
T["hug"] = T["cut_s2_04"] + 1.70        # she hugs it to her chest: the box creaks
T["hold_hug"] = (T["hug"], T["hug"] + 1.0)   # HOLD 1.0: her tune holds one warm note
T["cut_s2_05"] = T["cut_s2_04"] + 3.00  # dissolve 0.8 s: years pass (counted in S2-05)
T["dissolve2"] = (T["cut_s2_05"], T["cut_s2_05"] + 0.8)
T["cooker"] = T["cut_s2_05"] + 0.10     # a neighbour's pressure cooker, far, under the dissolve
T["ring"] = T["cut_s2_05"] + 0.35       # her phone rings on the table (a plain marimba ring) and buzzes on the wood
T["cough"] = T["cut_s2_05"] + 1.00      # her small dry cough
T["answer"] = T["cut_s2_05"] + 1.55     # she answers: the ring stops
e = on("l4", T["cut_s2_05"] + 1.80)     # "Mummy, two minutes mein meeting hai..." (phone still low, then at her ear)
T["cut_s2_06"] = T["cut_s2_05"] + 2.40  # cut on action: the phone lifted to her ear
T["cut_s2_07"] = e + 0.35               # soft cut on her eyes settling on the thermometer
T["therm"] = T["cut_s2_07"] + 0.60      # face down on the wood: a small plastic tap
T["hold_therm"] = (T["therm"], T["therm"] + 1.0)   # HOLD 1.0, near silence
T["cut_s2_08"] = T["cut_s2_07"] + 1.80
e = on("l5", T["cut_s2_08"] + 0.10)     # "Bilkul theek hoon, beta. Abhi so ke uthi thi." (sweet, steady)
e = on("l6", e + 0.18)                  # "Achha. Main call back karta hoon." (phone, over her smile)
T["call_drop"] = e + 0.15               # the line cuts: two soft pips, then nothing in the earpiece; the theme stops
T["hold_phone"] = (T["call_drop"] + 0.2, T["call_drop"] + 1.5)   # HOLD 1.5: the phone still at her ear, slow push
T["crow"] = T["call_drop"] + 0.75       # one far crow in the hold
T["bell4"] = T["call_drop"] + 1.50      # BELL 4: her head turns at once
T["dong4"] = T["bell4"] + 0.50
T["cut_s2_09"] = T["bell4"] + 0.80      # cut on action (she rises); the bell's tail bridges
T["door_open2"] = T["cut_s2_09"] - 0.02
T["dog"] = T["cut_s2_09"] + 0.70        # the lane empty: a far dog
T["box_lift"] = T["cut_s2_09"] + 1.20   # she stoops and lifts the box off the mat
T["box_set"] = T["cut_s2_09"] + 2.10    # cardboard set on cardboard: a dull soft knock
T["hold_box"] = (T["box_set"], T["box_set"] + 1.5)   # HOLD 1.5: one high note that ends
T["end"] = T["box_set"] + 1.50
END = T["end"]
N = int(round((END + TAIL - R0) * SR))
def ix(t): return int(round((t - R0) * SR))
tt = R0 + np.arange(N) / SR


def env(points):
    """piecewise-linear dB envelope over the reel clock: [(t, dB), ...]"""
    p = sorted(points); return db(np.interp(tt, [q[0] for q in p], [q[1] for q in p]))
def ramp(t0, t1):  # 0 before t0, 1 after t1, equal-power in between
    x = np.clip((tt - t0) / max(1e-6, t1 - t0), 0, 1); return np.sin(x * np.pi / 2) ** 2
def full(x):
    if len(x) < N: print(f"  note: a layer is {len(x) / SR:.1f} s, padded to {N / SR:.1f} s")
    return x[:N] if len(x) >= N else np.pad(x, (0, N - len(x)))
def at(x, t):
    out = np.zeros(N); i = ix(t)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i); out[i:i + n] = x[:n]; return out
def chain(parts, t0):
    """unlooped stretches of real recordings joined end to end with 1 s equal-power crossfades, from reel time t0"""
    out = None; xf = int(1.0 * SR)
    for f, a, b in parts:
        x = load(f, a, b - a)
        if out is None: out = x; continue
        w = np.sin(np.linspace(0, np.pi / 2, xf)) ** 2
        out = np.concatenate([out[:-xf], out[-xf:] * (1 - w) + x[:xf] * w, x[xf:]])
    return at(out, t0)


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):
        i = ix(t)
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, N - i)]; a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_full(self, x, pan=0.0, g=None):
        x = x[:N] if len(x) >= N else np.pad(x, (0, N - len(x)))
        if g is not None: x = x * g
        a = (pan + 1) * np.pi / 4; self.L += x * np.cos(a); self.R += x * np.sin(a)
    def arr(self): return np.stack([self.L, self.R], 1)


# ---------- voice bus ----------
voice = Bus()
VPK = max(20 * np.log10(np.abs(v["x"]).max()) for v in V.values() if v["spk"] == "MUMMY")
def place(lid): return T[lid] - V[lid]["lead"]
PHONE_DB = -2.0      # the phone voice sits 2 dB under her (it is small and narrow, but every word must read)
for lid in V:
    x = V[lid]["x"]; t0 = place(lid)
    if V[lid]["spk"] == "MUMMY":
        voice.put(x, t0); voice.put(wet(np.pad(x, (0, SR)), IR_HALL, -19), t0)
    else:
        y = phone_band(x); y = y / rms(y) * rms(x) * db(PHONE_DB)
        if lid == "l4":
            # his first words come from the phone still low in her hand (smaller, a little of the hall), then at her ear
            loc = np.arange(len(y)) / SR + t0
            k = np.sin(np.clip((loc - (T["cut_s2_06"] - 0.25)) / 0.35, 0, 1) * np.pi / 2) ** 2
            far = lp(y, 2600, 2) * db(-6)
            far_w = wet(np.pad(far, (0, SR)), IR_HALL, -12)[: len(y)]
            y = (far + far_w) * (1 - k) + y * k
        voice.put(y, t0, 0.05)
voice.put(wet(np.pad(laugh, (0, SR)), IR_HALL, -19) * db(-9), T["her_laugh"])
voice.put(laugh * db(-9), T["her_laugh"])
speech = [(T[l], T[l] + V[l]["body"]) for l in V]

# ---------- sections ----------
# A: rung one inside (door shut), B: rung one door open (S2-04), C: rung two inside, D: rung two door open (S2-09)
cA_B, cB_C, cC_D = T["door_open"] + 0.15, T["cut_s2_05"], T["door_open2"] + 0.15
def sect(vals):
    d0, d1 = T["dissolve2"]
    pts = [(R0, vals[0]), (cA_B - 0.2, vals[0]), (cA_B + 0.45, vals[1]), (d0, vals[1]), (d1, vals[2]),
           (cC_D - 0.2, vals[2]), (cC_D + 0.45, vals[3]), (END + TAIL, vals[3])]
    return env(pts)
L = (END + TAIL - R0) + 0.2

# ---------- beds: unlooped real recordings, slow drift ----------
beds = Bus()
# the hall's room tone (the Hook's file, a stretch Scene 1 did not use): both rungs
room = full(load(H + "sfx/src/fs-635732_612689.mp3", 50.0, L))
room = notch(notch(hp(room, 130), 200), 300)
beds.put_full(rms_to(room, -20 - 31) * drift(N, 2.5, 1.7, 11), -0.1, sect([0, 0, 1, 0]))
# the ceiling fan: rung one only. In rung two she is ill and in a shawl: the fan is off (the room quieter, emptier)
fan = full(load(H + "sfx/src/fs-803447_15375955.mp3", 0.5, L))
fan = notch(hp(fan, 160), 200)
beds.put_full(rms_to(fan, -20 - 37) * drift(N, 2.0, 1.3, 12), 0.15, sect([0, 0, -80, -80]))
def outside_versions(x):
    return dict(wall=lp(hp(x, 250), 2600), open=lp(hp(x, 180), 7500))
w_wall = sect([0, -80, 0, -80]); w_open = sect([-80, 0, -80, 0])
# midday birds through the right-wall window (mynas and sparrows), rung one only; overcast rung two has none
bd = full(load(S + "fs-752071_71257.mp3", 14.5, L)); bv = outside_versions(bd)
lvl = sect([-36, -31, -80, -80])
for k, w in (("wall", w_wall), ("open", w_open)):
    beds.put_full(rms_to(bv[k], -20) * drift(N, 3.0, 2.3, 13), 0.7, w * lvl)
# the far lane: rung one (Scene 1's Mumbai morning file, its unused end, then an Indian street), rung two (the street's
# later stretch, then far scooters and voices): only ever a far wash, never intelligible
lane1 = chain([(S1D + "sfx/src/fs-612272_13578264.mp3", 44.0, 56.5), (S + "fs-509181_4290180.mp3", 18.0, 24.0)], R0 - 0.1)
lane2 = chain([(S + "fs-509181_4290180.mp3", 24.0, 36.6), (S + "fs-450702_612689.mp3", 30.0, 43.6)], T["cut_s2_05"] - 0.5)
k12 = ramp(T["dissolve2"][0], T["dissolve2"][1])
lane = lane1 * (1 - k12) + lane2 * k12
lw = dict(wall=lp(hp(lane, 150), 900), open=lp(hp(lane, 120), 3000))
lvl = sect([-40, -33, -43, -36])
for k, w in (("wall", w_wall), ("open", w_open)):
    lk = lw[k]; ref = rms(lk[ix(R0 + 0.5):ix(END)])
    beds.put_full(lk / ref * db(-20) * drift(N, 2.5, 2.9, 14), 0.35, w * lvl)
# beds thin while people talk and swell back in the gaps (3 dB, slow 0.4 s rides)
spm = np.zeros(N)
for l in V: spm[max(0, ix(T[l] - 0.15)):ix(T[l] + V[l]["body"] + 0.1)] = 1
spm = np.convolve(spm, np.ones(int(0.4 * SR)) / int(0.4 * SR), "same")
bed_duck = db(-spm * 3)
beds.L *= bed_duck; beds.R *= bed_duck

# ---------- foley and story sounds ----------
fx = Bus()
def hit(x, t, pk, pan=0.0, roomg=-20, fi=0.003, fo=0.04, ir=IR_HALL, bus=None):
    b = bus or fx; x = fade(peak_to(x, VPK + pk), fi, fo)
    b.put(x, t, pan)
    if roomg is not None: b.put(wet(np.pad(x, (0, SR)), ir, roomg), t, pan)

# a far crow outside the window as the midday opens (S2-01)
cw = lp(hp(load(S1D + "sfx/src/fs-249567_2474372.mp3", 6.05, 1.3), 400), 4500)
fx.put(fade(rms_to(cw, -20 - 33), 0.02, 0.3), R0 + 0.9, 0.75); fx.put(wet(np.pad(rms_to(cw, -20 - 33), (0, SR)), IR_OUT, -8), R0 + 0.9, 0.75)
# the plate drawn back across the table, ending in a small steel clink (the clink 1.15 s into this cut)
pl = load(S + "fs-275584_3191786.mp3", 0.30, 1.40)
hit(hp(pl, 200), T["plate"] - 1.15, -21, 0.05, -20, 0.08, 0.15)
# BELL 3 and BELL 4: the Hook's bell (one bell sound for the whole reel), close, above the door (frame right)
bell = hp(load(H + "sfx/src/fs-709948_3199363.mp3", 0.88, 1.72), 150)
for b in ("bell3", "bell4"):
    bx_ = bell.copy()
    if b == "bell3":   # its ring ducked under her soft laugh (as the Hook ducked it under her name)
        a_ = int((T["l2"] - 0.10 - (T["bell3"] - 0.02)) * SR)
        if 0 < a_ < len(bx_):
            bx_[a_:] *= np.interp(np.arange(len(bx_) - a_), [0, int(0.15 * SR), len(bx_) - a_], [1, db(-16), db(-20)])
    hit(bx_, T[b] - 0.02, -4, 0.35, -16, 0.004, 0.25)
# her chair slides back as she half rises (the Hook's chair, softer and shorter)
ch = load(H + "sfx/src/fs-232932_4211564.mp3", 0.45, 0.70)
hit(lp(ch, 6000), T["chair"], -21, 0.1, -18, 0.03, 0.2)
# the front door, just opened (the same door as Scene 1: its swing, without the latch hit)
do = load(S1D + "sfx/src/fs-237403_1502374.mp3", 0.40, 0.75)
hit(hp(do, 90), T["door_open"], -15, 0.3, -18, 0.03, 0.2)
# a scooter far off in the lane, through the open door (one pass)
sc = load(S + "fs-450702_612689.mp3", 12.5, 5.0)
sc = lp(hp(sc, 120), 5000) * np.interp(np.arange(int(5.0 * SR)) / SR, [0, 1.2, 3.2, 5.0], [0, 1, 0.7, 0])[: len(sc)]
fx.put(rms_to(sc, -20 - 31), T["scooter"], 0.5); fx.put(wet(np.pad(rms_to(sc, -20 - 31), (0, SR)), IR_OUT, -10), T["scooter"], 0.5)
# cardboard: the box handed over, then her hug (the box creaks); in rung two the box lifted off the mat
hb = load(S + "fs-425775_7179420.mp3", 2.00, 0.60)
hit(bp(hb, 150, 9000), T["box_take"], -23, 0.2, -20, 0.03, 0.15)
hg = load(S + "fs-425775_7179420.mp3", 11.00, 0.80)
hit(bp(hg, 150, 9000), T["hug"], -24, 0.2, -20, 0.05, 0.25)
bl_ = load(S + "fs-425775_7179420.mp3", 5.00, 0.80)
hit(bp(bl_, 150, 9000), T["box_lift"], -25, 0.25, -20, 0.05, 0.25)
# cardboard set on cardboard: a dull soft knock (no ring, top rolled off)
bx = load(S + "fs-215475_9083.mp3", 0.75, 0.60)
hit(lp(bx, 3000), T["box_set"] - 0.05, -17, 0.3, -18, 0.003, 0.25)
# a neighbour's pressure cooker, far, one whistle (its first whistle; Scene 1 used a later one)
ck = load(S1D + "sfx/src/fs-536520_8268006.mp3", 1.30, 2.30)
ck = lp(hp(ck, 1200), 7200, 2)
ck = rms_to(ck, -20 - 35) * np.interp(np.arange(len(ck)) / SR, [0, 0.4, 1.6, 2.3], [0, 1, 0.8, 0])
fx.put(wet(np.pad(ck, (0, SR)), IR_FAR, -8) + np.pad(ck, (0, SR)) * 0.6, T["cooker"], 0.7)


def marimba(freq, dur=0.45):
    """one soft marimba-like bar (synthesized): fundamental and the 4x and ~10x partials, fast decays"""
    t = np.arange(int(dur * SR)) / SR
    y = np.sin(2 * np.pi * freq * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * freq * 3.93 * t) * np.exp(-t * 30) \
        + 0.12 * np.sin(2 * np.pi * freq * 9.2 * t) * np.exp(-t * 60)
    return fade(y, 0.002, 0.05)
# her phone's ringtone: a plain original four-note marimba ring, twice, from a small speaker on the table
ring = np.zeros(int(1.3 * SR))
for i, f in enumerate([880.0, 1046.5, 1318.5, 1046.5]):
    n = marimba(f); s = int(i * 0.15 * SR); ring[s:s + len(n)] += n
ring2 = np.concatenate([ring[: int(0.75 * SR)], ring[: int(0.75 * SR)]])
ring2 = lp(hp(ring2, 600, 2), 6500, 2)
cut_ans = int((T["answer"] - T["ring"]) * SR)
ring2 = fade(ring2[:cut_ans], 0.002, 0.03)
hit(ring2, T["ring"], -16, -0.05, -16, 0.002, 0.03)
# and its buzz on the wood, with the ring (Cell phone vibrate on a hard table)
bz = load(S + "fs-369839_1480854.mp3", 0.38, 1.10)
bz = fade(hp(bz, 90)[: cut_ans], 0.01, 0.03)
hit(bz, T["ring"] - 0.02, -24, -0.05, -20, 0.01, 0.03)
# her small dry cough, at the table in the wide
cg = load(S + "fs-151213_140737.mp3", 0.06, 0.42)
hit(lp(cg, 6000), T["cough"], -23, -0.05, -16, 0.005, 0.08)
# the thermometer laid face down: a tiny plastic tap on the wood
th = load(S + "fs-552615_9961300.mp3", 0.33, 0.40)
hit(lp(th, 6000), T["therm"] - 0.06, -26, 0.15, -22, 0.002, 0.1)
# the call drops: two short soft pips in the earpiece, then nothing
pip = np.sin(2 * np.pi * 480 * np.arange(int(0.11 * SR)) / SR); pip = fade(pip, 0.006, 0.02)
pips = np.concatenate([pip, np.zeros(int(0.13 * SR)), pip])
hit(phone_band(pips), T["call_drop"], -22, 0.05, None)
# one far crow in the hold (a different caw)
cw2 = lp(hp(load(S1D + "sfx/src/fs-249567_2474372.mp3", 9.35, 1.10), 400), 4000)
fx.put(fade(rms_to(cw2, -20 - 36), 0.02, 0.3), T["crow"], 0.7); fx.put(wet(np.pad(rms_to(cw2, -20 - 36), (0, SR)), IR_FAR, -10), T["crow"], 0.7)
# rung two's front door: the same door opened, this time from the latch (the file's later events are its closing)
do2 = load(S1D + "sfx/src/fs-237403_1502374.mp3", 0.06, 1.05, "asetrate=48000*0.97,aresample=48000")
hit(hp(do2, 90), T["door_open2"] - 0.05, -15, 0.3, -18, 0.004, 0.25)
# the lane empty: one far dog, two barks
dg = lp(hp(load(S + "fs-737196_5287430.mp3", 1.45, 0.95), 300), 4500)
fx.put(fade(rms_to(dg, -20 - 34), 0.01, 0.2), T["dog"], 0.6); fx.put(wet(np.pad(rms_to(dg, -20 - 34), (0, SR)), IR_OUT, -6), T["dog"], 0.6)

# ---------- the phone line: open from the start (rung one) and from her answer (rung two) until it drops ----------
line = Bus()
hiss = np.random.default_rng(31).normal(0, 1, N); hiss = rms_to(bp(hiss, 400, 3000, 2), -20 - 50)
open1 = env([(R0, -80), (R0 + 0.1, 0), (T["cut_s2_04"] + 1.6, 0), (T["cut_s2_04"] + 1.9, -80), (END + TAIL, -80)])
open2 = env([(R0, -80), (T["answer"], -80), (T["answer"] + 0.05, 0), (T["call_drop"] - 0.01, 0), (T["call_drop"] + 0.01, -80), (END + TAIL, -80)])
line.put_full(hiss, 0.05, open1 + open2)
# the office behind him (rung two): far keys, through the phone, only while he is on the line
ty = full(at(load(S + "fs-684760_13091475.mp3", 6.0, T["call_drop"] - T["answer"] + 0.5), T["answer"]))
ty = phone_band(lp(ty, 6000, 2)) if np.abs(ty).max() > 0 else ty
far_k = env([(R0, -6), (T["cut_s2_06"] - 0.25, -6), (T["cut_s2_06"] + 0.1, 0), (END + TAIL, 0)])
tyr = rms(ty[ix(T["answer"]):ix(T["call_drop"])])
his = np.zeros(N)       # the office only while he talks (her own lines are heard in the room, not through the earpiece)
for l in ("l4", "l6"): his[max(0, ix(T[l] - 0.3)):ix(T[l] + V[l]["body"] + 0.15)] = 1
his = np.convolve(his, np.ones(int(0.2 * SR)) / int(0.2 * SR), "same")
line.put_full(ty / tyr * db(-20 - 28) * drift(N, 2.0, 1.1, 15), 0.05, open2 * far_k * his)
# the phone line belongs to the fx stem
fx.L += line.L; fx.R += line.R

# ---------- Scene 1's tail, melting into midday ----------
subj = Bus()
tail = load_st(S1D + "S1-tail.wav", 0.5)          # S1-tail.wav starts at reel 40.41; this file starts at 40.91
tail = tail[:N] if len(tail) >= N else np.pad(tail, ((0, N - len(tail)), (0, 0)))
k_out = 1 - ramp(T["dissolve"][0], T["dissolve"][1])
subj.L += tail[:, 0] * db(-G1) * k_out; subj.R += tail[:, 1] * db(-G1) * k_out
k_in = ramp(T["dissolve"][0] - 0.05, T["dissolve"][1])
for b in (beds, fx):
    b.L *= k_in; b.R *= k_in

# ---------- music: her theme, losing notes ----------
MUS = dict(file=S1D + "music/src/Midvinter.mp3", title="Midvinter", artist="Scott Buckley",
           url="https://www.scottbuckley.com.au/library/midvinter/")
OFF_S1_END = S1T["music"]["A"]["track_offset_at_file_end"]   # the track's place at Scene 1's last sample (36.46 s)
ref = load_st(MUS["file"], 1.55, 20.2).mean(1)
MGAIN = db(-20) / rms(ref[np.abs(ref) > 0.01 * np.abs(ref).max()])   # Scene 1's playing level = speech level
def piece(off0, off1, t_at, fi=0.05, fo=0.3, hpf=None):
    """the track from off0 to off1 placed so that off0 sounds at reel time t_at"""
    m = load_st(MUS["file"], off0, off1 - off0) * MGAIN
    if hpf: m = hp(m, hpf, 2)
    m = np.stack([fade(m[:, c], fi, fo) for c in (0, 1)], 1)
    out = np.zeros((N, 2)); i = ix(t_at)
    if i < 0: m = m[-i:]; i = 0
    n = min(len(m), N - i); out[i:i + n] = m[:n]; return out
d0, d1 = T["dissolve"]
# rung one: the theme carries on from Scene 1 at the same place in the track, lighter: the left hand's low notes gone
t_r1_end = T["dissolve2"][1]
p1 = piece(OFF_S1_END, OFF_S1_END + (t_r1_end - R0) + 0.3, R0, 0.002, 0.6, hpf=230)
# the hug's HOLD: one warm held chord (the track's own, from its ending: G3 and C4 ringing), into the years
p2 = piece(250.86, 254.6, T["hug"] + 0.05, 0.01, 1.2)
# rung two: the track's sparse outro, slower and fewer (single notes, the last ones low), gone before the thermometer
OUT0 = 245.60; t_out0 = T["cut_s2_05"] + 0.55
p3 = piece(OUT0, 250.55, t_out0, 0.3, 0.9)
# her lie: one soft chord under it (E4 and G4), cut dead with the line
p4 = piece(255.20, 259.30, T["l5"] - 0.45, 0.02, 0.6)   # its attack just before her first word
# the unopened box: one high note that rings out and ends (the top of the track's last chord, its low notes filtered)
p5 = piece(259.35, 268.0, T["box_set"] + 0.05, 0.01, 2.0, hpf=450)
mus_raw = p1 + p2 + p3 + p4 + p5

def music_env():
    """dB of the theme against the speech level (as Scene 1): 21 or so under lines, up in the gaps (capped)."""
    pts = [(R0, -23), (d1, -21)]
    sp = sorted((T[l], T[l] + V[l]["body"], l) for l in V)
    under = {"l1": -21, "l2": -24, "l3": -22, "l4": -22, "l5": -26, "l6": -26}
    for s, e_, l in sp:
        pts += [(s - 0.1, under[l]), (e_ + 0.05, under[l])]
    e1, e3 = T["l1"] + V["l1"]["body"], T["l3"] + V["l3"]["body"]
    pts += [(e1 + 0.3, -18), (T["bell3"] - 0.1, -18), (T["bell3"] + 0.05, -23), (T["cut_s2_03"] + 0.4, -22)]   # the bell takes the moment
    pts += [(e3 + 0.3, -16), (T["hug"], -15), (T["hug"] + 0.3, -13), (T["hold_hug"][1], -13),        # HOLD: the warm note
            (T["dissolve2"][0], -15), (T["dissolve2"][1], -19)]
    pts += [(T["ring"], -19), (T["l4"] - 0.1, -22)]
    e4 = T["l4"] + V["l4"]["body"]
    pts += [(e4 + 0.2, -20), (T["cut_s2_08"] - 0.6, -24)]
    pts += [(T["call_drop"] - 0.005, -24), (T["call_drop"] + 0.04, -80),                                 # the theme stops dead
            (T["box_set"] - 0.01, -80), (T["box_set"] + 0.05, -15), (END, -17), (END + 2.5, -30), (END + TAIL, -45)]
    return env(pts)

def music_bus():
    m = mus_raw.copy()
    mid = np.stack([bp(m[:, ch], 1000, 4000, 1) for ch in (0, 1)], 1)
    sp_mask = np.zeros(N)
    for s, e_ in speech: sp_mask[max(0, ix(s - 0.1)):ix(e_ + 0.1)] = 1
    sp_mask = np.convolve(sp_mask, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    m = m - mid * (1 - db(-2.5)) * sp_mask[:, None]      # a 2.5 dB dip at 1 to 4 kHz under the voices
    return m * music_env()[:, None]


# ---------- write ----------
def wav(name, a, sec=None):
    a = a[: int(sec * SR)] if sec else a
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", name], input=a.astype(np.float32).tobytes())
def lufs_of(a):
    wav("_m.wav", a); e = subprocess.run(["ffmpeg", "-i", "_m.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    os.remove("_m.wav"); return float(e.split("I:")[-1].split("LUFS")[0])

os.makedirs("stems", exist_ok=True); os.makedirs("listen", exist_ok=True)
FILE_LEN = END - R0
# master gain: her voice at exactly Scene 1's level for her (Scene 1's MUMMY lines, measured on its voice stem)
s1v = load_st(S1D + "stems/voice.wav")
s1m = np.concatenate([s1v[int((L_["start"] - S1T["file_starts_at"]) * SR):int((L_["end"] - S1T["file_starts_at"]) * SR)]
                      for L_ in S1T["lines"] if L_["speaker"] == "MUMMY"])
L_s1m = lufs_of(s1m)
va = voice.arr()
s2m = np.concatenate([va[ix(T[l]):ix(T[l] + V[l]["body"])] for l in V if V[l]["spk"] == "MUMMY"])
L_s2m = lufs_of(s2m * db(G1))
G = G1 + (L_s1m - L_s2m)
lim = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000"
SUBJ = subj.arr() * db(G1 - G)        # Scene 1's tail keeps exactly its own level
mb = music_bus()
for nm, a in [("voice", voice.arr()), ("beds", beds.arr()), ("fx", fx.arr()), ("subjective", SUBJ), ("music", mb)]:
    wav(f"stems/{nm}.wav", a * db(G), FILE_LEN)
mix = (voice.arr() + beds.arr() + fx.arr() + SUBJ + mb) * db(G)

def edge(a, n_end):   # the start continues Scene 1 (by design); 120 ms out
    a = a.copy(); k = int(0.12 * SR); e0 = int(n_end * SR); a[e0 - k:e0] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 2
    return a[:e0]
wav("_pre.wav", edge(mix, FILE_LEN)); wav("_tail.wav", mix[int((FILE_LEN - 0.5) * SR):])
for src, dst in [("_pre.wav", "S2-mix.wav"), ("_tail.wav", "S2-tail.wav")]:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", lim, "-c:a", "pcm_s24le", dst]); os.remove(src)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "S2-mix.wav", "-c:a", "libmp3lame", "-b:a", "256k", "S2-mix.mp3"])
# joined for the listening page: Scene 1 (from its first sample, reel 5.50) up to just before its fade-out edge, its own
# tail across the last 0.13 s, then Scene 2 (which starts on that tail)
s1 = load_st(S1D + "S1-mix.wav"); s1t = load_st(S1D + "S1-tail.wav"); s2 = load_st("S2-mix.wav")
R1, T1 = S1T["file_starts_at"], S1T["tail_for_join"]["starts_at"]
cut_a = R0 - 0.13
xf = int(0.01 * SR); w = np.linspace(0, 1, xf)[:, None]
pa = s1[: int((cut_a - R1) * SR)]
pb = s1t[int((cut_a - T1) * SR): int((R0 - T1) * SR)]
j = np.concatenate([pa[:-xf], pa[-xf:] * (1 - w) + pb[:xf] * w, pb[xf:-xf], pb[-xf:] * (1 - w) + s2[:xf] * w, s2[xf:]])
wav("_j.wav", j)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "_j.wav", "-c:a", "libmp3lame", "-b:a", "256k", "listen/S1+S2.mp3"])
os.replace("_j.wav", "listen/S1+S2.wav")


# ---------- timing.json ----------
heard = {f: [(float(l.split()[0].split("-")[0]), float(l.split("-", 1)[1].split()[0]), l.split()[-1]) for l in open(f"takes/heard-{t}.txt") if l.strip()]
         for t, f in TK.items()}
def words(lid):
    v = V[lid]; ws = [w for w in v["txt"].split() if not w.startswith("(") and not w.endswith(")")]
    tp = v["tempo"]; on_t, off_t = v["a"] + v["lead"] * tp, v["a"] + (v["lead"] + v["body"]) * tp
    hw = [h for h in heard[v["f"]] if max(on_t - 0.4, v["a"]) <= (h[0] + h[1]) / 2 <= min(off_t + 0.15, v["b"])]
    while len(hw) > len(ws) > 0:   # Whisper split a word ("taba" "yaha" for tabiyat): join the pair that best matches the script
        def score(k):
            m = hw[:k] + [(hw[k][0], hw[k + 1][1], hw[k][2] + hw[k + 1][2])] + hw[k + 2:]
            return sum(SequenceMatcher(None, w.lower().strip(".,!?"), h[2].strip(".,!?|")).ratio() for w, h in zip(ws, m))
        k = max(range(len(hw) - 1), key=score)
        hw[k:k + 2] = [(hw[k][0], hw[k + 1][1], hw[k][2] + hw[k + 1][2])]
    laughf = v["txt"].startswith("(")
    if hw and not laughf:   # Whisper's word times run early: stretch them onto the line's real first and last sound
        h0, h1 = hw[0][0], hw[-1][1]; sc = (off_t - on_t) / max(1e-3, h1 - h0)
        hw = [(on_t + (a - h0) * sc, on_t + (b - h0) * sc, w) for a, b, w in hw]
    elif hw:               # a laugh before the words: anchor on the last sound only, the laugh keeps its own time
        sh = off_t - hw[-1][1]; hw = [(a + sh, b + sh, w) for a, b, w in hw]
        if hw[0][1] - hw[0][0] > 0.7: hw[0] = (hw[0][1] - 0.5, hw[0][1], hw[0][2])
        hw[0] = (max(hw[0][0], on_t + 0.3), hw[0][1], hw[0][2])
    t0 = place(lid); out = []
    if laughf and hw:
        out.append({"w": "(laughs)", "s": round(T[lid], 2), "e": round(t0 + (hw[0][0] - v["a"]) / tp - 0.05, 2)})
    if len(hw) == len(ws):
        out += [{"w": w, "s": round(t0 + (h[0] - v["a"]) / tp, 2), "e": round(t0 + (h[1] - v["a"]) / tp, 2)} for w, h in zip(ws, hw)]
    else:
        out += [{"w": h[2] + " (heard)", "s": round(t0 + (h[0] - v["a"]) / tp, 2), "e": round(t0 + (h[1] - v["a"]) / tp, 2)} for h in hw]
    return out
cuts = ["cut_s2_02", "cut_s2_03", "cut_s2_04", "cut_s2_05", "cut_s2_06", "cut_s2_07", "cut_s2_08", "cut_s2_09"]
cut_t = [R0] + [T[c] for c in cuts] + [END]
timing = {
    "scene": "Darwaza S2 (two calls, two bells)", "clock": "reel seconds (the Hook starts at 0)",
    "file_starts_at": R0, "file_ends_at": round(END, 3), "file_length": round(FILE_LEN, 3),
    "scene_picture_length": round(FILE_LEN, 3), "sample_rate": SR, "master_gain_db": round(G, 2),
    "files": {"A": "S2-mix.wav"},
    "join_in": "Scene 1 S1-mix.wav up to reel 40.78, its tail S1-tail.wav to 40.91, then this file (which starts on that tail)",
    "tail_for_join": {"A": "S2-tail.wav", "starts_at": round(END - 0.5, 3),
                      "note": "the scene running on 4 s past its end (the room, the thin lane, the last high note dying); crossfade S3 in over it"},
    "music": {"A": {"title": MUS["title"], "artist": MUS["artist"], "licence": "CC BY 4.0", "url": MUS["url"],
                    "stem": "stems/music.wav (swap this stem only if candidate B is picked)",
                    "pieces": [
                        {"what": "rung one: the theme carries on from Scene 1, its low notes filtered (lighter)", "track": [OFF_S1_END, round(OFF_S1_END + (t_r1_end - R0), 2)], "at": R0},
                        {"what": "the hug's HOLD: one warm held chord", "track": [250.86, 254.6], "at": round(T["hug"] + 0.05, 3)},
                        {"what": "rung two: the sparse outro, slower, the last notes low", "track": [OUT0, 250.55], "at": round(t_out0, 3)},
                        {"what": "under her lie: one soft chord fading under his Achha; anything left stops dead with the call", "track": [255.2, 259.3], "at": round(T["l5"] - 0.45, 3)},
                        {"what": "the unopened box: one high note that rings out and ends", "track": [259.35, 268.0], "at": round(T["box_set"] + 0.05, 3)}]}},
    "lines": [{"id": "S2-" + lid, "speaker": V[lid]["spk"], "voice": "phone (filtered)" if V[lid]["spk"] == "BETA" else "close",
               "text": V[lid]["txt"], "file": V[lid]["f"], "take_cut": [round(V[lid]["a"], 3), round(V[lid]["b"], 3)], "tempo": V[lid]["tempo"],
               "placed_at": round(place(lid), 3), "start": round(T[lid], 2), "end": round(T[lid] + V[lid]["body"], 2),
               "words": words(lid)} for lid in V],
    "her_laugh": {"file": S1D + "takes/take-c.mp3", "take_cut": [21.46, 22.43], "at": round(T["her_laugh"], 3), "gain_db": -9},
    "beats": {k: (round(v, 3) if not isinstance(v, tuple) else [round(v[0], 3), round(v[1], 3)]) for k, v in T.items() if k not in V},
    "cuts_planned_from_audio": {f"S2-0{i + 1}": [round(cut_t[i], 2), round(cut_t[i + 1], 2)] for i in range(9)},
}
json.dump(timing, open("timing.json", "w"), indent=1)
print(f"S2 file {R0} to {END:.2f} (reel), {FILE_LEN:.2f} s; master gain {G:.2f} dB (S1 {G1}); her lines S1 {L_s1m:.2f} LUFS, S2 at S1 gain {L_s2m:.2f}")
for i in range(9): print(f"  S2-0{i + 1}  {cut_t[i]:6.2f} to {cut_t[i + 1]:6.2f}  ({cut_t[i + 1] - cut_t[i]:.2f} s)")
for l in V: print(f"  {l} {V[l]['spk']:5} {T[l]:6.2f} to {T[l] + V[l]['body']:6.2f}")
