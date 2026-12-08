"""Reel 14 Darwaza, scene 5 "Work, and the calls stop" sound r9 (BUILD-R9-BRIEF.md, 2026-12-05), plan
director/PLAN-scene5.md, voice layout voice/s5/s5.json (make_s5.py: the timing the frames were drawn to).
Scene clock t = 0: the first frame of the S4 > S5 time dissolve (30 frames). The scene's picture ends at 19.867 s
(596 frames); then the 24-frame S5 > S6 dissolve (0.8 s): the beds fade out under it (scene 6 opens on the bell).
- Shots 1, 4, 5 (her hall, evening): the ceiling fan (803447, low, drifting), the lane settling outside (562250,
  birds settling, window-filtered). Shot 1: the ringback small in her phone (synthesized Indian double ring).
- Shots 2, 3 (his office abroad, night): quiet HVAC (635732 room tone, low-passed 700 Hz, drifting), a distant
  keyboard (single key clicks cut from 348225, random pitch and spacing, far: LP 3 kHz, room wet), his phone buzzing
  flat on the desk (synthesized), the lift (334219 cloth), two knuckle taps on the glass (787456 + a short glass ring),
  his thumb on the screen (348225, tiny). Her first line = PHONE voice in his shot (320-3300 Hz, light saturation,
  -1.5 dB as scene 4); his line direct (dry, small office room).
- Shot 4: her answer direct (hall room, a little wet), to a line that is already dead: nothing on the line.
- Shot 5: the keypad mobile's end tone (three small beeps), then only the room.
- Shot 6 (the next evening): fan and lane; ONE far scooter passing on the main road (828204, 150 Hz-2.8 kHz),
  well under everything; the score carries the hold (reel mix).
All sources Freesound CC0 (ids above, files in ../hook/src, ../s4/src, ../s2/src) or synthesized here.
Run from this folder: ../../../../.venv-voice/bin/python mix_s5_r9.py   Writes scene5-r9.wav, stems/r9/, scene5-r9.json.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR, FPS = 48000, 30
SPEECH, TARGET_LUFS = -20.0, -14.0
HS, S4S, S2S = "../hook/src/", "../s4/src/", "../s2/src/"
VD = "../../voice/s5/"
LAY = json.load(open(VD + "s5.json"))
F = LAY["layout"]["frames_30fps"]
T = {k: v / FPS for k, v in F.items()}             # the frame clock the drawings were timed to
T["dis56"] = 596 / FPS                               # S5 > S6 dissolve start (picture end)
END = T["dis56"] + 24 / FPS                          # 20.667: scene 6 frame 0
N = int((END + 0.3) * SR)
tt = np.arange(N) / SR


def load(name, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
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
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)
def shift(x, semis):
    r = 2 ** (semis / 12); idx = np.arange(0, len(x) - 1, r)
    return np.interp(idx, np.arange(len(x)), x)
def padn(x): return np.pad(x, (0, max(0, N - len(x))))[:N]
def at(x, t0):
    out = np.zeros(N); i = int(round(t0 * SR)); n = min(len(x), N - i); out[i:i + n] = x[:n]; return out
def win(t0, t1, fi, fo):
    up = np.sin(np.clip((tt - t0) / max(fi, 1e-3), 0, 1) * np.pi / 2)
    dn = np.cos(np.clip((tt - (t1 - max(fo, 0.006))) / max(fo, 0.006), 0, 1) * np.pi / 2)
    return up * dn
IR_HALL = make_ir(0.45, 0.8, 6500, 52)
IR_OFFICE = make_ir(0.35, 0.6, 7000, 53)


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, N - i)]; a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_st(self, l, r): self.L += l; self.R += r
    def arr(self): return np.stack([self.L, self.R], 1)


# ---------------- voice ----------------
def clip(key):
    c = LAY[key]; x = load(VD + c["file"]); return x, c["handle_pre"], c["speech"]
vm, vb = Bus(), Bus()
x, pre, sp = clip("05-mummy-is-saal")                                       # PHONE in his shot (as scene 4)
act = x[np.abs(x) > 0.02 * np.abs(x).max()]; y = hp(x, 80) / rms(act) * db(SPEECH + 1.0)
y = bp(y, 320, 3300, 4); y = np.tanh(2.0 * y / np.abs(y).max()) / np.tanh(2.0) * np.abs(y).max()
y = y / rms(y[np.abs(y) > 0.02 * np.abs(y).max()]) * db(SPEECH + 1.0 - 1.5)
vm.put(fade(y, 0.02, 0.06), T["m1"] - pre, 0.08)                            # his phone at his left ear
x, pre, sp = clip("05-beta-dekhta-hoon")                                    # direct, his face, a small office room
act = x[np.abs(x) > 0.02 * np.abs(x).max()]; y = hp(x, 80) / rms(act) * db(SPEECH + 1.0)
vb.put(y + wet(y, IR_OFFICE, -24), T["b1"] - pre, 0.0)
x, pre, sp = clip("05-mummy-kaam-karo")                                     # direct, her face, her hall
act = x[np.abs(x) > 0.02 * np.abs(x).max()]; y = hp(x, 80) / rms(act) * db(SPEECH + 1.0)
vm.put(y + wet(y, IR_HALL, -20), T["m2"] - pre, 0.0)
LINES = [("s5 phone", "Beta, is saal toh aaoge na?", T["m1"], T["m1_end"]),
         ("s5 beta", "Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon.", T["b1"], T["b1_end"]),
         ("s5 mummy", "Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon.", T["m2"], T["m2_end"])]

# ---------------- beds ----------------
beds = Bus()
HALL = (win(0.0, T["cut2"], 1.0, 0.0) + win(T["cut4"], T["dis56"] + 0.8, 0.004, 0.8))   # in under the S4 > S5 dissolve
OFF = win(T["cut2"], T["cut4"], 0.004, 0.006)
fanl = padn(load(S4S + "fs-803447_15375955.mp3", 12.0, END + 0.5)); fanr = padn(load(S4S + "fs-803447_15375955.mp3", 31.0, END + 0.5))
fanl, fanr = lp(hp(fanl, 90), 5000), lp(hp(fanr, 90), 5000)
fanl = fanl / rms(fanl) * db(SPEECH - 31) * drift(N, 1.5, 1.7, 61) * HALL
fanr = fanr / rms(fanr) * db(SPEECH - 31) * drift(N, 1.5, 1.9, 62) * HALL
beds.put_st(fanl, fanr * 0.95)
lanel = padn(load(HS + "fs-562250_2674794.mp3", 210.0, END + 0.5)); laner = padn(load(HS + "fs-562250_2674794.mp3", 236.0, END + 0.5))
def window_(x): return lp(hp(x, 250), 5000)                                # through the window, a little dull
ride = db(np.interp(tt, [0, T["m2"] - 0.2, T["m2"], T["m2_end"], T["m2_end"] + 1.0, 99], [0, 0, -4, -4, 0, 0]))
lanel = window_(lanel); laner = window_(laner)
lanel = lanel / rms(lanel) * db(SPEECH - 31) * drift(N, 2.0, 1.3, 63) * HALL * ride
laner = laner / rms(laner) * db(SPEECH - 31) * drift(N, 2.0, 1.4, 64) * HALL * ride
beds.put_st(lanel * 0.75 + laner * 0.25, laner * 0.75 + lanel * 0.25)        # the window: picture left of her
sc = load(HS + "fs-828204_9616576.mp3", 0.2, 3.2)                          # one far scooter on the main road
sc = fade(lp(hp(sc, 150), 2800), 0.6, 1.0); sc = sc / rms(sc) * db(SPEECH - 33)
pan = np.linspace(-0.5, 0.4, len(sc)); a_ = (pan + 1) * np.pi / 4
i0 = int((T["s6"] + 0.35) * SR); n_ = min(len(sc), N - i0)
beds.L[i0:i0 + n_] += (sc * np.cos(a_))[:n_]; beds.R[i0:i0 + n_] += (sc * np.sin(a_))[:n_]
# his office at night: quiet HVAC (room tone, low and dark), never a looped hum
hv_l = padn(at(load(HS + "fs-635732_612689.mp3", 40.0, 9.0), T["cut2"])); hv_r = padn(at(load(HS + "fs-635732_612689.mp3", 58.0, 9.0), T["cut2"]))
hv_l, hv_r = lp(hp(hv_l, 70), 700), lp(hp(hv_r, 70), 700)
_seg = slice(int(T["cut2"] * SR), int(T["cut4"] * SR))
hv_l = hv_l / rms(hv_l[_seg]) * db(SPEECH - 29) * drift(N, 1.2, 2.1, 65) * OFF
hv_r = hv_r / rms(hv_r[_seg]) * db(SPEECH - 29) * drift(N, 1.2, 2.3, 66) * OFF
beds.put_st(hv_l, hv_r)
# a distant keyboard: someone else still at work, far down the floor (single key clicks, irregular)
clk = load(HS + "fs-348225_482507.mp3")
o = int(np.argmax(np.abs(clk) > 0.3 * np.abs(clk).max())); key = fade(clk[max(0, o - 48):o + int(0.035 * SR)], 0.001, 0.02)
kb = np.zeros(N); rng = np.random.default_rng(67); t_ = T["cut2"] + 0.3
while t_ < T["cut4"] - 0.2:
    burst = rng.integers(3, 9)
    for _ in range(burst):
        k_ = shift(key, rng.uniform(-3, 2)) * db(rng.uniform(-5, 0))
        i = int(t_ * SR); kb[i:i + len(k_)] += k_[: N - i]
        t_ += rng.uniform(0.09, 0.2)
    t_ += rng.uniform(0.5, 1.4)
kb = lp(hp(kb, 500), 3000); kb = kb + wet(kb, IR_OFFICE, -6)
kb = kb / rms(kb[_seg]) * db(SPEECH - 38) * OFF
kb = kb * db(np.interp(tt, [0, T["b1"] - 0.3, T["b1"], T["b1_end"], T["b1_end"] + 0.3, 99], [0, 0, -4, -4, 0, 0]))
beds.put(kb, 0.0, -0.45)

# ---------------- foley and phone sounds ----------------
fx = Bus()
def tone(freqs, dur, amp=1.0):
    t_ = np.arange(int(dur * SR)) / SR
    return fade(sum(np.sin(2 * np.pi * f * t_) for f in freqs) * amp, 0.01, 0.02)
def phone(x):
    y = bp(x, 320, 3300, 4); pk = np.abs(y).max(); return np.tanh(2.0 * y / pk) * pk
am = 0.6 + 0.4 * np.sin(2 * np.pi * 25 * np.arange(int(0.4 * SR)) / SR)
rb = np.concatenate([tone([400, 450], 0.4) * am, np.zeros(int(0.2 * SR)), tone([400, 450], 0.4) * am])
rb = phone(rb); rb = rb / rms(rb) * db(SPEECH - 26)                        # small, in her ear (heard from beside her)
fx.put(rb, T["ring1"], 0.25)
r2 = phone(tone([400, 450], 0.24) * am[: int(0.24 * SR)]); r2 = r2 / rms(r2) * db(SPEECH - 26)
fx.put(fade(r2, 0.005, 0.004), T["cut2"] - 0.24, 0.25)                     # the next ring, cut by the cut
bz_t = np.arange(int(0.42 * SR)) / SR                                       # his phone buzzing flat on the desk
bz = np.sign(np.sin(2 * np.pi * 165 * bz_t)) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 8.5 * bz_t)))
bz = lp(hp(fade(bz, 0.004, 0.03), 90), 1400); bz = bz + wet(bz, IR_OFFICE, -16)
bz = bz / rms(bz) * db(SPEECH - 20)
fx.put(bz, T["cut2"] + 0.005, 0.25)
ru = load(S2S + "fs-334219_4290188.mp3"); o = int(np.argmax(np.abs(ru) > 0.3 * np.abs(ru).max()))
ru = fade(lp(hp(ru[o:o + int(0.35 * SR)], 300), 6000), 0.03, 0.15); ru = ru / rms(ru) * db(SPEECH - 27)
fx.put(ru, T["pickup"] - 0.08, 0.15)                                        # the lift: sleeve
kn = load(HS + "fs-787456_15709975.mp3"); o = int(np.argmax(np.abs(kn) > 0.3 * np.abs(kn).max()))
kn = fade(kn[max(0, o - 24):o + int(0.12 * SR)], 0.001, 0.06)
ring = np.sin(2 * np.pi * 2350 * np.arange(int(0.12 * SR)) / SR) * np.exp(-np.arange(int(0.12 * SR)) / SR / 0.02)
kn = hp(kn, 500) / np.abs(kn).max() + 0.25 * np.pad(ring, (0, max(0, len(kn) - len(ring))))[: len(kn)]
kn = lp(kn, 6000); kn = kn + wet(kn, IR_OFFICE, -10)
kn = kn / np.abs(kn).max() * db(SPEECH - 4)                                  # behind him: through the glass
for tk in (F["knock"] / FPS, (F["knock"] + 5) / FPS):
    fx.put(kn, tk, 0.35)
th = fade(key, 0.001, 0.01); th = lp(th, 4000) / rms(th) * db(SPEECH - 30)
fx.put(th, 294 / FPS, 0.0)                                                   # his thumb on the screen: the call ends
et = np.concatenate([np.concatenate([tone([480, 620], 0.12), np.zeros(int(0.07 * SR))]) for _ in range(3)])
et = lp(hp(et, 300), 3500); et = et / rms(et) * db(SPEECH - 27)
fx.put(et, F["endtone"] / FPS, 0.0)                                         # the keypad mobile in her lap

# ---------------- write ----------------
os.makedirs("stems/r9", exist_ok=True)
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
stems = {"voice-mummy": vm.arr(), "voice-beta": vb.arr(), "beds": beds.arr(), "fx": fx.arr()}
mix0 = sum(stems.values())
gain = 7.0
for it in range(6):
    write("stems/r9/_pre.wav", (mix0 * db(gain))[: int(END * SR)], "pcm_f32le")
    limit("stems/r9/_pre.wav", "stems/r9/_lim.wav")
    I, P = lufs("stems/r9/_lim.wav")
    print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain, I, P))
    if abs(I - TARGET_LUFS) < 0.2: break
    gain += TARGET_LUFS - I
for k, a_ in stems.items(): write(f"stems/r9/{k}.wav", (a_ * db(gain))[: int(END * SR)], "pcm_f32le")
os.replace("stems/r9/_lim.wav", "scene5-r9.wav"); os.remove("stems/r9/_pre.wav")
meta = {"version": "scene 5 r9 (BUILD-R9-BRIEF.md)", "length_s": round(END, 4), "picture_end_s": round(T["dis56"], 4),
        "fps": FPS, "master_db": round(gain, 2), "lufs": I, "true_peak_dbfs": P,
        "times": {k: round(v, 4) for k, v in T.items()},
        "lines": [dict(key=k, text=s, at=round(a, 3), end=round(b, 3)) for k, s, a, b in LINES],
        "sources": {"fan": "fs-803447", "lane": "fs-562250", "scooter": "fs-828204", "hvac": "fs-635732 (LP 700 Hz)",
                    "keyboard": "fs-348225 key clicks", "knock": "fs-787456 + synth glass ring", "lift": "fs-334219",
                    "ringback, buzz, end tone": "synthesized"},
        "files": {"mix": "scene5-r9.wav", "stems": {k: f"stems/r9/{k}.wav" for k in stems}}}
json.dump(meta, open("scene5-r9.json", "w"), indent=1)
print(json.dumps(meta["times"]))
