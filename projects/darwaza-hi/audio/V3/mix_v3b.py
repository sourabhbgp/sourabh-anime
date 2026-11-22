"""Darwaza v3b: v3 with the pace of the Hook and every join fixed (PACE-NOTES.md, AUDIO-BRIEF-V3-PACE.md). Run here:
    ../../../../.venv-voice/bin/python mix_v3b.py
What changed from mix_v3.py: PAD (seconds put in before a konte cut) gives the fall a held stillness and a slow way into
the past, and a breath at every rushed join; the voices are untouched (same takes, same cuts, same tempo). The bansuri's
two parts are re-timed (pitch kept) so every phrase still lands where v3 put it against the picture. v3 is kept as is.

Story: ../../STORY-V3.md (section 1 curve, 2 scene caps, 5 music). Cuts: ../../board/konte.json (V3-PLAN.md). Hook option A:
../../HOOK-3S.md. The fall: ../../board/H-FALL-PLAN.md.
Voices (approved, reused): ../H/takes/line-e.wav (take E, re-timed for option A, the last "aayi!" cut to "aay..." by the box),
../S1/takes/take-a.mp3 (his sweater line trimmed inside the take at its pauses), ../S2/takes/take-a/b/c.mp3 (as Scene 2
picked them). New (takes/, ElevenLabs Text to Dialogue, eleven_v4, stability 0.0): s3b-a/b (voice note, her hope), floor-a
(courier, her try at his name), end-a/b (her three lines to the sweater; end-b gives only her wordless laugh in the zoom).
Sounds: ../H, ../S1, ../S2 sfx/src (Freesound CC0, their CREDITS.md) and sfx/src here (CREDITS.md). Music: the bansuri (raga
Bhairav alap, Prithoo, public domain) and a tanpura in E (Freesound 148850, CC0), music/src.
Writes darwaza-v3b-mix.wav/.mp3, stems-v3b/{voice,room,sfx,music}.wav, timing-v3b.json.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, iirnotch, lfilter

SR = 48000
END = 130.0                       # provisional buffer length (v3b: 124 was shorter than the v3b reel); the real end (black + 1.5 s) is set by the timeline
N = int(round((END + 0.25) * SR))
H, S1D, S2D = "../H/", "../S1/", "../S2/"
HS, S1S, S2S, VS = H + "sfx/src/", S1D + "sfx/src/", S2D + "sfx/src/", "sfx/src/"
KONTE = json.load(open("../../board/konte.json"))


# ---------------------------------------------------------------- helpers
def load(name, start=0.0, dur=None, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", name] + \
          (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
def load_st(name, start=0.0, dur=None, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", name] + \
          (["-af", af] if af else []) + ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64).reshape(-1, 2)
def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x, axis=0)
def hp(x, f, o=4): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x, axis=0)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x, axis=0)
def notch(x, f, q=8): b, a = iirnotch(f, q, fs=SR); return lfilter(b, a, x)
def db(g): return 10 ** (np.asarray(g, dtype=float) / 20)
def rms(x): return np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12
def fade(x, i=0.005, o=0.02):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def peak_to(x, d): return x / (np.abs(x).max() + 1e-12) * db(d)
def rms_to(x, d): return x / rms(x) * db(d)
def nz(x):   # unit RMS over the part that is not padding (beds placed inside a full-length silent layer)
    a = np.abs(x); return x / rms(x[a > 1e-5 * a.max()])
def drift(n, depth_db, period, seed):   # slow random gain ride, never periodic
    r = np.random.default_rng(seed); k = int(n / SR / period) + 3
    return db(np.interp(np.arange(n), np.linspace(0, n, k), r.normal(0, depth_db / 2, k)))
def make_ir(rt60, length=1.2, bright=6000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    ir = np.random.default_rng(seed).normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    return ir
IR_HALL = make_ir(0.7)                    # the hall, tiled floor (the Hook's, Scene 1's and 2's)
IR_FAR = make_ir(1.4, 2.0, 2500, 5)       # far, muffled
IR_OUT = make_ir(0.35, 0.8, 5000, 7)      # the lane: house fronts, short and bright
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)
def withroom(x, g, ir=IR_HALL): return np.pad(x, (0, SR)) + wet(np.pad(x, (0, SR)), ir, g)
def phone_band(x, lo=320, hi=3400):
    y = lp(hp(x, lo, 4), hi, 4); y = y + 0.35 * bp(y, 1500, 2500, 2)
    pk = np.abs(y).max() + 1e-12; return np.tanh(1.8 * y / pk) * pk / np.tanh(1.8)
def speaker_band(x):   # a phone's own small speaker heard in the room (the voice note): narrow, a little honk
    y = lp(hp(x, 420, 4), 5200, 4); y = y + 0.4 * bp(y, 1200, 2600, 2)
    pk = np.abs(y).max() + 1e-12; return np.tanh(1.4 * y / pk) * pk / np.tanh(1.4)
def speech_span(x):
    fr = int(0.01 * SR); e = 20 * np.log10(np.sqrt(np.mean(x[: len(x) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-9)
    idx = np.flatnonzero(e > e.max() - 40); return idx[0] * 0.01, (idx[-1] + 1) * 0.01
def level(x):   # every line to the same speech level first (active speech RMS -20 dBFS), as H, S1, S2 did
    act = x[np.abs(x) > 0.02 * np.abs(x).max()]; return x / rms(act) * db(-20)
def shift_semi(x, semis):   # pitch and formants together, by resampling (length changes)
    r = 2 ** (semis / 12); idx = np.arange(0, len(x) - 1, r); return np.interp(idx, np.arange(len(x)), x)

tt = np.arange(N) / SR
def ix(t): return int(round(t * SR))
def env(points):
    p = sorted(points); return db(np.interp(tt, [q[0] for q in p], [q[1] for q in p]))
def lin(points):
    p = sorted(points); return np.interp(tt, [q[0] for q in p], [q[1] for q in p])
def full(x):
    return x[:N] if len(x) >= N else np.pad(x, (0, N - len(x)))
def at(x, t):
    out = np.zeros(N); i = ix(t)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i); out[i:i + n] = x[:n]; return out
def chain(parts, t0, xf_s=1.0):
    """unlooped stretches of real recordings joined end to end with equal-power crossfades, from reel time t0"""
    out = None; xf = int(xf_s * SR)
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
        x = full(x)
        if g is not None: x = x * g
        a = (pan + 1) * np.pi / 4; self.L += x * np.cos(a); self.R += x * np.sin(a)
    def gain(self, g): self.L *= g; self.R *= g
    def arr(self): return np.stack([self.L, self.R], 1)


# ---------------------------------------------------------------- the cut sheet (konte), for reference and the report
# v3b PACE: seconds put in BEFORE a cut starts (negative = taken out of the cut before it). Every join gets room;
# time is taken back only from dead air inside a scene (S3-A1's clock alone, the E2 days), never from a join or the fall.
PAD = {"S1-01": 1.35,   # the Hook's floor frame: 1.95 -> 3.30 s of held stillness after she lands, before the dissolve
       "S1-02": 1.70,   # S1-01 longer: a 1.6 s dissolve, her young voice only 1.2 s into it (was 0.5 s BEFORE it)
       "S2-02": 0.80,   # S2-01: a 1.3 s dissolve out of the palm on the door; his phone voice 0.9 s in (was 0.1 s)
       "S3-A2": -0.30,  # S3-A1: the clock alone before the bell, 3.1 -> 2.8 s (dead air, taken back)
       "S3-B1": 0.30,   # S3a: the shut door rings out 1.2 s before the voice note scene (was 0.9 s)
       "S3-03": 0.45,   # S3-B1: the chime 0.30 s in (was 0.12), the voice note 0.75 s in (was 0.30)
       "E1-01": 0.60,   # the floor: the scooter fades out and the floor is silent before the first ring
       "E2-02": -0.30, "E2-03": -0.30,   # the days: two of the three dissolve shots 2.5 -> 2.2 s (dead air, taken back)
       "E3-02": 0.30}   # E3-01: her palm down the sleeve 1.5 -> 1.8 s, a breath after "beta" before "Tumne kaha tha na"
KC, t_ = {}, 0.0
for c in KONTE["cuts"]:
    if c.get("refs"): continue
    t_ += PAD.get(c["id"], 0.0)
    KC[c["id"]] = (round(t_, 3), round(t_ + c["secs"], 3)); t_ += c["secs"]
def K(cid, dt=0.0): return KC[cid][0] + dt          # reel time dt seconds into cut cid (as the konte planned it)


# ---------------------------------------------------------------- voices
V = {}
def add_line(lid, spk, txt, x, tempo=1.0, scene=""):
    x = hp(x, 80, 2)
    on, off = speech_span(x)
    V[lid] = dict(x=fade(level(x), 0.012, 0.04), spk=spk, txt=txt, lead=on, body=off - on, tempo=tempo, scene=scene)
def cutseg(f, a, b, tempo=1.0):
    return load(f, a, b - a, None if tempo == 1.0 else f"atempo={tempo}")

# Hook, take E (file times: "Sourabh?" 0.11-0.66, gasp 1.00-1.27, "Aayi" 1.54-1.86, "beta," 1.88-2.24, "aayi!" 2.36-2.86).
# Option A: "Sourabh?" by 0.55; the gasp right behind it; "Aayi beta," from 1.35; "aay..." from 2.12, broken at 2.38 by the box.
E_ = H + "takes/line-e.wav"
HOOK_SEGS = [("Sourabh?", 0.00, 0.80, 0.44), ("(gasp)", 0.97, 1.31, 0.08), ("Aayi beta,", 1.40, 2.27, -0.17),
             ("aay...", 2.31, 2.62, -0.24)]          # (what, file in, file out, offset: reel = file + offset)
hook = np.zeros(int(3.0 * SR))
for w, a, b, off in HOOK_SEGS:
    s = load(E_, a, b - a); s = fade(s, 0.008, 0.006 if w == "aay..." else 0.03)   # the last word ends HARD (the box)
    i = int((a + off) * SR); hook[i:i + len(s)] += s
add_line("H", "MUMMY", "Sourabh? Aayi beta, aay...", hook, scene="H")
V["H"]["lead"] = 0.0; V["H"]["body"] = 2.38 - 0.55     # placed on the reel clock directly (file 0 = reel 0)

# Scene 1, take A (heard-a.txt): his line keeps "(laughs) Mummy," (5.46-7.08) and "itna bhaari sweater kaun pehnega?"
# (9.40-11.31); "wahan heater hai, jacket hai" (7.09-9.18) is cut out at the two pauses around it.
A1 = S1D + "takes/take-a.mp3"
add_line("S1a", "MUMMY", "Haan... ekdum naap ka bana hai.", cutseg(A1, 0.00, 2.74, 0.95), 0.95, "S1")
add_line("S1b", "MUMMY", "Wahan ki thand alag hoti hai, beta.", cutseg(A1, 3.13, 5.36, 0.95), 0.95, "S1")
l2a, l2b = load(A1, 5.46, 7.08 - 5.46), load(A1, 9.40, 11.31 - 9.40)
add_line("S1c", "BETA", "(laughs) Mummy... itna bhaari sweater kaun pehnega?", np.concatenate([fade(l2a, 0.005, 0.03), fade(l2b, 0.03, 0.005)]), 1.0, "S1")
add_line("S1d", "BETA", "Yahin rehne do. Aake pehnunga.", cutseg(A1, 11.67, 13.42, 0.95), 0.95, "S1")
add_line("S1e", "MUMMY", "(laughs) Mudna nahi! Jaate waqt peeche nahi dekhte!", cutseg(A1, 20.84, 24.86), 1.0, "S1")

# Scene 2, as mix_s2.py picked them (take, line index in cuts-*.json, tempo)
CUTS = {t: json.load(open(f"{S2D}takes/cuts-{t}.json"))["cuts"] for t in "abc"}
for lid, spk, txt, tk, k, tempo in [
        ("S2a", "BETA", "Mummy! Aaj pehli salary aayi hai!", "c", 0, 1.0),
        ("S2b", "MUMMY", "(laughs softly) Ghanti baji toh laga... tum aa gaye.", "a", 1, 1.06),
        ("S2c", "BETA", "(laughs) Main nahi hoon, Mummy! Parcel hai, maine bheja hai.", "a", 2, 1.08),
        ("S2d", "BETA", "Mummy, two minutes mein meeting hai. Awaaz bhaari lag rahi hai... tabiyat theek hai?", "b", 3, 1.10),
        ("S2e", "MUMMY", "Bilkul theek hoon, beta. Abhi so ke uthi thi.", "c", 4, 1.0),
        ("S2f", "BETA", "Achha. Main call back karta hoon.", "b", 5, 1.05)]:
    a, b = CUTS[tk][k], CUTS[tk][k + 1]
    add_line(lid, spk, txt, cutseg(f"{S2D}takes/take-{tk}.mp3", a, b, tempo), tempo, "S2")
    V[lid]["src"] = (f"S2/takes/take-{tk}.mp3", round(a, 3), round(b, 3))
s2laugh = level(hp(load(S1D + "takes/take-c.mp3", 21.46, 0.97), 80, 2))

# NEW. S3b: his voice note (take s3b-a; the breath inside it shortened by 0.15 s; a touch quicker: an excited voice note)
vn = np.concatenate([fade(load("takes/s3b-a.mp3", 0.00, 2.77), 0.005, 0.03), fade(load("takes/s3b-a.mp3", 2.92, 4.03 - 2.92), 0.03, 0.04)])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "atempo=1.06", "_vn.wav"], input=vn.astype(np.float64).tobytes())
add_line("S3a", "BETA", "Mummy, aaj shaam ek surprise aa raha hai! Ghar pe hi rehna, haan?", load("_vn.wav"), 1.06, "S3b"); os.remove("_vn.wav")
add_line("S3b", "MUMMY", "Kahin... khud toh nahi aa raha?", load("takes/s3b-b.mp3", 4.05, 6.50 - 4.05), 1.0, "S3b")
# NEW. The floor: the courier through the door (floor-a), her try at his name (floor-a: exhale, "S...", "Sau...")
add_line("F1", "COURIER", "Aunty ji? ... Parcel bahar rakh diya hai!", load("takes/floor-a.mp3", 0.00, 2.75), 1.0, "F")
TRY = [("(exhales)", 2.90, 3.40), ("S...", 3.70, 4.40), ("Sau...", 4.60, 5.55)]
raw = {w: hp(load("takes/floor-a.mp3", a, b - a), 80, 2) for w, a, b in TRY}
gt = db(-20) / rms(raw["Sau..."][np.abs(raw["Sau..."]) > 0.02 * np.abs(raw["Sau..."]).max()])
tries = {w: x * gt for w, x in raw.items()}; tnorm = db(-20)
# NEW. The end (end-a): three lines in one take, gaps left for his answers
add_line("E1", "MUMMY", "Kitne duble ho gaye ho, beta.", load("takes/end-a.mp3", 0.00, 2.25), 1.0, "E2")
add_line("E2", "MUMMY", "(laughs softly) Tumne kaha tha na... aake pehnunga.", load("takes/end-a.mp3", 3.30, 7.05 - 3.30), 1.0, "E3")
add_line("E3", "MUMMY", "Bajne do, beta. Tum khao.", load("takes/end-a.mp3", 8.10, 10.30 - 8.10), 1.0, "E3")
laugh2 = level(hp(load("takes/end-b.mp3", 3.25, 4.45 - 3.25), 80, 2))   # her small wordless laugh at "his" answer


# ---------------------------------------------------------------- the timeline (reel seconds): konte cut times, the voices decide
T, NOTES = {}, []
def on(lid, t): T[lid] = t; return t + V[lid]["body"]
def end_of(lid): return T[lid] + V[lid]["body"]
def not_before(name, want, earliest):
    if earliest > want + 0.005: NOTES.append(f"{name}: wanted {want:.2f}, the voice needs {earliest:.2f} (+{earliest - want:.2f} s)")
    return max(want, earliest)

# Hook (0 to 5.10), option A
T.update(bell1=0.00, dong1=0.50, H=0.55, chair_h=1.20, step1=1.68, step2=1.93, box_trip=2.38, air=(2.40, 2.70),
         knock=2.72, breath_h=2.80, glasses=3.00, body=3.15, bell2=4.35, breath_slow=5.45)
# v3b: the first 2.72 s are v3's exactly. After the knock: glasses, body, then a held stunned stillness (muffled world,
# the ring in her ears), the second bell far away 1.2 s after she lands, one slow breath, and only then the dissolve.
T["H"] = 0.55
# Scene 1 (5.10 to 27.50)
T["dissolve1"] = (KC["S1-01"][0], KC["S1-01"][0] + 1.6)          # v3b: 1.6 s (v3 0.8), the muffled room melts into the morning
on("S1a", T["dissolve1"][0] + 1.2)                                # her young voice once the morning is in (v3: 0.5 s before the dissolve)
e = on("S1b", not_before("S1 'Wahan ki thand'", K("S1-02"), end_of("S1a") + 0.10))
T["pat1"] = T["S1b"] + (3.62 - 3.195) / 0.95; T["pat2"] = T["S1b"] + (4.84 - 3.195) / 0.95   # on "thand" and "beta"
T["fold"] = e + 0.10
e = on("S1c", not_before("S1 his sweater line", K("S1-02", 2.8), T["fold"] + 0.5))
T["lift"] = T["S1c"] + 0.05
T["cut_S1-03"] = not_before("cut S1-03", KC["S1-03"][0], e + 0.25)
T["chair_s1"] = T["cut_S1-03"] + 0.06
e = on("S1d", T["cut_S1-03"] + 0.10)
T["hurt_hold"] = (e, e + 1.0)
T["horn"] = not_before("S1 taxi horn", K("S1-03", 3.3), e + 1.0)
T["cut_S1-07"] = T["horn"] + 0.30
T["wheels"] = (T["cut_S1-07"], T["cut_S1-07"] + 2.8)
e = on("S1e", T["cut_S1-07"] + 0.20)
T["car_door"] = e + 0.35          # konte had it at 20.5 (2.9 s into S1-07); her line runs to here, so it lands after it
T["pull"] = T["car_door"] + 0.30
T["slow1"] = (T["pull"] + 0.3, T["pull"] + 2.1)
T["M_in"] = T["pull"] + 0.60      # the bansuri enters as the taxi pulls away (1.5 s fade in; v3 23.00 = pull + 0.60)
T["crow1"] = T["pull"] + 1.25
T["cut_S1-08"] = KC["S1-08"][0]
T["door_shut"] = T["cut_S1-08"] + 0.50
# Scene 2 (27.50 to 56.50)
T["cut_S2-01"] = KC["S2-01"][0]; T["dissolve2"] = (T["cut_S2-01"], T["cut_S2-01"] + 1.3)   # v3b: 1.3 s (v3 0.8)
e = on("S2a", T["cut_S2-01"] + 0.90)                              # v3b: 0.9 s into the dissolve (v3 0.1 s)
T["s2laugh"] = T["S2a"] + 1.25
T["plate1"] = K("S2-01", 2.9)
T["bell3"] = not_before("BELL 3", KC["S2-02"][0], e + 0.12); T["dong3"] = T["bell3"] + 0.50
T["cut_S2-03"] = T["dong3"]; T["chair_s2"] = T["cut_S2-03"] + 0.10
e = on("S2b", T["cut_S2-03"] + 0.40)
e = on("S2c", max(K("S2-03", 2.7), e - 0.55))   # his laugh under her "tum aa gaye"
T["cut_S2-04"] = not_before("cut S2-04", KC["S2-04"][0], e - 1.6)
T["door_open1"] = T["cut_S2-04"] - 0.05; T["scooter1"] = T["cut_S2-04"] + 0.30
T["box_take"] = T["cut_S2-04"] + 0.90; T["hug"] = T["cut_S2-04"] + 1.70; T["hold_hug"] = (T["hug"], T["hug"] + 1.0)
T["cut_S2-05"] = T["cut_S2-04"] + 2.80; T["dissolve3"] = (T["cut_S2-05"], T["cut_S2-05"] + 0.8)
T["ring1"] = T["cut_S2-05"]; T["cooker2"] = T["cut_S2-05"] + 0.10; T["cough"] = T["cut_S2-05"] + 1.00
T["answer"] = T["cut_S2-05"] + 1.25
e = on("S2d", T["cut_S2-05"] + 1.50)
T["cut_S2-06"] = T["S2d"] + 0.30
T["cut_S2-07"] = not_before("cut S2-07", KC["S2-07"][0], e + 0.15)
T["therm"] = T["cut_S2-07"] + 0.60; T["hold_therm"] = (T["therm"], T["therm"] + 1.0)
T["cut_S2-08"] = T["cut_S2-07"] + 1.80
e = on("S2e", T["cut_S2-08"] + 0.10)
e = on("S2f", not_before("S2 'Achha'", T["cut_S2-08"] + 2.5, e + 0.12))
T["call_drop"] = not_before("S2 call drop", T["cut_S2-08"] + 3.9, e + 0.12)
T["hold_phone"] = (T["call_drop"] + 0.2, T["call_drop"] + 1.5); T["crow2"] = T["call_drop"] + 0.75
T["bell4"] = T["call_drop"] + 1.50; T["dong4"] = T["bell4"] + 0.50
T["cut_S2-09"] = T["bell4"] + 1.40
T["door_open2"] = T["cut_S2-09"] - 0.02; T["dog"] = T["cut_S2-09"] + 0.70; T["box_lift"] = T["cut_S2-09"] + 1.20
T["box_set"] = T["cut_S2-09"] + 2.00; T["hold_box"] = (T["box_set"], T["box_set"] + 1.4)
T["cut_S3-A1"] = T["box_set"] + 1.40                              # v3b: the unopened box held 1.4 s (v3 1.0) before the time jump
S2_OVER = T["cut_S3-A1"] - KC["S3-A1"][0]
if S2_OVER > 0.005: NOTES.append(f"Scene 2 runs {S2_OVER:+.2f} s over its cap (S3a starts {T['cut_S3-A1']:.2f})")
D = T["cut_S3-A1"] - KC["S3-A1"][0]          # everything after Scene 2 keeps the konte clock, moved by Scene 2's overrun
# Scene 3a (56.50 to 66.00): no words
T["clock_on"] = T["cut_S3-A1"]
T["plate_fingers"] = K("S3-A1", 1.6) + D
T["cut_S3-A2"] = KC["S3-A2"][0] + D
T["bell5"] = T["cut_S3-A2"] - 0.50; T["dong5"] = T["cut_S3-A2"]          # the dong on the cut (the bell's own gap is 0.5 s)
T["slow2"] = (T["cut_S3-A2"], KC["S3-A3"][0] + D)
T["box_out"] = K("S3-A2", 2.9) + D; T["scooter2"] = K("S3-A2", 3.1) + D
T["cut_S3-A3"] = KC["S3-A3"][0] + D
T["scrape"] = (T["cut_S3-A3"] + 0.4, T["cut_S3-A3"] + 1.3); T["latch1"] = T["cut_S3-A3"] + 1.6
# Scene 3b (66.00 to 76.00)
T["cut_S3-B1"] = KC["S3-B1"][0] + D
T["chime"] = T["cut_S3-B1"] + 0.30                                # v3b (v3 0.12)
e = on("S3a", T["cut_S3-B1"] + 0.75)                              # v3b (v3 0.30)
T["cut_S3-03"] = KC["S3-03"][0] + D
e = on("S3b", e + 0.18)
T["phone_down"] = e + 0.08; T["comb"] = e + 0.20
T["cut_S3-04"] = not_before("cut S3-04", KC["S3-04"][0] + D, T["comb"] + 0.25)
T["wool1"] = T["cut_S3-04"] + 0.10; T["plate2"] = T["cut_S3-04"] + 0.80
T["cut_S3-05"] = T["cut_S3-04"] + 1.20
T["cut_S3-06"] = max(KC["S3-06"][0] + D, T["cut_S3-05"] + 2.2)   # the wait keeps 2.2 s at least
D3 = T["cut_S3-06"] - (KC["S3-06"][0] + D)
if D3 > 0.005: NOTES.append(f"Scene 3b runs {D3:+.2f} s over its cap to keep the wait (S3-05) at 2.2 s")
D = D + D3
T["bell6"] = T["cut_S3-06"] - 0.08                                     # its dong would strike at the thud: cut off
T["light_dies"] = T["cut_S3-06"] - 0.50
if T["cut_S3-06"] - T["cut_S3-05"] < 1.9: NOTES.append(f"S3-05 (the wait) shortened to {T['cut_S3-06'] - T['cut_S3-05']:.2f} s by the voice")
# The floor (76.00 to 82.00)
T["cut_S3-07"] = KC["S3-07"][0] + D
T["thud2"] = T["cut_S3-07"]; T["bell2b"] = T["cut_S3-07"] + 0.40
e = on("F1", T["cut_S3-07"] + 0.90)
T["box_out2"] = T["F1"] + 1.75; T["scooter3"] = e + 0.35
# E1, the call (82.00 to 90.00): the Scene 2 ringtone, period 1.4 s, cut in the middle of a ring on E1-04
T["cut_E1-01"] = KC["E1-01"][0] + D; T["cut_E1-02"] = KC["E1-02"][0] + D
T["cut_E1-03"] = KC["E1-03"][0] + D; T["cut_E1-04"] = KC["E1-04"][0] + D
T["rings"] = [round(T["cut_E1-01"] + 1.4 * k, 3) for k in range(5)]
T["ring_cut"] = T["cut_E1-04"]
gaps = [r + 0.78 for r in T["rings"] if T["cut_E1-03"] - 0.4 <= r + 0.78 < T["cut_E1-04"]]   # where each ring has finished
T["try_exhale"] = T["cut_E1-03"] + 0.05; T["try_S"] = gaps[0] + 0.04; T["try_Sau"] = gaps[1] + 0.02
T["try_breath"] = T["ring_cut"] + 0.15
T["slow3"] = (T["cut_E1-03"] + 1.2, T["cut_E1-04"])
# E2, the days (90.00 to 99.00)
T["cut_E2-01"] = KC["E2-01"][0] + D; T["cut_E2-02"] = KC["E2-02"][0] + D; T["cut_E2-03"] = KC["E2-03"][0] + D
T["crow3"] = T["cut_E2-01"] + 0.9; T["cooker3"] = T["cut_E2-02"] + 0.6; T["birds_home"] = T["cut_E2-03"] + 0.2
T["clock_stop"] = T["cut_E2-03"] + 1.5
e = on("E1", T["cut_E2-03"] + 1.95)
# E3, the sweater (99.00 to 116.50), black 116.50 to 118.00
T["cut_E3-01"] = not_before("cut E3-01 (on 'beta')", KC["E3-01"][0] + D, e)
T["wool2"] = T["cut_E3-01"] + 0.15; T["bangles3"] = T["cut_E3-01"] + 0.35
T["cut_E3-02"] = T["cut_E3-01"] + 1.8
e = on("E2", T["cut_E3-02"] + 0.10)
T["pat3"] = e + 0.15; T["pat4"] = T["pat3"] + 0.70            # SLOW 4: the naap, after her line (konte had 2.9 s in)
T["slow4"] = (T["pat3"] - 0.4, T["pat4"] + 0.5)
T["cut_E3-03"] = not_before("cut E3-03", KC["E3-03"][0] + D, T["pat4"] + 1.0)
T["laugh2"] = T["cut_E3-03"] + 1.5
T["bell7"] = T["cut_E3-03"] + 6.6                 # ding; its dong at 7.1, half a second before her line
e = on("E3", T["cut_E3-03"] + 7.6)
T["black"] = T["cut_E3-03"] + 10.5
T["bell8"] = T["black"]
T["M_widest"] = T["pat3"]
END = round(T["black"] + 1.5, 3)
NOTES.append(f"the reel ends at {END:.2f} (v3 120.31; the wall is 126.00)")
print("timeline notes:"); [print("  " + n) for n in NOTES] if NOTES else print("  none: every voice fits the konte clock")


# ---------------------------------------------------------------- voice bus
voice = Bus()
VPK = max(20 * np.log10(np.abs(V[l]["x"]).max()) for l in V if V[l]["spk"] == "MUMMY")
def place(lid): return T[lid] - V[lid]["lead"]
for lid, v in V.items():
    x = v["x"]; t0 = place(lid)
    if lid == "H":
        voice.put(withroom(x, -19), 0.0)
    elif lid == "S1a":   # her young voice under the floor frame as a soft memory, opening fully on the dissolve
        loc = np.arange(len(x)) / SR + t0
        k = np.sin(np.clip((loc - (T["S1a"] - 0.1)) / (T["dissolve1"][1] + 0.2 - T["S1a"]), 0, 1) * np.pi / 2) ** 2
        mem = lp(x, 2400, 2) * db(-1.5) + wet(x, IR_FAR, -16)
        voice.put(mem * (1 - k) + x * k, t0); voice.put(wet(np.pad(x, (0, SR)), IR_HALL, -19) * np.pad(k, (0, SR), constant_values=1), t0)
    elif lid == "S1e":   # from the doorway, heard from the lane
        y = lp(x, 7000, 2) * db(-3); voice.put(withroom(y, -12, IR_OUT), t0, 0.15)
    elif v["spk"] == "BETA" and v["scene"] == "S2":   # his phone voice
        y = phone_band(x); y = y / rms(y) * rms(x) * db(-2.0)
        if lid == "S2d":   # his first words from the phone still low in her hand, then at her ear
            loc = np.arange(len(y)) / SR + t0
            k = np.sin(np.clip((loc - (T["cut_S2-06"] - 0.25)) / 0.35, 0, 1) * np.pi / 2) ** 2
            far = lp(y, 2600, 2) * db(-6); far_w = wet(np.pad(far, (0, SR)), IR_HALL, -12)[: len(y)]
            y = (far + far_w) * (1 - k) + y * k
        voice.put(y, t0, 0.05)
    elif lid == "S3a":   # the voice note from her phone's speaker: behind us on the table, then in her hands (S3-03)
        y = speaker_band(x); y = y / rms(y) * rms(x)
        loc = np.arange(len(y)) / SR + t0
        k = np.sin(np.clip((loc - (T["cut_S3-03"] - 0.1)) / 0.25, 0, 1) * np.pi / 2) ** 2
        y = y * db(-5.5) * (1 - k) + y * db(-2.5) * k
        voice.put(withroom(y, -15), t0, 0.0)
    elif lid == "S3b":   # to herself, soft and slow, close
        voice.put(withroom(x, -19), t0)
    elif lid == "F1":    # the courier, through the shut front door, far up the hall: a bigger stranger's voice (1.5 st down)
        y = shift_semi(x, -1.5)
        y = lp(hp(y, 160, 2), 1500, 4) * db(-9.5)
        voice.put(np.pad(y, (0, SR)) + wet(np.pad(y, (0, SR)), IR_FAR, -9), t0, 0.3)
    elif lid == "E3":    # far, as the picture widens: down, top softened, more of the hall
        y = lp(x, 6000, 2) * db(-1.5); voice.put(np.pad(y, (0, SR)) + wet(np.pad(y, (0, SR)), IR_HALL, -13), t0, 0.0)
    else:                # close, the hall's small wet
        voice.put(withroom(x, -19), t0)
# Scene 2: her soft happy laugh under "salary"
voice.put(withroom(s2laugh * db(-9), -19), T["s2laugh"])
# E1: her try at his name, close and small, a little of the hall (no moan: short pieces as recorded)
for w, key in (("(exhales)", "try_exhale"), ("S...", "try_S"), ("Sau...", "try_Sau")):
    y = tries[w] / tnorm * db(-20 - 1.5); voice.put(withroom(fade(y, 0.01, 0.05), -21), T[key] - speech_span(y)[0])
yb = tries["(exhales)"] / tnorm * db(-20 - 9); voice.put(withroom(fade(yb, 0.02, 0.1), -21), T["try_breath"])
# E3: her small wordless laugh at "his" answer, the zoom just starting (close, a little down)
voice.put(withroom(laugh2 * db(-1.5), -16), T["laugh2"] - speech_span(laugh2)[0])
speech = [(T[l], end_of(l)) for l in V]


# ---------------------------------------------------------------- scenes and the room bed (beds = "room" stem)
beds = Bus()
CUT = lambda t: [(t - 0.033, None), (t + 0.033, None)]   # marker only
def sect(points):
    """[(t, dB), ...] a level that changes on cuts with a 2-frame glide: give each step as (t, dB_before, dB_after)"""
    pts = []
    for p in points:
        if len(p) == 2: pts.append(p)
        else: t, a, b = p; pts += [(t - 0.033, a), (t + 0.033, b)]
    pts = sorted(pts); pts = [(0.0, pts[0][1])] + pts + [(END + 1, pts[-1][1])]
    return env(pts)
L_ALL = END + 1.0

# the hall's room tone: one continuous unlooped recording (the Hook's), its level per scene and time of day
room = chain([(HS + "fs-635732_612689.mp3", 31.0, 108.5), (HS + "fs-635732_612689.mp3", 2.0, 30.5),
              (HS + "fs-635732_612689.mp3", 40.0, 62.0)], 0.0)   # v3b: a third stretch (v3 ran out at 105 s)
room = notch(notch(hp(room, 130), 200), 300)
c = T
room_lv = sect([(0, -50), (c["dissolve1"][0], -50), (c["dissolve1"][1], -51), (c["cut_S1-07"], -51, -70),
                (c["cut_S1-08"], -70, -52), (c["cut_S2-01"], -52, -51), (c["cut_S3-A1"], -51, -50),
                (c["cut_S3-A3"], -50, -51), (c["cut_S3-B1"], -51, -51), (c["cut_S3-07"], -51, -51),
                (c["cut_E1-01"], -51, -52), (c["cut_E2-01"], -52, -51), (c["cut_E3-01"], -51, -51),
                (c["pat3"] - 0.5, -51), (c["pat3"] + 2.0, -54), (c["black"], -54, -90)])
beds.put_full(nz(room) * drift(N, 2.5, 1.7, 1), -0.05, room_lv)

c_d1 = T["dissolve1"][0]
# the ceiling fan: the full house only (Scene 1 inside, Scene 2 rung one). Off from rung two on: the house gets quieter
fan = chain([(HS + "fs-803447_15375955.mp3", 0.5, 30.5), (HS + "fs-803447_15375955.mp3", 2.0, 20.0)], c_d1 - 0.5)
fan = notch(hp(fan, 160), 200)
fan_lv = sect([(0, -90), (c["dissolve1"][0], -90), (c["dissolve1"][0] + 0.6, -72), (c["dissolve1"][1], -57), (c["cut_S1-07"], -57, -90),
               (c["cut_S1-08"], -90, -57), (c["dissolve3"][0], -57), (c["dissolve3"][1], -90)])
beds.put_full(nz(fan) * drift(N, 2.0, 1.3, 2), 0.15, fan_lv)

def outside(x, how):
    if how == "wall": return lp(hp(x, 250), 2600)
    if how == "open": return lp(hp(x, 180), 7500)
    if how == "far": return lp(hp(x, 300), 1800)
    return hp(x, 120)
# the evening lane through the window in the Hook (crickets, a city far off); night again from the floor to the call
crk_l = chain([(HS + "fs-451946_612689.mp3", 18.2, 28.0)], 0.0); crk_r = chain([(HS + "fs-451946_612689.mp3", 28.4, 38.4)], 0.0)   # 9.8 s: past the dissolve
CRK = sect([(0, -57), (3.10, -57), (3.20, -63), (c["dissolve1"][0], -63), (c["dissolve1"][0] + 1.2, -90)])
beds.put_full(nz(outside(crk_l + 0.0, "wall")), -0.4, CRK)
beds.put_full(nz(outside(crk_r + 0.0, "wall")), 0.6, CRK)
nt = chain([(HS + "fs-451946_612689.mp3", 40.0, 84.5)], c["cut_S3-A3"] - 0.5)
nt_w, nt_o = outside(nt, "wall"), outside(nt, "open")
beds.put_full(nz(nt_o), 0.5, sect([(0, -90), (c["cut_S3-A3"], -90, -54), (c["latch1"] - 0.05, -54), (c["latch1"] + 0.1, -90)]))
beds.put_full(nz(nt_w), 0.5, sect([(0, -90), (c["cut_S3-A3"], -90, -90), (c["latch1"], -90), (c["latch1"] + 0.1, -56),
                                            (c["cut_S3-B1"], -56, -90), (c["thud2"] + 2.5, -90), (c["cut_E1-01"], -58),
                                            (c["cut_E2-01"], -58, -90)]))

# Scene 1: birds through the window (inside), in the lane; the lane waking; the taxi
bl = chain([(S1S + "fs-690626_15050538.mp3", 12.0, 64.0)], c["dissolve1"][0] - 0.3)
br = chain([(S1S + "fs-690626_15050538.mp3", 0.5, 12.0), (S1S + "fs-690626_15050538.mp3", 40.0, 64.0)], c["dissolve1"][0] - 0.3)
for x, pan in ((bl, 0.55), (br, 0.85)):
    beds.put_full(nz(outside(x, "wall")) * 0.8, pan, sect([(0, -90), (c["dissolve1"][0] - 0.2, -90), (c["dissolve1"][0] + 0.5, -64), (c["dissolve1"][1], -50),
                  (c["cut_S1-07"], -50, -90), (c["cut_S1-08"], -90, -49), (c["door_shut"], -49), (c["door_shut"] + 0.15, -56),
                  (c["dissolve2"][0], -56), (c["dissolve2"][1], -90)]))
    beds.put_full(nz(outside(x, "out")) * 0.8, pan, sect([(0, -90), (c["cut_S1-07"], -90, -46), (c["cut_S1-08"], -46, -90)]))
lane1 = chain([(S1S + "fs-612272_13578264.mp3", 5.0, 56.0)], c["dissolve1"][0] - 0.3)
beds.put_full(nz(lp(hp(lane1, 150), 900)), 0.35,
              sect([(0, -90), (c["dissolve1"][0], -90), (c["dissolve1"][0] + 0.6, -76), (c["dissolve1"][1], -60), (c["cut_S1-07"], -60, -90),
                    (c["cut_S1-08"], -90, -58), (c["door_shut"], -58), (c["door_shut"] + 0.15, -64), (c["dissolve2"][1], -90)]))
beds.put_full(nz(lp(hp(lane1, 100), 4500)), 0.35, sect([(0, -90), (c["cut_S1-07"], -90, -52), (c["cut_S1-08"], -52, -90)]))
t_i0, t_i1 = c["horn"] - 1.6, c["pull"] + 0.25
idle = at(load(S1S + "fs-577503_97550.mp3", 0.5, t_i1 - t_i0 + 1.0), t_i0)
ig = env([(0, -80), (t_i0, -80), (t_i0 + 1.2, 0), (t_i1 - 0.1, 0), (t_i1 + 0.35, -80), (END + 1, -80)])
beds.put_full(nz(lp(hp(idle, 60), 500)), 0.6, ig * sect([(0, -61), (c["cut_S1-07"], -61, -49)]))
beds.put_full(nz(lp(hp(idle, 40), 5000)), 0.6, ig * sect([(0, -90), (c["cut_S1-07"], -90, -49)]))

# Scene 2: midday birds (rung one), the lane (rung one, rung two); door open in S2-04 and S2-09
bd2 = chain([(S2S + "fs-752071_71257.mp3", 14.5, 38.0)], c["cut_S2-01"] - 0.5)
w1 = (c["door_open1"] + 0.15, c["cut_S2-05"]); w2 = (c["door_open2"] + 0.15, c["cut_S3-A1"])
def doorsect(a_in, a_open, a_after=None):   # rung one inside / S2-04 door open / rung two inside / S2-09 open, glides
    a_after = a_in if a_after is None else a_after
    return [(w1[0] - 0.2, a_in), (w1[0] + 0.45, a_open), (w1[1], a_open)]
beds.put_full(nz(outside(bd2, "wall")), 0.7, sect([(0, -90), (c["dissolve2"][0], -90), (c["dissolve2"][1], -56),
              (w1[0] - 0.2, -56), (w1[0] + 0.45, -90), (c["dissolve3"][0], -90)]))
beds.put_full(nz(outside(bd2, "open")), 0.7, sect([(0, -90), (w1[0] - 0.2, -90), (w1[0] + 0.45, -51),
              (c["dissolve3"][0], -51), (c["dissolve3"][1], -90)]))
lane2a = chain([(S1S + "fs-612272_13578264.mp3", 44.0, 56.5), (S2S + "fs-509181_4290180.mp3", 18.0, 24.0)], c["cut_S2-01"] - 0.1)
lane2b = chain([(S2S + "fs-509181_4290180.mp3", 24.0, 36.6), (S2S + "fs-450702_612689.mp3", 30.0, 43.6)], c["cut_S2-05"] - 0.5)
kk = np.clip((tt - c["dissolve3"][0]) / 0.8, 0, 1); lane2 = lane2a * (1 - kk) + lane2b * kk
beds.put_full(nz(lp(hp(lane2, 150), 900)), 0.35, sect([(0, -90), (c["dissolve2"][0], -90), (c["dissolve2"][1], -60),
              (c["dissolve3"][1], -63), (w2[0] - 0.2, -63), (w2[0] + 0.45, -90), (c["cut_S3-A1"], -90)]))
beds.put_full(nz(lp(hp(lane2, 120), 3000)), 0.35, sect([(0, -90), (w1[0] - 0.2, -90), (w1[0] + 0.45, -53),
              (c["dissolve3"][0], -53), (c["dissolve3"][1], -90), (w2[0] - 0.2, -90), (w2[0] + 0.45, -56), (c["cut_S3-A1"], -56, -90)]))

# Scene 3a and 3b: the lane thin at dusk; the lane by day in 3b, fading into evening; E2's mornings
lane3 = chain([(S2S + "fs-509181_4290180.mp3", 0.5, 18.0), (S2S + "fs-450702_612689.mp3", 0.5, 12.0),
               (S1S + "fs-612272_13578264.mp3", 20.0, 44.0)], c["cut_S3-A1"] - 0.2)
beds.put_full(nz(outside(lane3, "far")), 0.4, sect([(0, -90), (c["cut_S3-A1"], -90, -64), (c["cut_S3-A3"], -64, -90),
              (c["cut_S3-B1"], -90, -61), (c["cut_S3-05"], -61), (c["cut_S3-06"], -67), (c["thud2"], -67, -90)]))
lane4 = chain([(S1S + "fs-612272_13578264.mp3", 0.5, 20.0)], c["cut_E2-01"] - 0.5)
beds.put_full(nz(outside(lane4, "far")), 0.4, sect([(0, -90), (c["cut_E2-01"], -90), (c["cut_E2-01"] + 1.0, -64),
              (c["cut_E2-02"], -64), (c["cut_E2-03"], -66), (c["cut_E2-03"] + 1.0, -90)]))
# E2-03 dusk: birds going home, far, through the window; they stay faint under the end
bh = chain([(S1S + "fs-690626_15050538.mp3", 30.0, 64.0)], c["cut_E2-03"] - 0.6)
beds.put_full(nz(outside(bh, "wall")), 0.7, sect([(0, -90), (c["cut_E2-03"] - 0.5, -90), (c["cut_E2-03"] + 1.0, -58),
              (c["cut_E3-01"], -60), (c["pat3"], -62), (c["pat3"] + 2.0, -66), (c["black"], -66, -90)]))

# beds thin while people talk and swell back in the gaps (3 dB, slow 0.4 s rides)
spm = np.zeros(N)
for l in V: spm[max(0, ix(T[l] - 0.15)):ix(end_of(l) + 0.1)] = 1
spm = np.convolve(spm, np.ones(int(0.4 * SR)) / int(0.4 * SR), "same")
beds.gain(db(-spm * 3))

# the clock: from Scene 3a to the dusk of the days, where it stops (the tick simply does not come)
CLK = VS + "fs-434841_1738686.mp3"
clk = load(CLK, 2.0, c["clock_stop"] - c["clock_on"] + 2.0)
fr_ = int(0.004 * SR); e_ = np.sqrt(np.convolve(clk ** 2, np.ones(fr_) / fr_, "same")); thr = np.percentile(e_, 99.5) * 0.25
ons = []; last = -10 ** 9
for i in np.flatnonzero(e_ > thr):
    if i - last > int(0.25 * SR): ons.append(i)
    last = i
stop_i = int((c["clock_stop"] - c["clock_on"]) * SR)
last_tick = max(o for o in ons if o < stop_i - int(0.35 * SR))
cut_i = last_tick + int(0.22 * SR)                        # after the last tick has rung out
T["clock_last_tick"] = round(c["clock_on"] + last_tick / SR, 3)
clk = clk[:cut_i]; clk[-int(0.03 * SR):] *= np.cos(np.linspace(0, np.pi / 2, int(0.03 * SR))) ** 2
clk = hp(clk, 300, 2)
clk_lv = sect([(0, -90), (c["clock_on"], -90, -47), (c["cut_S3-A3"], -47, -52), (c["cut_S3-B1"], -52, -52),
               (c["cut_S3-05"], -52, -48), (c["thud2"], -48, -50), (c["cut_E1-01"], -50, -52), (c["cut_E1-04"], -52, -48),
               (c["cut_E2-01"], -48, -47), (END, -47)])
CLOCK_PAN = -0.45
xc = at(clk, c["clock_on"]) / rms(clk); xc = xc + wet(xc, IR_HALL, -14)
beds.put_full(xc, CLOCK_PAN, clk_lv)


# ---------------------------------------------------------------- foley and story sounds (fx = "sfx" stem)
fx = Bus()
def hit(x, t, pk, pan=0.0, roomg=-20, fi=0.003, fo=0.04, ir=IR_HALL, bus=None):
    b = bus or fx; x = fade(peak_to(x, VPK + pk), fi, fo); b.put(x, t, pan)
    if roomg is not None: b.put(wet(np.pad(x, (0, SR)), ir, roomg), t, pan)
def placed(x, t, lvl, pan=0.0, roomg=None, ir=IR_HALL, fi=0.02, fo=0.2):   # a quiet texture at an RMS level
    x = fade(rms_to(x, -20 + lvl), fi, fo); fx.put(x, t, pan)
    if roomg is not None: fx.put(wet(np.pad(x, (0, SR)), ir, roomg), t, pan)

# THE BELL (one bell for the whole reel), retuned 2.5 semitones down to E and G# (the bansuri's Sa and Ga), timing kept
BELL = VS + "bell-709948-E.wav"
bell = hp(load(BELL, 0.88, 1.72), 150)
def ring_bell(t_ding, pk, pan=0.35, roomg=-16, duck_at=None, cut_at=None, far=False, duck_db=-20):
    b = bell.copy()
    if duck_at is not None:   # ducked under a voice from duck_at
        a_ = int((duck_at - (t_ding - 0.02)) * SR)
        if 0 < a_ < len(b): b[a_:] *= np.interp(np.arange(len(b) - a_), [0, int(0.06 * SR), len(b) - a_], [1, db(duck_db), db(duck_db - 4)])
    if cut_at is not None:
        a_ = int((cut_at - (t_ding - 0.02)) * SR)
        if 0 < a_ < len(b): b = fade(b[:a_], 0.0, 0.012)
    if far:
        b = lp(b, 3200, 2)
    hit(b, t_ding - 0.02, pk, pan, roomg, 0.002, 0.25)
ring_bell(c["bell1"] + 0.006, -1.0, duck_at=c["H"] - 0.035, duck_db=-27)   # its dong strikes, then gets out of her name's way          # BELL 1, frame 0, hard front edge
ring_bell(c["bell3"], -4.0, duck_at=c["S2b"] - 0.10)
ring_bell(c["bell4"], -4.0)
ring_bell(c["bell5"], -6.0, pan=0.3, roomg=-14)                     # S3a: the same bell, she lets it ring
ring_bell(c["bell6"], -4.0, cut_at=c["thud2"])                      # S3b: BELL 1 again, its second tone cut by the thud
ring_bell(c["bell7"], -9.0, pan=0.2, roomg=-12, far=True, duck_at=c["E3"] - 0.10)   # E3: far up the hall behind her
# BELL 2 (Hook and floor): the same bell, far away, as she hears it from the floor (the world's muffle does the rest)
for tb in (c["bell2"], c["bell2b"]):
    b2 = lp(bell, 1600, 2); t2 = np.arange(len(b2)) / SR
    b2 = b2 * np.where(t2 < 0.70, 1.0, db(-38 * (t2 - 0.70) / 0.8)); hit(b2, tb, -8, 0.3, -6, 0.01, 0.3, IR_FAR)

# --- Hook (option A) ---
ch = load(HS + "fs-232932_4211564.mp3", 0.27, 0.85); hit(bp(ch, 250, 7000), c["chair_h"], -18, 0.1, -18, 0.02, 0.2)  # scraped back hard
st = load(HS + "fs-272084_4181170.mp3", 7.22, 0.22); st2 = load(HS + "fs-272084_4181170.mp3", 7.58, 0.22)
def shift(x, s): r = 2 ** (s / 12); return np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x)
hit(shift(st, -0.6), c["step1"] - 0.03, -12.5, 0.25, -17, 0.002, 0.08)
hit(shift(st2, 0.5), c["step2"] - 0.03, -11, 0.3, -17, 0.002, 0.08)
# her toes into his parcel: a dull hollow cardboard thump (breaks her word) and a short scrape as the box skids
bx = load(S2S + "fs-215475_9083.mp3", 0.75, 0.50); bxt = lp(bx, 2600) + 0.25 * np.tanh(3 * bx / (np.abs(bx).max() + 1e-9)) * np.abs(bx).max()
hit(bxt, c["box_trip"] - 0.008, -5, 0.15, -16, 0.001, 0.2)
sc_ = load(S2S + "fs-425775_7179420.mp3", 2.00, 0.30); hit(bp(sc_, 200, 8000), c["box_trip"] + 0.03, -15, 0.2, -20, 0.01, 0.12)
# her forehead on the plaster: one dull, short, felt knock (Wall Hit 3, top off, no ring; a little low body under it)
kn = load(VS + "fs-413289_8096222.mp3", 0.0, 0.30); kn = lp(kn, 2200, 4)
kb = lp(load(VS + "fs-457741_4574070.mp3", 0.28, 0.30), 180, 4)
k0 = int(np.argmax(np.abs(kn) > 0.3 * np.abs(kn).max())); k1 = int(np.argmax(np.abs(kb) > 0.3 * np.abs(kb).max()))
kn = kn[max(0, k0 - 48):]; kb = kb[max(0, k1 - 48):]; m_ = min(len(kn), len(kb))
knock = kn[:m_] / (np.abs(kn).max() + 1e-9) + 0.45 * kb[:m_] / (np.abs(kb).max() + 1e-9)
knock = knock * np.interp(np.arange(m_) / SR, [0, 0.06, 0.20, 0.30], [1, 0.8, 0.15, 0])
knock = knock + 0.2 * np.tanh(3 * knock / (np.abs(knock).max() + 1e-9)) * np.abs(knock).max()   # a phone hears it
hit(knock, c["knock"] - 0.001, -2.5, 0.12, -18, 0.0005, 0.06)
# a small breath out, no cry (her own exhale from the floor take, small)
fx.put(withroom(fade(tries["(exhales)"] / tnorm * db(-20 - 14), 0.01, 0.1), -22), c["breath_h"])
gl = load(HS + "fs-718600_13244981.mp3", 0.0, 0.16); hit(gl, c["glasses"] - 0.01, -10, 0.05, -18, 0.0005, 0.05)  # a light click
th = load(HS + "fs-181177_2417094.mp3", 1.14, 0.40); th = lp(th, 3500, 2)
th = th + 0.25 * np.tanh(4 * th / (np.abs(th).max() + 1e-9)) * np.abs(th).max()
hit(th, c["body"] - 0.02, -8, 0.15, -15, 0.003, 0.18)                # her body settles on the tiles (dull, soft)
hit(th, c["thud2"] - 0.02, -6, 0.15, -15, 0.003, 0.18)               # the floor: hard in on the Hook's own thud

# --- Scene 1 ---
ck = load(S1S + "fs-536520_8268006.mp3", 23.3, 4.2); ck = lp(hp(ck, 1200), 7200, 2)
ck = rms_to(ck, -20 - 33) * np.interp(np.arange(len(ck)) / SR, [0, 0.9, 2.6, 4.2], [0, 1, 0.8, 0])
fx.put(wet(np.pad(ck, (0, SR)), IR_FAR, -8) + np.pad(ck, (0, SR)) * 0.6, c["dissolve1"][0] + 0.5, 0.7)
pt = load(S1S + "fs-513428_3953729.mp3", 0.13, 0.22); pt2 = load(S1S + "fs-513428_3953729.mp3", 0.48, 0.22)
hit(lp(pt, 5000), c["pat1"] - 0.03, -21, 0.1, -20, 0.002, 0.08); hit(lp(pt2, 5000), c["pat2"] - 0.03, -20, 0.1, -20, 0.002, 0.08)
fo = load(S1S + "fs-481075_6652872.mp3", 1.70, 0.85); hit(bp(fo, 200, 9000), c["fold"], -22, 0.15, -20, 0.05, 0.2)
li = load(S1S + "fs-481075_6652872.mp3", 9.80, 0.75); hit(bp(li, 200, 9000), c["lift"], -21, -0.1, -20, 0.03, 0.2)
cr = load(S1S + "fs-590171_8198141.mp3", 0.25, 0.55); hit(bp(cr, 180, 7000), c["chair_s1"], -19, -0.35, -18, 0.02, 0.15)
hn = load(S1S + "fs-254678_1835926.mp3", 0.95, 0.55); hit(lp(hp(hn, 300), 3200), c["horn"] - 0.05, -17, 0.7, -14, 0.005, 0.06)
wh = load(S1S + "fs-468517_5547533.mp3", 8.0, c["wheels"][1] - c["wheels"][0])
wh = hp(wh, 120) * np.interp(np.arange(len(wh)) / SR, [0, 1.5, 2.5, 2.8], [db(-8), 1, 1, 0])
hit(hp(wh, 250), c["wheels"][0], -24, 0.25, -14, 0.25, 0.3, IR_OUT)
cd = load(S1S + "fs-778421_8927049.mp3", 0.0, 0.42); hit(lp(cd, 6000), c["car_door"] - 0.01, -10, 0.8, -12, 0.002, 0.12, IR_OUT)
pa = load(S1S + "fs-175836_2507638.mp3", 8.2, 6.0)
pa = lp(hp(pa, 45), 6000) * np.interp(np.arange(len(pa)) / SR, [0, 0.25, 1.2, 3.0, 6.0], [db(-6), 1, db(-4), db(-16), db(-40)])
pa_l = fade(peak_to(pa, VPK - 13), 0.25, 0.8)
pan_t = np.clip(np.arange(len(pa_l)) / SR / 3.0, 0, 1)
k_in = np.clip((np.arange(len(pa_l)) / SR + c["pull"] - (c["cut_S1-08"] - 0.02)) / 0.04, 0, 1)
shut_k = np.clip(1 - (np.arange(len(pa_l)) / SR + c["pull"] - c["door_shut"]) / 0.12, 0, 1)
pa_mix = (pa_l * (1 - k_in) + lp(pa_l, 1400, 2) * db(-8) * k_in) * shut_k
a_ = (0.55 + 0.4 * pan_t + 1) * np.pi / 4; i0 = ix(c["pull"]); n_ = min(len(pa_mix), N - i0)
fx.L[i0:i0 + n_] += (pa_mix * np.cos(a_))[:n_]; fx.R[i0:i0 + n_] += (pa_mix * np.sin(a_))[:n_]
fx.put(wet(np.pad(pa_mix, (0, SR)), IR_OUT, -14), c["pull"], 0.8)
cw = lp(hp(load(S1S + "fs-249567_2474372.mp3", 1.0, 0.65), 400), 4500); placed(cw, c["crow1"], -31, -0.6, -8, IR_OUT, 0.01, 0.15)
ds = hp(load(S1S + "fs-237405_1502374.mp3", 0.0, 1.2), 60)
ds = ds + 0.15 * np.tanh(3 * ds / (np.abs(ds).max() + 1e-9)) * np.abs(ds).max()
hit(ds, c["door_shut"] - 0.01, -9, 0.45, -15, 0.002, 0.3)

# --- Scene 2 ---
cw = lp(hp(load(S1S + "fs-249567_2474372.mp3", 6.05, 1.3), 400), 4500); placed(cw, c["cut_S2-01"] + 0.4, -33, 0.75, -8, IR_OUT, 0.02, 0.3)
pl = load(S2S + "fs-275584_3191786.mp3", 0.30, 1.40); hit(hp(pl, 200), c["plate1"] - 1.15, -21, 0.05, -20, 0.08, 0.15)
ch2 = load(HS + "fs-232932_4211564.mp3", 0.45, 0.70); hit(lp(ch2, 6000), c["chair_s2"], -21, 0.1, -18, 0.03, 0.2)
do = load(S1S + "fs-237403_1502374.mp3", 0.40, 0.75); hit(hp(do, 90), c["door_open1"], -15, 0.3, -18, 0.03, 0.2)
scx = load(S2S + "fs-450702_612689.mp3", 12.5, 5.0)
scx = lp(hp(scx, 120), 5000) * np.interp(np.arange(len(scx)) / SR, [0, 1.2, 3.2, 5.0], [0, 1, 0.7, 0])
placed(scx, c["scooter1"], -31, 0.5, -10, IR_OUT, 0.01, 0.2)
hb = load(S2S + "fs-425775_7179420.mp3", 2.00, 0.60); hit(bp(hb, 150, 9000), c["box_take"], -23, 0.2, -20, 0.03, 0.15)
hg = load(S2S + "fs-425775_7179420.mp3", 11.00, 0.80); hit(bp(hg, 150, 9000), c["hug"], -24, 0.2, -20, 0.05, 0.25)
bl_ = load(S2S + "fs-425775_7179420.mp3", 5.00, 0.80); hit(bp(bl_, 150, 9000), c["box_lift"], -25, 0.25, -20, 0.05, 0.25)
bxs = load(S2S + "fs-215475_9083.mp3", 0.75, 0.60); hit(lp(bxs, 3000), c["box_set"] - 0.05, -17, 0.3, -18, 0.003, 0.25)
ck2 = load(S1S + "fs-536520_8268006.mp3", 1.30, 2.30); ck2 = lp(hp(ck2, 1200), 7200, 2)
ck2 = rms_to(ck2, -20 - 35) * np.interp(np.arange(len(ck2)) / SR, [0, 0.4, 1.6, 2.3], [0, 1, 0.8, 0])
fx.put(wet(np.pad(ck2, (0, SR)), IR_FAR, -8) + np.pad(ck2, (0, SR)) * 0.6, c["cooker2"], 0.7)

def marimba(freq, dur=0.45):
    t = np.arange(int(dur * SR)) / SR
    y = np.sin(2 * np.pi * freq * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * freq * 3.93 * t) * np.exp(-t * 30) \
        + 0.12 * np.sin(2 * np.pi * freq * 9.2 * t) * np.exp(-t * 60)
    return fade(y, 0.002, 0.05)
ring = np.zeros(int(1.3 * SR))          # her ringtone (Scene 2's own, synthesized): A5 C6 E6 C6, in the raga
for i, f in enumerate([880.0, 1046.5, 1318.5, 1046.5]):
    n = marimba(f); s = int(i * 0.15 * SR); ring[s:s + len(n)] += n
ring1 = lp(hp(ring[: int(0.75 * SR)], 600, 2), 6500, 2)          # one ring
BZ = load(S2S + "fs-369839_1480854.mp3", 0.38, 1.10)
ring2 = np.concatenate([ring1, ring1]); cut_ans = int((c["answer"] - c["ring1"]) * SR)
hit(fade(ring2[:cut_ans], 0.002, 0.03), c["ring1"], -16, -0.05, -16, 0.002, 0.03)
hit(fade(hp(BZ, 90)[:cut_ans], 0.01, 0.03), c["ring1"] - 0.02, -24, -0.05, -20, 0.01, 0.03)
cg = load(S2S + "fs-151213_140737.mp3", 0.06, 0.42); hit(lp(cg, 6000), c["cough"], -23, -0.05, -16, 0.005, 0.08)
thm = load(S2S + "fs-552615_9961300.mp3", 0.33, 0.40); hit(lp(thm, 6000), c["therm"] - 0.06, -26, 0.15, -22, 0.002, 0.1)
pip = fade(np.sin(2 * np.pi * 480 * np.arange(int(0.11 * SR)) / SR), 0.006, 0.02)
hit(phone_band(np.concatenate([pip, np.zeros(int(0.13 * SR)), pip])), c["call_drop"], -22, 0.05, None)
cw2 = lp(hp(load(S1S + "fs-249567_2474372.mp3", 9.35, 1.10), 400), 4000); placed(cw2, c["crow2"], -36, 0.7, -10, IR_FAR, 0.02, 0.3)
do2 = load(S1S + "fs-237403_1502374.mp3", 0.06, 1.05, "asetrate=48000*0.97,aresample=48000")
hit(hp(do2, 90), c["door_open2"] - 0.05, -15, 0.3, -18, 0.004, 0.25)
dg = lp(hp(load(S2S + "fs-737196_5287430.mp3", 1.45, 0.95), 300), 4500); placed(dg, c["dog"], -34, 0.6, -6, IR_OUT, 0.01, 0.2)
# the phone line: open through rung one and from her answer to the drop; the office behind him under his rung-two lines
hiss = rms_to(bp(np.random.default_rng(31).normal(0, 1, N), 400, 3000, 2), -20 - 50)
open1 = env([(0, -80), (c["S2a"] - 0.1, -80), (c["S2a"], 0), (c["cut_S2-04"] + 1.6, 0), (c["cut_S2-04"] + 1.9, -80), (END + 1, -80)])
open2 = env([(0, -80), (c["answer"], -80), (c["answer"] + 0.05, 0), (c["call_drop"] - 0.01, 0), (c["call_drop"] + 0.01, -80), (END + 1, -80)])
fx.put_full(hiss, 0.05, open1 + open2)
ty = at(load(S2S + "fs-684760_13091475.mp3", 6.0, c["call_drop"] - c["answer"] + 0.5), c["answer"])
ty = phone_band(lp(ty, 6000, 2)); tyr = rms(ty[ix(c["answer"]):ix(c["call_drop"])])
his = np.zeros(N)
for l in ("S2d", "S2f"): his[max(0, ix(T[l] - 0.3)):ix(end_of(l) + 0.15)] = 1
his = np.convolve(his, np.ones(int(0.2 * SR)) / int(0.2 * SR), "same")
far_k = env([(0, -6), (c["cut_S2-06"] - 0.25, -6), (c["cut_S2-06"] + 0.1, 0), (END + 1, 0)])
fx.put_full(ty / tyr * db(-20 - 28) * drift(N, 2.0, 1.1, 15), 0.05, open2 * far_k * his)

# --- Scene 3a: a steel plate, the bell she lets ring, a box outside, a scooter, her foot drags the box in ---
pf = load(S2S + "fs-275584_3191786.mp3", 1.40, 0.35); hit(hp(pf, 600), c["plate_fingers"] - 0.05, -27, -0.15, -18, 0.01, 0.12)
bo = load(S2S + "fs-215475_9083.mp3", 0.75, 0.60); hit(lp(bo, 1800), c["box_out"] - 0.05, -24, 0.35, -8, 0.003, 0.25, IR_FAR)
sc2 = load(S2S + "fs-450702_612689.mp3", 21.0, 4.0)
sc2 = lp(hp(sc2, 120), 2500) * np.interp(np.arange(len(sc2)) / SR, [0, 0.4, 1.4, 3.6, 4.0], [0, 1, 0.6, 0.08, 0])
placed(sc2, c["scooter2"], -34, 0.55, -8, IR_FAR, 0.05, 0.4)
sp_ = load(S2S + "fs-425775_7179420.mp3", 13.5, c["scrape"][1] - c["scrape"][0])
sp_ = bp(sp_, 150, 7000) * np.interp(np.arange(len(sp_)) / SR, [0, 0.2, 0.7, 0.9], [0.5, 1, 0.8, 0.3])
hit(sp_, c["scrape"][0], -17, 0.4, -16, 0.05, 0.08)
lt = hp(load(S1S + "fs-237405_1502374.mp3", 0.0, 1.2), 60); hit(lt * 0.9, c["latch1"] - 0.01, -12, 0.45, -15, 0.002, 0.3)

# --- Scene 3b: her phone's chime, the phone set down, the comb, bangles, the dust off the wool, his plate ---
chime = np.zeros(int(0.9 * SR))
for i, f in enumerate([830.6, 1318.5]):            # G#5 then E6: an original two-note chime, in the raga
    n = marimba(f, 0.6); s = int(i * 0.16 * SR); chime[s:s + len(n)] += n * (0.8 if i == 0 else 1.0)
hit(lp(hp(chime, 500, 2), 6000, 2), c["chime"], -20, -0.1, -14, 0.002, 0.1)
pd = load(S2S + "fs-552615_9961300.mp3", 0.33, 0.40); hit(lp(pd, 5000), c["phone_down"] - 0.05, -25, 0.05, -20, 0.002, 0.1)
cb = load(VS + "fs-378627_7020146.mp3", 1.0, 0.75); hit(bp(cb, 600, 9000), c["comb"], -24, 0.1, -20, 0.05, 0.2)
bg = load(S1S + "fs-646777_11830391.mp3", 0.0, 0.7); hit(hp(bg, 1500), c["comb"] + 0.05, -26, 0.1, -22, 0.002, 0.2)
wl = load(S1S + "fs-481075_6652872.mp3", 18.20, 0.70); hit(bp(wl, 200, 8000), c["wool1"], -24, -0.2, -20, 0.05, 0.2)
bg2 = load(S1S + "fs-175435_3263046.mp3", 3.85, 0.55); hit(hp(bg2, 1500), c["wool1"] + 0.15, -27, -0.2, -22, 0.002, 0.2)
hit(hp(pl, 200), c["plate2"] - 1.15, -21, -0.15, -20, 0.08, 0.15)

# --- the floor: a box set down outside the door, a scooter starting and fading down the lane ---
bo2 = load(S2S + "fs-215475_9083.mp3", 1.60, 0.60); hit(lp(bo2, 1800), c["box_out2"] - 0.05, -18, 0.35, -8, 0.003, 0.25, IR_FAR)
sc3 = load(S2S + "fs-450702_612689.mp3", 33.0, 4.5)
sc3 = lp(hp(sc3, 100), 3000) * np.interp(np.arange(len(sc3)) / SR, [0, 0.3, 1.2, 4.0, 4.5], [0, 1, 0.7, 0.05, 0])
placed(sc3, c["scooter3"], -28, 0.5, -8, IR_FAR, 0.05, 0.4)

# --- E1, the call: the ringtone far behind us / close on the table / far again; cut in the middle of a ring ---
# each ring is heard from where the camera is: close on the table in E1-02, far behind us otherwise (switches on the cut)
close_m = lin([(0, 0), (c["cut_E1-02"] - 0.033, 0), (c["cut_E1-02"] + 0.033, 1), (c["cut_E1-03"] - 0.033, 1), (c["cut_E1-03"] + 0.033, 0), (END + 1, 0)])
rc, rf = Bus(), Bus()
for k, tr in enumerate(c["rings"]):
    r = ring1.copy(); bzr = hp(BZ[: len(r)], 90)
    if tr + len(r) / SR > c["ring_cut"]:
        r = fade(r[: int((c["ring_cut"] - tr) * SR)], 0.002, 0.004); bzr = bzr[: len(r)]
    hit(r, tr, -12, -0.05, -18, 0.002, 0.03, bus=rc); hit(fade(bzr, 0.005, 0.01), tr - 0.01, -15, -0.05, -20, 0.005, 0.01, bus=rc)
    hit(lp(r, 3500, 2), tr, -25, -0.1, -8, 0.002, 0.03, IR_HALL, bus=rf)          # far: down, softer, more room
    hit(fade(lp(bzr, 1500, 2), 0.005, 0.01), tr - 0.01, -32, -0.1, -10, 0.005, 0.01, bus=rf)
fx.L += rc.L * close_m + rf.L * (1 - close_m); fx.R += rc.R * close_m + rf.R * (1 - close_m)

# --- E2, the days ---
cw3 = lp(hp(load(S1S + "fs-249567_2474372.mp3", 14.0, 1.2), 400), 3500); placed(cw3, c["crow3"], -37, 0.7, -8, IR_FAR, 0.02, 0.3)
ck3 = load(S1S + "fs-536520_8268006.mp3", 9.0, 2.6); ck3 = lp(hp(ck3, 1200), 6000, 2)
ck3 = rms_to(ck3, -20 - 38) * np.interp(np.arange(len(ck3)) / SR, [0, 0.5, 1.8, 2.6], [0, 1, 0.8, 0])
fx.put(wet(np.pad(ck3, (0, SR)), IR_FAR, -8) + np.pad(ck3, (0, SR)) * 0.5, c["cooker3"], 0.7)

# --- E3, the sweater: her palm down the flat sleeve, bangles, the two pats on the knit shoulders (slow, soft) ---
wl2 = load(S1S + "fs-481075_6652872.mp3", 24.0, 0.90); hit(bp(wl2, 200, 7000), c["wool2"], -24, -0.25, -20, 0.08, 0.3)
bg3 = load(S1S + "fs-175435_3263046.mp3", 3.85, 0.55); hit(hp(bg3, 1500), c["bangles3"], -26, -0.25, -22, 0.002, 0.2)
p3 = lp(load(S1S + "fs-513428_3953729.mp3", 0.13, 0.30), 2500); p4 = lp(load(S1S + "fs-513428_3953729.mp3", 0.48, 0.30), 2500)
hit(p3, c["pat3"] - 0.03, -24, -0.1, -18, 0.01, 0.15); hit(p4, c["pat4"] - 0.03, -24, -0.1, -18, 0.01, 0.15)

# ---------------------------------------------------------------- the subjective layer (in the sfx stem): the ring in her ears
subj = Bus()
tn = shift(load(HS + "fs-455304_6229882.mp3", 1.0, 9.0), 24)
seg = tn[: int(5.5 * SR)]; e3 = np.interp(np.arange(len(seg)) / SR, [0, 0.35, 1.8, 4.9, 5.5], [0, 1, 0.55, 0.2, 0])   # the floor (as v3)
subj.put(fade(rms_to(seg, -20 - 33) * e3, 0.01, 0.2), c["thud2"] + 0.05, 0.0)
# the Hook (v3b): the same ring, pitch-shifted with rubberband so it lasts (the resampled one is only 2.25 s long)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.0", "-t", "9.0", "-i", HS + "fs-455304_6229882.mp3", "-ac", "1", "-ar", str(SR), "_tn_in.wav"])
subprocess.run(["rubberband", "-3", "-q", "-p", "24", "_tn_in.wav", "_tn_out.wav"], check=True, capture_output=True)
tnh = load("_tn_out.wav"); os.remove("_tn_in.wav"); os.remove("_tn_out.wav")
ln = c["dissolve1"][1] - c["body"] + 0.2; hold = c["dissolve1"][0] - c["body"]
seg = tnh[: int(ln * SR)]; e3 = np.interp(np.arange(len(seg)) / SR, [0, 0.35, 1.8, hold, ln], [0, 1, 0.55, 0.32, 0])
subj.put(fade(rms_to(seg, -20 - 33) * e3, 0.01, 0.3), c["body"], 0.0)
# one slow breath out, inside her (not muffled), late in the stillness
br_ = lp(tries["(exhales)"] / tnorm * db(-20 - 12), 5000, 2)
subj.put(withroom(fade(br_, 0.06, 0.15), -24), c["breath_slow"])


# ---------------------------------------------------------------- the stunned world: muffle on the room and the foley
def muffle_env():
    """a = full muffle (stunned, as through water), b = light muffle (slow motion; far and a little dull)"""
    a = lin([(0, 0), (c["body"] + 0.005, 0), (c["body"] + 0.035, 1), (c["dissolve1"][0], 1), (c["dissolve1"][1], 0),
             (c["thud2"] + 0.01, 0), (c["thud2"] + 0.04, 1), (c["cut_E1-01"] - 0.033, 1), (c["cut_E1-01"] + 0.033, 0), (END + 1, 0)])
    b = lin([(0, 0), (c["slow2"][0] - 0.033, 0), (c["slow2"][0] + 0.033, 1), (c["slow2"][1] - 0.033, 1), (c["slow2"][1] + 0.033, 0),
             (c["cut_E1-01"] - 0.033, 0), (c["cut_E1-01"] + 0.033, 1), (c["cut_E1-02"] - 0.033, 1), (c["cut_E1-02"] + 0.033, 0),
             (c["cut_E1-03"] - 0.033, 0), (c["cut_E1-03"] + 0.033, 0.7), (c["cut_E1-04"] - 0.033, 0.7), (c["cut_E1-04"] + 0.033, 0),
             (END + 1, 0)])
    return a[:, None], b[:, None]
MA, MB = muffle_env()
def muffled(bus):
    x = bus.arr()
    full_ = np.stack([lp(lp(x[:, ch], 420, 4), 900, 2) for ch in (0, 1)], 1) * db(-3)
    full_ += np.stack([wet(full_[:, ch], IR_FAR, -10) for ch in (0, 1)], 1)
    light = np.stack([lp(x[:, ch], 1700, 2) for ch in (0, 1)], 1) * db(-1.5)
    return x * (1 - MA - MB) + full_ * MA + light * MB
# the suck-out before the knock: 0.3 s of near silence (room and foley down 16 dB; her voice was cut by the box)
air = env([(0, 0), (c["air"][0], 0), (c["air"][0] + 0.03, -16), (c["knock"] - 0.03, -16), (c["knock"] - 0.002, 0), (END + 1, 0)])[:, None]
# black at the end: the room goes with the picture (only the bell and the last note over black)
blk = env([(0, 0), (c["black"] - 0.01, 0), (c["black"] + 0.03, -90), (END + 1, -90)])[:, None]
ROOM = muffled(beds) * air * blk
# black on the ring: the last bell (far up the hall) is the only sound besides the last note over the black
bb = Bus(); bel = fade(peak_to(lp(bell, 3200, 2), VPK - 8), 0.002, 0.25)
bb.put(bel, c["bell8"] - 0.02, 0.2); bb.put(wet(np.pad(bel, (0, SR)), IR_HALL, -10), c["bell8"] - 0.02, 0.2)
SFX = (muffled(fx) * air + subj.arr()) * blk + bb.arr()
VOICE = voice.arr()


# ---------------------------------------------------------------- music: the bansuri (and a tanpura on E at the end)
MF = "music/src/bansuri-bhairav-alap-E-full.mp3"
TF = "music/src/fs-148850_1558892.mp3"
ref = load(MF, 0.0, 49.5)
MGAIN = db(-20) / rms(ref[np.abs(ref) > 0.05 * np.abs(ref).max()])   # its playing level = speech level (then the envelope)
def rubber(name, a, b, tempo=1.0, semis=0.0):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", name, "-ar", str(SR), "-ac", "2", "_m_in.wav"])
    args = ["rubberband", "-3", "-q"] + (["-T", str(tempo)] if tempo != 1.0 else []) + (["-p", str(semis)] if semis else []) + ["_m_in.wav", "_m_out.wav"]
    if tempo != 1.0 or semis: subprocess.run(args, check=True); x = load_st("_m_out.wav"); os.remove("_m_out.wav")
    else: x = load_st("_m_in.wav")
    os.remove("_m_in.wav"); return x
def mput(x, t, fi=0.05, fo=0.3):
    x = np.stack([fade(x[:, k], fi, fo) for k in (0, 1)], 1)
    out = np.zeros((N, 2)); i = ix(t)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i); out[i:i + n] = x[:n]; return out
# M1: file 0 to 49.5 (its phrase ending on a long low B that dies), 4.6 % slower so that note dies with the light in S3b
# M1 is played in two parts: its natural breath at file 26.5 to 27.9 widens to take up the time the real voices added
# (silent from his "Achha" through the dead line to just after bell 4), so its last note still dies with the light
# v3b: the joins added time inside M1's span, so its two parts are re-timed (pitch kept) to land where v3 put them:
# part A's breath (file 26.5) 0.13 s after his "Achha" starts, part B 0.09 s after bell 4, its last note dying with the light
M1_T0 = c["M_in"]; M1_END = c["light_dies"]; SPLIT = 27.2
tempo1 = 26.5 / (T["S2f"] + 0.13 - M1_T0)
M1B_T0 = c["bell4"] + 0.09
tempo1b = (49.5 - SPLIT) / (M1_END - M1B_T0)
m1a = mput(rubber(MF, 0.0, SPLIT, tempo=tempo1) * MGAIN, M1_T0, 0.01, 0.3)
assert M1B_T0 >= M1_T0 + SPLIT / tempo1 - 0.01, "M1 parts overlap"
m1b = mput(rubber(MF, SPLIT, 49.6, tempo=tempo1b) * MGAIN, M1B_T0, 0.2, 0.4)
m1 = m1a + m1b
m1[ix(M1_END + 0.25):] = 0
T["M1_breath"] = (round(M1_T0 + 26.5 / tempo1, 3), round(M1B_T0 + (27.9 - SPLIT) / tempo1b, 3))
# M2: the phrase it entered on, again (file 0 to 14.4), placed so its held A4 meets the widest phrase's A4 on the first pat
M2_T0 = c["M_widest"] - 14.4
m2 = mput(load_st(MF, 0.0, 14.75) * MGAIN, M2_T0, 0.01, 0.35)
# M3: the widest phrase (file 50.25 on, from A4 up to E5 and down), from the first pat to the black
M3_LEN = c["black"] - c["M_widest"] + 0.15
m3 = mput(load_st(MF, 50.25 - 0.05, M3_LEN + 0.05) * MGAIN, c["M_widest"] - 0.05, 0.35, 0.12)
# M4: the long last note (file 89.40 on, Sa) alone over the black
m4 = mput(load_st(MF, 89.40, END - c["black"] + 0.3) * MGAIN, c["black"] - 0.05, 0.03, 0.7)
# the tanpura on E (148850, 38 cents up to concert pitch), soft, joining on the first pat, letting go on the last bell
tp = load_st(TF, 2.0, 20.0, "asetrate=48000*1.0222,aresample=48000")
tp = np.stack([hp(tp[:, k], 60, 2) for k in (0, 1)], 1)
tpg = db(-20) / rms(tp.mean(1))
tpl = mput(tp * tpg, c["M_widest"] - 0.2, 2.5, 0.9)
tpl[ix(c["black"] + 0.8):] = 0
tpl *= env([(0, 0), (c["black"] - 0.05, 0), (c["black"] + 0.8, -60), (END + 1, -60)])[:, None]

def music_env():
    """dB of the bansuri against the speech level: 18 to 22 under lines, up in gaps (capped), alone louder (S3a),
    silent on the floor and the call, very soft on its return, opening on the naap, the last note over black"""
    sp = sorted((T[l], end_of(l), l) for l in V)
    def under(t0, t1, d=-21, pre=0.3, post=0.3): return [(t0 - pre, d), (t1 + post, d)]
    p = [(0, -90), (M1_T0 - 0.01, -90), (M1_T0 + 0.2, -42), (M1_T0 + 1.5, -24), (c["cut_S1-08"], -17),
         (c["door_shut"] + 0.4, -14), (c["cut_S2-01"] - 0.2, -14)]
    p += under(T["S2a"], end_of("S2a"), -24, pre=0.6) + [(c["bell3"] - 0.1, -17), (c["bell3"] + 0.1, -20)]
    p += under(T["S2b"], end_of("S2b"), -23) + under(T["S2c"], end_of("S2c"), -22)
    p += [(c["hug"], -15), (c["hold_hug"][1], -14), (c["dissolve3"][1], -18)]
    p += under(T["S2d"], end_of("S2d"), -22) + [(c["therm"] + 0.2, -19), (c["hold_therm"][1] - 0.2, -19)]
    p += under(T["S2e"], end_of("S2e"), -24) + under(T["S2f"], end_of("S2f"), -24, post=0.1)
    p += [(c["call_drop"] + 0.3, -30), (c["hold_phone"][1], -30), (c["bell4"] + 0.6, -20), (c["box_set"], -16), (c["cut_S3-A1"] - 0.2, -15)]
    p += [(c["cut_S3-A1"] + 1.0, -12), (c["cut_S3-B1"] - 0.3, -12)]                                   # S3a: alone, louder
    p += under(T["S3a"], end_of("S3a"), -20, pre=0.3) + under(T["S3b"], end_of("S3b"), -24)          # S3b: under the voices
    p += [(c["cut_S3-04"], -14), (c["cut_S3-05"], -12.5), (M1_END + 0.3, -12.5)]                   # lifts with her hope
    p += [(M1_END + 0.31, -90), (M2_T0 + 0.02, -90), (M2_T0 + 0.05, -24)]                           # silent: floor and call
    p += [(c["cut_E2-02"], -22), (T["E1"] - 0.3, -22)] + under(T["E1"], end_of("E1"), -26) + [(c["cut_E3-01"] + 0.3, -22)]
    p += under(T["E2"], end_of("E2"), -26, post=0.05)
    p += [(c["M_widest"] - 0.05, -19), (c["M_widest"] + 1.8, -14),                                     # opens on the naap
          (c["laugh2"] - 0.5, -17.0), (c["laugh2"] + 1.1, -17.0),                                        # under her small laugh
          (c["cut_E3-03"] + 4.0, -11.5),                                                                 # widest, cresting as the hall opens
          (c["bell7"] - 0.3, -15.5), (T["E3"] - 0.3, -22.0), (end_of("E3") + 0.15, -22.0),               # eases as she gets small (from before the bell), under her far line
          (c["black"] - 0.1, -13.5), (c["black"] + 0.05, -12.0), (END + 1, -12.0)]
    return env(p)
def tanpura_env():
    return env([(0, -90), (c["M_widest"] - 0.2, -27), (c["cut_E3-03"] + 4.0, -24), (T["E3"] - 0.35, -27), (END + 1, -27)])
mus = m1 + m2 + m3
# crossfade M2 into M3 on the first pat (A4 to A4), 0.4 s equal power
xk = np.clip((tt - (c["M_widest"] - 0.2)) / 0.4, 0, 1)[:, None]
mus = m1 + m2 * np.cos(xk * np.pi / 2) + m3 * np.sin(xk * np.pi / 2)
# M3 ends on the black: the last note takes over (0.1 s overlap), the tanpura lets go
xb = np.clip((tt - (c["black"] - 0.05)) / 0.1, 0, 1)[:, None]
mus = mus * (1 - xb) + m4 * xb
sp_mask = np.zeros(N)
for s, e_ in speech: sp_mask[max(0, ix(s - 0.1)):ix(e_ + 0.1)] = 1
sp_mask = np.convolve(sp_mask, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
mid = np.stack([bp(mus[:, k], 1000, 4000, 1) for k in (0, 1)], 1)
mus = mus - mid * (1 - db(-2.5)) * sp_mask[:, None]                       # a 2.5 dB dip at 1 to 4 kHz under the voices
MUSIC = mus * music_env()[:, None] + tpl * tanpura_env()[:, None]
# the end of the file: the last note fades to nothing by 118.0
endf = (np.sin(np.clip((END - 0.03 - tt) / 0.8, 0, 1) * np.pi / 2) ** 2)[:, None]
MUSIC *= endf; ROOM *= endf; SFX *= (np.sin(np.clip((END - 0.03 - tt) / 0.6, 0, 1) * np.pi / 2) ** 2)[:, None]


# ---------------------------------------------------------------- write
def wav(name, a):
    a = a[: int(END * SR)]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", name],
                   input=a.astype(np.float32).tobytes())
def lufs(name): return float(subprocess.run(["ffmpeg", "-i", name, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
os.makedirs("stems-v3b", exist_ok=True)
mix0 = VOICE + ROOM + SFX + MUSIC
wav("_mix0.wav", mix0); I0 = lufs("_mix0.wav"); os.remove("_mix0.wav")
G = -14.0 - I0 + 0.75                       # the limiter takes a little; aim the mix at -14 LUFS integrated
for nm, a in (("voice", VOICE), ("room", ROOM), ("sfx", SFX), ("music", MUSIC)): wav(f"stems-v3b/{nm}.wav", a * db(G))
mix = mix0 * db(G)
k = int(0.004 * SR); mix[:k] *= np.sin(np.linspace(0, np.pi / 2, k))[:, None] ** 2    # quiet edges (4 ms in)
wav("_pre.wav", mix)
lim = "aresample=192000,alimiter=limit=0.724:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000"   # -2.5 dBFS (AAC adds about 1.4 dB of true peak)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "_pre.wav", "-af", lim, "-c:a", "pcm_s24le", "darwaza-v3b-mix.wav"]); os.remove("_pre.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "darwaza-v3b-mix.wav", "-c:a", "libmp3lame", "-b:a", "256k", "darwaza-v3b-mix.mp3"])
print(f"mix integrated before gain {I0:.2f} LUFS, master gain {G:+.2f} dB, after limiter {lufs('darwaza-v3b-mix.wav'):.2f} LUFS")


# ---------------------------------------------------------------- timing.json
def r3(v): return [round(v[0], 3), round(v[1], 3)] if isinstance(v, tuple) else ([round(q, 3) for q in v] if isinstance(v, list) else round(v, 3))
# caps: v3 caps plus the time v3b puts in on purpose (PAD and the longer box hold); v3 overruns (S2, S3b) stay as they were
SCENES = [("H", "The hook", 0.0, KC["S1-01"][0], 6.45), ("S1", "The sweater and the goodbye", KC["S1-01"][0], KC["S2-01"][0], 24.1),
          ("S2", "Two calls, two bells", KC["S2-01"][0], T["cut_S3-A1"], 30.2), ("S3a", "The bell she lets ring", T["cut_S3-A1"], T["cut_S3-B1"], 9.5),
          ("S3b", "The surprise", T["cut_S3-B1"], T["cut_S3-07"], 10.45), ("F", "The floor", T["cut_S3-07"], T["cut_E1-01"], 6.6),
          ("E1", "The call", T["cut_E1-01"], T["cut_E2-01"], 8.0), ("E2", "The days", T["cut_E2-01"], T["cut_E3-01"], 8.4),
          ("E3", "The sweater, the zoom out, black", T["cut_E3-01"], END, 19.3)]
lines = []
for lid, v in V.items():
    lines.append({"id": lid, "speaker": v["spk"], "text": v["txt"], "scene": v["scene"], "start": round(T[lid], 2), "end": round(end_of(lid), 2),
                  **({"source": v["src"]} if "src" in v else {})})
lines.append({"id": "E1try", "speaker": "MUMMY", "text": "(exhales) S... Sau...", "scene": "E1", "start": round(T["try_exhale"], 2),
              "end": round(T["try_Sau"] + 0.85, 2), "note": "her try at his name, not a line: exhale, 'S...', 'Sau...', a breath"})
lines.append({"id": "E3laugh", "speaker": "MUMMY", "text": "(a small soft laugh, no words)", "scene": "E3", "start": round(T["laugh2"], 2),
              "end": round(T["laugh2"] + 1.0, 2)})
lines.sort(key=lambda d: d["start"])
cuts_audio = {}
for cid, (k0, k1) in KC.items():
    key = f"cut_{cid}"
    cuts_audio[cid] = {"konte": [k0, k1]}
    if key in T: cuts_audio[cid]["audio_start"] = round(T[key], 3)
beats = {k: r3(v) for k, v in T.items() if k not in V and not k.startswith("cut_")}
timing = {
    "reel": "Darwaza v3b (reel 11), the complete audio, pace fixed", "clock": "reel seconds, 0 = the first frame", "length": END,
    "sample_rate": SR, "file": "darwaza-v3b-mix.wav", "pads": PAD, "master_gain_db": round(G, 2),
    "scenes": [{"id": s, "title": t, "start": round(a, 3), "end": round(b, 3), "length": round(b - a, 3), "cap": cap,
                "over_cap": round(max(0.0, (b - a) - cap), 3)} for s, t, a, b, cap in SCENES],
    "lines": lines,
    "slow": {"SLOW 1 (her wave)": r3(T["slow1"]), "SLOW 2 (shoulders lift and sink, sound muffled)": r3(T["slow2"]),
             "SLOW 3 (her hand lifts toward the ring)": r3(T["slow3"]), "SLOW 4 (the naap on the empty sweater)": r3(T["slow4"])},
    "holds": {"H floor frame (stillness after she lands)": [3.15, round(KC["S1-01"][0], 3)], "H dissolve to the past": r3(T["dissolve1"]), "S1 her face (after 'Aake pehnunga')": r3(T["hurt_hold"]),
              "S1 palm on the shut door": [round(T["door_shut"], 3), round(KC["S2-01"][0], 3)], "S2 the hug": r3(T["hold_hug"]),
              "S2 thermometer face down": r3(T["hold_therm"]), "S2 phone at her ear after the line dies": r3(T["hold_phone"]),
              "S2 the box unopened": r3(T["hold_box"]), "S3a the box she will trip on": [round(T["latch1"], 3), round(T["cut_S3-B1"], 3)],
              "S3b the wait": [round(T["cut_S3-05"], 3), round(T["cut_S3-06"], 3)], "F the floor after the scooter": [round(T["scooter3"] + 1.5, 3), round(T["cut_E1-01"], 3)],
              "E1 the long hall, nobody": [round(T["cut_E1-04"], 3), round(T["cut_E2-01"], 3)],
              "E2 the days (three dissolves)": [round(T["cut_E2-01"], 3), round(T["E1"], 3)],
              "E3 her face after the naap": [round(T["pat4"] + 0.3, 3), round(T["cut_E3-03"], 3)],
              "E3 the zoom out (one move)": [round(T["cut_E3-03"], 3), round(T["black"], 3)], "black": [round(T["black"], 3), END]},
    "beats": beats,
    "music": {
        "track": "Bansuri sample E bass (raga Bhairav alap) by Prithoo, Wikimedia Commons, public domain", "file": MF,
        "cues": [
            {"id": "M1", "what": "enters as the taxi pulls away (1.5 s fade in), continuous to the light dying in S3b, played at tempo x%.3f then x%.3f (pitch kept, re-timed in v3b so every phrase keeps its v3 place); its own breath between phrases (file 26.5 to 27.9) is widened to %.2f s and falls across his 'Achha', the dead line and bell 4; its last low note dies with the light" % (tempo1, tempo1b, T["M1_breath"][1] - T["M1_breath"][0]),
             "file": [0.0, 49.5], "reel": [round(M1_T0, 3), round(M1_END + 0.25, 3)], "breath": list(T["M1_breath"])},
            {"id": "silence", "what": "the floor and the call: no music", "reel": [round(M1_END + 0.3, 3), round(M2_T0 + 0.25, 3)]},
            {"id": "M2", "what": "returns with the grey morning: the phrase it entered on, very soft, low under her two lines", "file": [0.0, 14.4], "reel": [round(M2_T0, 3), round(c["M_widest"], 3)]},
            {"id": "M3", "what": "opens on the first pat (A4 meets A4): the widest phrase, up to E5, cresting through the zoom out; does not react to the bell", "file": [50.25, round(50.25 + M3_LEN, 2)], "reel": [round(c["M_widest"], 3), round(c["black"], 3)]},
            {"id": "tanpura", "what": "a soft tanpura on E (Freesound 148850, CC0, 38 cents up) under M3; lets go on the last bell", "reel": [round(c["M_widest"] - 0.2, 3), round(c["black"] + 0.8, 3)]},
            {"id": "M4", "what": "the long last note (Sa) alone over the black", "file": [89.4, round(89.4 + END - c["black"], 2)], "reel": [round(c["black"], 3), END]}]},
    "bell": {"source": "Freesound 709948 (the Hook's bell), retuned -2.515 semitones with rubberband (timing kept): ding G#5, dong E5, the bansuri's Ga and Sa",
             "rings": {k: round(T[k], 3) for k in ("bell1", "bell2", "bell3", "bell4", "bell5", "bell6", "bell2b", "bell7", "bell8")}},
    "cuts": cuts_audio,
    "notes": NOTES,
}
json.dump(timing, open("timing-v3b.json", "w"), indent=1)
print("scenes:")
for s in timing["scenes"]: print(f"  {s['id']:4s} {s['start']:7.2f} to {s['end']:7.2f}  {s['length']:5.2f} s (cap {s['cap']})" + (f"  OVER by {s['over_cap']:.2f}" if s["over_cap"] > 0 else ""))
for l in lines: print(f"  {l['start']:7.2f}-{l['end']:7.2f} {l['speaker']:7s} {l['text']}")
