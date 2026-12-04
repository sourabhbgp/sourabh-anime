"""Reel 14 Darwaza, scene 3 sound r3 (BUILD-JOIN-R2-BRIEF.md, 2026-12-04): a copy of mix_s3_r2.py (untouched).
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
# his line 2: shorten the two inner pauses ("Mummy," | "flight..." | "Pahunch...") by 0.08 s each, cut in the silence
ph = LAY["03-beta-flight"]["measure"]["phrases_s"]
x = V["03-beta-flight"]; p0 = PRE["03-beta-flight"]
c1, c2 = p0 + (ph[0][1] + ph[1][0]) / 2, p0 + (ph[1][1] + ph[2][0]) / 2
TIGHT = 0.08
def seg(a, b): return x[int(a * SR):int(b * SR)]
xf = int(0.01 * SR)
parts = [seg(0, c1), seg(c1 + TIGHT, c2), seg(c2 + TIGHT, len(x) / SR)]
y = parts[0]
for p in parts[1:]:                                     # 10 ms crossfade at each splice (both sides are silence)
    r = np.linspace(0, 1, xf); y = np.concatenate([y[:-xf], y[-xf:] * (1 - r) + p[:xf] * r, p[xf:]])
V["03-beta-flight"] = y
F2 = dict(mummy=0.0, flight=ph[1][0] - TIGHT, pahunch=ph[2][0] - 2 * TIGHT)
SP["03-beta-flight"] = SP["03-beta-flight"] - 2 * TIGHT
P4 = LAY["03-beta-bilkul-nahi"]["measure"]["phrases_s"]

# ---------------- the scene clock ----------------
T = {}
DAYS = [(0.60, 0.55), (1.15, 0.45), (1.60, 0.35), (1.95, 0.30)]     # r3 time-lapse: day starts and lengths
T["tl_day1"], T["tl_day2"], T["tl_day3"], T["tl_day4"] = (d[0] for d in DAYS)
T["s01a"] = 88 / FPS                                    # r3: the hard cut to S3-01a, on the second honk
T["thump1"], T["thump2"], T["honk1"] = 2.45, 2.61, T["s01a"] - 0.16
T["honk2"] = T["s01a"]
T["L1"] = T["s01a"] + 0.25                                          # "Beta, ek baar gale toh..."  (S3-01a)
T["L2"] = T["L1"] + SP["03-mummy-gale"] - 0.12          # he cuts in on her "toh..."   (cut to S3-02b)
T["L1_fade"] = T["L2"] + 0.02
T["touch"] = T["L2"] + 1.00                             # "...jayegi": fingertips touch (S3-02c)
T["pahunch"] = T["L2"] + F2["pahunch"]                  # cut to S3-02a: walking off
T["L2_end"] = T["L2"] + SP["03-beta-flight"]
T["s03a"] = T["L2_end"] - 0.30                          # on "hoon": her back, arms open on the empty step
T["wheels_away"] = T["s03a"] - 0.60
EMPTY = 0.50                                            # r2: the empty-step beat 0.5 s longer
T["cab_door"] = T["L2_end"] + 0.40 + EMPTY                      # the slam: cut to S3-03b (front)
T["L3"] = T["cab_door"] + 0.30                          # "Aaoge toh ghanti aaram se bajana!"
T["L3_end"] = T["L3"] + SP["03-mummy-aaram-se"]
T["L4"] = T["L3_end"] - 0.25                            # his breath under her last syllable, the laugh right after
T["s04"] = T["L4"] + 0.30                               # 3>4 on the laugh: the close (04f/04g)
T["wide"] = T["L4"] + P4[1][0]                          # r3: hard cut to the wide (04c) on "Jab tak"
T["cab_roll"] = T["wide"] + 0.20                        # r3: the cab pulls away in the wide, off LEFT
T["ungli"] = T["L4"] + P4[2][0]                         # 4>5 on "ungli" (S3-05a)
T["L4_end"] = T["L4"] + SP["03-beta-bilkul-nahi"]
T["smile"] = T["L4_end"] - 0.30                         # S3-05b
T["end"] = T["smile"] + 1.20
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


# ---------------- voices: one gain for all four (her first line as the reference) ----------------
g1 = V["03-mummy-gale"]; ref = g1[int(PRE["03-mummy-gale"] * SR):int((PRE["03-mummy-gale"] + SP["03-mummy-gale"]) * SR)]
act = ref[np.abs(ref) > 0.02 * np.abs(ref).max()]
vg = db(SPEECH + 1.0) / rms(act)
vm, vb = Bus(), Bus()
y1 = hp(V["03-mummy-gale"], 80) * vg                       # her trail ducks under his cut-in
i0 = int((T["L1_fade"] - T["L1"] + PRE["03-mummy-gale"]) * SR)
y1[i0:] *= np.interp(np.arange(len(y1) - i0), [0, int(0.12 * SR)], [1, db(-8)])
vm.put(y1 + wet(y1, IR_OUT, -22), T["L1"] - PRE["03-mummy-gale"], -0.15)   # inside, her back to us, a little left
y2 = hp(V["03-beta-flight"], 80) * vg * db(-1.0)           # on the step / path, outside
y2 = y2 + wet(y2, IR_OUT, -18)
t2 = np.arange(len(y2)) / SR + T["L2"] - PRE["03-beta-flight"]
y2 = y2 * db(np.interp(t2, [T["pahunch"], T["L2_end"]], [0, -3]))   # walking off down the path
vb.put(y2, T["L2"] - PRE["03-beta-flight"], 0.1)
y3 = hp(V["03-mummy-aaram-se"], 80) * vg                   # front porch camera: close, calling out
vm.put(y3 + wet(y3, IR_OUT, -20), T["L3"] - PRE["03-mummy-aaram-se"], 0.0)
y4 = lp(hp(V["03-beta-bilkul-nahi"], 80), 6000) * vg * db(-2.5)   # at the cab window, a few metres off
t4 = np.arange(len(y4)) / SR + T["L4"] - PRE["03-beta-bilkul-nahi"]
y4 = y4 * db(np.interp(t4, [T["cab_roll"], T["L4_end"]], [0, -5]))
w = np.clip((t4 - T["cab_roll"]) / 1.2, 0, 1); y4 = y4 * (1 - w) + lp(y4, 2800) * w
y4 = y4 + wet(y4, IR_OUT, -16) * (1 + w)
pan4 = np.interp(t4, [T["cab_roll"], T["ungli"]], [0.05, -0.65])          # r3: the cab leaves left
a4 = (pan4 + 1) * np.pi / 4
vb.put_st(y4 * np.cos(a4), y4 * np.sin(a4), T["L4"] - PRE["03-beta-bilkul-nahi"])

# ---------------- beds: morning lane (sparrows), the cab idling at the gate, pulling away ----------------
beds = Bus()
bl = load(S + "fs-223659_525245.mp3", 4.0, END + 0.7)[:N]
br = load(S + "fs-223659_525245.mp3", 6.3, END + 0.7)[:N]
g = drift(N, 2.0, 1.4, 7)
ride = db(np.interp(tt, [0, T["cab_door"], T["cab_door"] + 0.05, T["L3"], T["L4"], END], [-1.5, -1.5, 0, 0, 1.0, 0]))
bl = bl / rms(bl) * db(SPEECH - 7) * g * ride; br = br / rms(br) * db(SPEECH - 7) * g * ride * 0.9
LANE0 = T["tl_day4"] - 0.10                                                    # r3: the morning lane = day 4's sparrows
beds.put_st(fade(hp(bl, 150), 0.35, 0.4), fade(hp(br, 150), 0.35, 0.4), LANE0)
IDLE0 = 2.2                                                                    # r3: the cab idles from 2.2
idle = load(S + "fs-429405_4437257.mp3", 20.3 - T["cab_roll"] + IDLE0, END + 0.6)[:N]   # its pull-away sits at 20.3 s
idle = lp(hp(idle, 60), 4000); idle = idle / rms(idle) * db(SPEECH - 10)
idle = idle * db(np.interp(tt[:len(idle)] + IDLE0, [0, T["cab_door"], T["cab_roll"], T["cab_roll"] + 0.8, T["ungli"], END],
                           [-2, -1, 1, 3, -4, -12]))
pan_c = np.interp(tt[:len(idle)] + IDLE0, [0, T["cab_roll"], T["ungli"], END], [0.25, 0.1, -0.65, -0.75])   # r3: off left
a = (pan_c + 1) * np.pi / 4
beds.put_st(fade(idle * np.cos(a), 0.5, 0.6), fade(idle * np.sin(a), 0.5, 0.6), IDLE0)

# ---------------- r3: the time-lapse (0 to s01a): room tone, one soft half-second per day ----------------
rt = load(S + "fs-635732_612689.mp3", 86.5, T["s01a"] + 1.0)
rt = hp(rt, 130); rt = rt / rms(rt) * db(SPEECH - 31)
beds.put(fade(rt, 0.3, 0.6), 0.0)
def day_snd(x, t0, dur, rel, pan=0.0):
    x = x[: int(dur * SR)]; x = fade(x / rms(x) * db(SPEECH + rel), 0.10, 0.15); beds.put(x, t0, pan)
kids = lp(hp(load(S + "fs-480702_2524442.mp3", 1.3, 0.7), 300), 2500)          # children far in the lane
kids = kids + wet(kids, make_ir(0.9, 1.0, 3000, 9), -6)
day_snd(kids, DAYS[0][0] - 0.05, 0.60, -22, -0.3)
def crickets(dur, seed=4):                                                      # synth: two crickets, 3-pulse chirps
    n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros(n); r = np.random.default_rng(seed)
    for f0, per, ph in ((4600, 0.21, 0.02), (4150, 0.27, 0.11)):
        env = np.zeros(n)
        for c in np.arange(ph, dur, per):
            for k in range(3):
                i = int((c + k * 0.022) * SR); m = int(0.014 * SR)
                if i + m < n: env[i:i + m] += np.hanning(m)
        y += np.sin(2 * np.pi * f0 * t + r.uniform(0, 6)) * env
    return y
crk = crickets(0.6); crk = crk + wet(crk, IR_OUT, -8)
day_snd(crk, DAYS[1][0] + 0.10, 0.55, -24, 0.25)
def rain(dur, seed=6):                                                          # synth: soft rain on the window
    n = int(dur * SR); r = np.random.default_rng(seed)
    hiss = lp(hp(r.normal(0, 1, n), 900), 6500) * 0.5
    drops = np.zeros(n); idx = r.integers(0, n - 400, int(dur * 140))
    for i in idx: drops[i:i + 300] += r.uniform(0.3, 1.0) * np.exp(-np.arange(300) / 40) * np.sin(np.arange(300) * r.uniform(0.6, 1.4))
    return hiss + lp(hp(drops, 1200), 7000) * 0.8
rn = rain(0.6); rn = rn + wet(rn, make_ir(0.4, 0.5, 5000, 11), -10)
day_snd(rn, DAYS[2][0] - 0.05, 0.50, -23, 0.0)

# ---------------- foley ----------------
fx = Bus()
def lvl(x, rel): return x / rms(x) * db(SPEECH + rel)
sc = load(S + "fs-423707_8455865.mp3")
th = [fade(sc[int(5.82 * SR):int(6.12 * SR)], 0.002, 0.08), fade(sc[int(5.24 * SR):int(5.40 * SR)], 0.002, 0.06)]   # r2: ends before the slice's wheel tick (alone now)
fx.put(lvl(th[0], -5), T["thump1"], 0.15); fx.put(lvl(th[1], -8), T["thump2"], 0.15)
roll = fade(lp(sc[int(7.5 * SR):int(9.3 * SR)], 3000), 0.15, 0.8)
roll = lvl(roll, -17) * np.linspace(1, db(-10), len(roll))
fx.put(roll, T["wheels_away"], 0.3)
hn = load(S + "fs-719428_15107322.mp3")
h1 = fade(lp(hn[int(0.98 * SR):int(1.30 * SR)], 5000), 0.003, 0.06)
h2 = fade(lp(hn[int(1.98 * SR):int(2.42 * SR)], 5000), 0.003, 0.08)
fx.put(lvl(h1, -8) + wet(lvl(h1, -8), IR_OUT, -14), T["honk1"], 0.3)
fx.put(lvl(h2, -9) + wet(lvl(h2, -9), IR_OUT, -14), T["honk2"], 0.3)
dr = fade(lp(load(S + "fs-778421_8927049.mp3"), 4500), 0.002, 0.1)
e = np.abs(dr); dr = dr[max(0, int(np.argmax(e > e.max() * 0.1)) - int(0.004 * SR)):]   # the slam lands on its frame
fx.put(lvl(dr, -9) + wet(lvl(dr, -9), IR_OUT, -12), T["cab_door"] - 0.004, 0.3)

# ---------------- master (as scene 2) ----------------
os.makedirs("stems/r3", exist_ok=True)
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
endf = np.clip((END - tt) / 0.03, 0, 1)[:, None]
stems = {"voice-mummy": vm.arr(), "voice-beta": vb.arr(), "beds": beds.arr(), "fx": fx.arr()}
stems = {k: v * startf * endf for k, v in stems.items()}
mix0 = sum(stems.values())
gain = 4.0
for it in range(6):
    write("stems/r3/_pre.wav", (mix0 * db(gain))[: int(END * SR)], "pcm_f32le")
    limit("stems/r3/_pre.wav", "stems/r3/_lim.wav")
    I, P = lufs("stems/r3/_lim.wav")
    print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain, I, P))
    if abs(I - TARGET_LUFS) < 0.2: break
    gain += TARGET_LUFS - I
for k, a_ in stems.items(): write(f"stems/r3/{k}.wav", (a_ * db(gain))[: int(END * SR)], "pcm_f32le")
full = load("stems/r3/_lim.wav", ch=2).T
write("scene3-r3.wav", full[: int(END * SR)])
for f_ in ("_pre", "_lim"): os.remove(f"stems/r3/{f_}.wav")
meta = {"version": "scene 3 r3 (BUILD-JOIN-R2-BRIEF.md)", "length_s": END, "fps": FPS, "frames": NF,
        "master_db": round(gain, 2), "lufs": I, "true_peak_dbfs": P, "times": T,
        "frames_map": {k: int(round(v * FPS)) for k, v in T.items()},
        "files": {"mix": "scene3-r3.wav", "stems": {k: f"stems/r3/{k}.wav" for k in stems}}}
json.dump(meta, open("scene3-r3.json", "w"), indent=1)
print(json.dumps(meta["frames_map"]))
print("wrote scene3-r3.wav (%.2f s, %d frames)" % (END, NF))
