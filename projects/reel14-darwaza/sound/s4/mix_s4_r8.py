"""Reel 14 Darwaza, scene 4 sound r8 (BUILD-R8-BRIEF.md #9 #10, 2026-12-05): a copy of mix_s4_r7.py (untouched).
- #9: shot 1 (her watching the plane) 4 s > 2 s: the 1 > 1b dissolve is 50-70 (was 110-130); 1b solid 39 frames
  (1.3 s); the gust cut is frame 110 (was 168), so the gust and everything after it is 58 frames (1.933 s) earlier.
  The jet file starts 1.0 s later (J0 27.0) so it still swells to its loudest in shot 1 (file 28.5 at 1.5 s), same level.
- #10: the phone half is the approved new line "Aur haan, khaana bhi kha liya!" (voice/s4/04-beta-r8-e.wav, take
  s04r8-e, voice/s4/s4-r8.json): it ENDS where the old phone line ended (r7 12.15 - 1.933), same band-limit, crunch
  and -1.5 dB. Part A "Mummy! Pahunch gaya!" (approved cut) is unchanged, so the lip flap stays matched.
Writes scene4-r8.wav, stems/r8/, scene4-r8.json.
r7 docstring follows:
Reel 14 Darwaza, scene 4 sound r7 (BUILD-R7-BRIEF.md, QA r6 visual #17, 2026-12-05): a copy of mix_s4_r6.py
(untouched). The flight shot 1b is solid 12 frames (0.4 s) longer: the jet cruise runs on, and the gust cut (5.6) and
everything after it (his line, her room, the phone line, the end 16.133) move 0.4 s later. Nothing else changed.
Writes scene4-r7.wav, stems/r7/, scene4-r7.json.
r6 docstring follows:
Reel 14 Darwaza, scene 4 "Far away" sound r6 (FIX-R6-SOUND-BRIEF.md, 2026-12-05), plan director/PLAN-scene4.md.
Scene clock t = 0: the first frame of the S3 > S4 dissolve (scene 3 r6's "out"); 15.75 s (472 frames) + 1.0 s tail
under the dissolve to black (the score carries the end). Voice: voice/s4/04-beta-pahunch-gaya.wav (take s04-a),
split in its gap after "gaya!": part A DIRECT at the airport, part B the PHONE voice in her room.
- Shot 1 (0-4.0) her doorstep at dusk: the dusk lane (birds settling, fs-562250) fades in under the dissolve; the jet
  (fs-348595) rises to its loudest at about 3 s and carries on through the 1 > 1b dissolve.
- Shot 1b (4.0-5.2) the flight: the jet settles 2 dB lower, darker, steady (cruise); the lane is gone. Cut DEAD at 5.2.
- Shot 2 (5.2-8.66) abroad: a hard snow-wind GUST on the cut (fs-738085), then the snow hush (fs-455929, low-passed)
  and wind, the airport front far off (fs-843280 at a stretch with no voices: cars, far doors, no words), one far car
  after his grin; his trolley rolls to a stop (fs-423707) at 5.27; "Mummy! Pahunch gaya!" direct, dry, outdoor IR.
- Shot 3 (8.66-15.75) her room, next morning: the ceiling fan (fs-803447) and sparrows through the window (fs-223659,
  window-filtered); her silent exhale (her own breath from the hook voice, 1 semitone up, very soft) at 9.30, as her
  shoulders drop; the phone voice "Khaana bhi kha liya, daanto mat!" from 9.86 (320-3300 Hz, light saturation,
  -1.5 dB); the 4.0 s hold: room and score only.
All sources Freesound CC0 (sound/s4/CUES.md). No music here (score_v3 in the reel mix).
Run from this folder: ../../../../.venv-voice/bin/python mix_s4_r6.py  Writes scene4-r7.wav, stems/r7/, scene4-r7.json.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR, FPS = 48000, 30
SPEECH, TARGET_LUFS = -20.0, -14.0
S, S3S, HS = "src/", "../s3/src/", "../hook/src/"
VD = "../../voice/s4/"
LAY = json.load(open(VD + "s4.json"))
CL = LAY["04-beta-pahunch-gaya"]


def load(name, start=0.0, dur=None, ch=1):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
    return x.reshape(-1, ch).T if ch > 1 else x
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
def onset(x, thr_db=-24):
    e = np.abs(x); return int(np.argmax(e > e.max() * db(thr_db)))
IR_SNOW = make_ir(0.25, 0.5, 5000, 41)      # open air, snow damps: short and dark
IR_ROOM = make_ir(0.45, 0.8, 6500, 42)      # her hall (a little soft furniture)

# ---------------- clock (voice/s4/s4.json layout, PLAN-scene4.md) ----------------
R8 = json.load(open(VD + "s4-r8.json"))
T = dict(R8["layout"]["times"])            # plane_in 0, flight 4.0, cut2 5.2, L 6.2, gaya_end 7.76, cut3 8.66, aur 9.8, ...
X4 = 12 / FPS                              # r7 (QA r6 #17): the flight shot 1b held 12 frames longer
SH8 = 58 / FPS                             # r8 #9: shot 1 2 s shorter, 1b 1.3 s solid: the gust cut 168 > 110
for k_ in list(T):
    if T[k_] >= 5.2 - 1e-6:
        T[k_] = round(T[k_] + X4 - SH8, 4)    # the gust cut and everything after it, 1.533 s earlier than the layout
T["flight"] = 60 / FPS                     # mid 1 > 1b
T["diss_in"] = 0.70                        # the S3 > S4 dissolve (0.7 s, BUILD-R6-BRIEF.md)
T["d1b"] = (50 / FPS, 70 / FPS)            # r8: the 1 > 1b dissolve (was 110-130)
T["stop"] = 112 / FPS                      # his trolley stops (r7 170)
T["car"] = 7.95 + X4 - SH8                 # one far car after his grin, before the cut
T["exhale"] = 9.30 + X4 - SH8              # her shoulders drop
PH = CL["measure"]["phrases_s"]; PRE = CL["handle_pre"]
T["mat_end"] = T["phone_end"]              # r8: the phone line ends here ("...kha liya!")
T["end"] = 426 / FPS                       # r7 484 - 58
TAIL = 1.0                                 # the 1.0 s dissolve to black (score tail)
END = T["end"] + TAIL
N = int((END + 0.3) * SR)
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
def padn(x): return np.pad(x, (0, max(0, N - len(x))))[:N]
def win(t0, t1, fi, fo):
    """0..1 gain: equal-power in over fi from t0, out over fo ending at t1 (fo=0: dead, 6 ms)"""
    up = np.sin(np.clip((tt - t0) / max(fi, 1e-3), 0, 1) * np.pi / 2)
    dn = np.cos(np.clip((tt - (t1 - max(fo, 0.006))) / max(fo, 0.006), 0, 1) * np.pi / 2)
    return up * dn

# ---------------- voice ----------------
vx = load(VD + CL["file"])
cut = PRE + (PH[1][1] + PH[2][0]) / 2
VA = fade(vx[:int(cut * SR)], 0.0, 0.04); VB = fade(vx[int(cut * SR):], 0.02, 0.06)
act = vx[np.abs(vx) > 0.02 * np.abs(vx).max()]
vg = db(SPEECH + 1.0) / rms(act)
vb_ = Bus()
ya = hp(VA, 80) * vg                                                       # A: direct, dry, snow around it
vb_.put(ya + wet(ya, IR_SNOW, -22), T["L"] - PRE, 0.05)
VB8 = load(VD + R8["part_B"]["file"])                                       # r8 #10: "Aur haan, khaana bhi kha liya!"
_e = np.array([rms(VB8[i:i + SR // 100]) for i in range(0, len(VB8) - SR // 100, SR // 100)])
_on = np.where(20 * np.log10(_e) > 20 * np.log10(_e.max()) - 30)[0]
PRE8 = _on[0] * 0.01                                                        # "Aur" onset in the file (its pre handle)
LEN8 = (_on[-1] + 1) * 0.01 - PRE8
yb = hp(VB8, 80) * vg
yb = bp(yb, 320, 3300, 4); yb = np.tanh(2.0 * yb / np.abs(yb).max()) / np.tanh(2.0) * np.abs(yb).max()
yb = yb / rms(yb[np.abs(yb) > 0.02 * np.abs(yb).max()]) * db(SPEECH + 1.0 - 1.5)   # phone: -1.5 dB
vb_.put(yb, T["aur"] - PRE8, 0.0)                                           # "Aur" on T["aur"]
print("phone line: pre %.3f s, speech %.2f s (json %.2f), aur %.3f end %.3f" % (PRE8, LEN8, R8["part_B"]["length_s"], T["aur"], T["aur"] + LEN8))
vm_ = Bus()                                                                 # her silent exhale (no line)
hv = load("../hook/stems/r6/voice.wav")
ex = hv[int(2.86 * SR):int(3.26 * SR)]
ex = fade(lp(shift(hp(ex, 120), 1.0), 2400), 0.12, 0.22)
ex = ex / rms(ex) * db(SPEECH - 24)
vm_.put(ex + wet(ex, IR_ROOM, -18), T["exhale"], 0.0)

# ---------------- beds ----------------
beds = Bus()
# shot 1: the dusk lane, birds settling (the hook's evening recording), in under the dissolve, out under 1 > 1b
dl = load(HS + "fs-562250_2674794.mp3", 120.0, 7.0); dr = load(HS + "fs-562250_2674794.mp3", 128.5, 7.0)
gl = win(0.0, T["d1b"][1], T["diss_in"], T["d1b"][1] - T["d1b"][0])
dl = padn(lp(hp(dl, 150), 9000)); dr = padn(lp(hp(dr, 150), 9000))
dl = dl / rms(dl[:int(4 * SR)]) * db(SPEECH - 24) * drift(N, 2.0, 1.3, 51) * gl
dr = dr / rms(dr[:int(4 * SR)]) * db(SPEECH - 24) * drift(N, 2.0, 1.3, 52) * gl * 0.9
beds.put_st(dl, dr, 0.0)
# the jet: rises to its loudest at about 3 s, carries through 1 > 1b, cruise 2 dB lower and darker, DEAD on the gust
J0 = 27.0                                                                   # r8: file s at t = 0 (file peak 28.5 at 1.5 s)
jet = padn(load(S + "fs-348595_1857065.mp3", J0, T["cut2"] + 0.2))
jet = hp(jet, 60)
jpk = rms(jet[int((28.5 - J0) * SR):int((29.5 - J0) * SR)])                  # same file window as r7: same level
jet = jet / jpk * db(SPEECH - 13)
cruise = np.clip((tt - T["d1b"][0]) / (T["d1b"][1] - T["d1b"][0]), 0, 1)
jet = jet * (1 - cruise) + lp(jet, 1800) * cruise
jet = jet * db(np.interp(tt, [0, 1.5, T["d1b"][0], T["d1b"][1], 99], [0, 0, -1, -2, -2]))
jet = jet * win(0.0, T["cut2"], T["diss_in"] + 0.3, 0)
jpan = np.interp(tt, [0, T["d1b"][0], T["cut2"]], [-0.45, 0.35, 0.45])     # it crosses left to right
a_ = (jpan + 1) * np.pi / 4
beds.put_st(jet * np.cos(a_), jet * np.sin(a_), 0.0)
# shot 2: snow hush and wind, the airport front far off
g2 = win(T["cut2"], T["cut3"], 0.004, 0.04)
sn_l = padn(load(S + "fs-455929_6253486.mp3", 2.0, 5.0)); sn_r = padn(load(S + "fs-455929_6253486.mp3", 7.5, 5.0))
sn_l = np.roll(sn_l, int(T["cut2"] * SR)); sn_r = np.roll(sn_r, int(T["cut2"] * SR))
sn_l = lp(hp(sn_l, 200), 3000); sn_r = lp(hp(sn_r, 200), 3000)
sn_l = sn_l / rms(sn_l[int(T["cut2"] * SR):int(T["cut3"] * SR)]) * db(SPEECH - 27) * g2
sn_r = sn_r / rms(sn_r[int(T["cut2"] * SR):int(T["cut3"] * SR)]) * db(SPEECH - 27) * g2
beds.put_st(sn_l, sn_r * 0.9, 0.0)
ap = padn(np.roll(padn(load(S + "fs-843280_13282723.mp3", 30.0, 4.0)), int(T["cut2"] * SR)))
ap = lp(hp(ap, 120), 4500)
ap = ap / rms(ap[int(T["cut2"] * SR):int(T["cut3"] * SR)]) * db(SPEECH - 25)
ap = ap * g2 * db(np.interp(tt, [0, T["L"] - 0.2, T["L"], T["gaya_end"], T["gaya_end"] + 0.3, 99], [0, 0, -3, -3, 0, 0]))
beds.put(ap, 0.0, 0.35)
gust = load(S + "fs-738085_9523513.mp3")
go = onset(gust, -18); gust = gust[max(0, go - int(0.01 * SR)):]
gust = lp(hp(gust, 120), 7000)
gust = gust * db(np.interp(np.arange(len(gust)) / SR, [0, 0.35, 1.0, 2.0, 99], [0, 0, -8, -16, -40]))
gust = fade(gust[: int(2.4 * SR)], 0.003, 0.6)
gust = gust / np.abs(gust).max() * db(SPEECH + 4)
gw = padn(np.concatenate([np.zeros(int(T["cut2"] * SR)), gust]))
gw = gw * db(np.interp(tt, [0, T["L"] - 0.25, T["L"], 99], [0, 0, -12, -12]))   # never under his line
beds.put(gw + wet(gw, IR_SNOW, -14), 0.0, -0.2)
car = load(S + "fs-843280_13282723.mp3", 41.0, 1.2)
car = fade(lp(hp(car, 100), 3500), 0.25, 0.4); car = car / rms(car) * db(SPEECH - 22)
beds.put(car, T["car"], 0.55)
# shot 3: her hall in the morning: the fan, sparrows through the window
g3 = win(T["cut3"], END, 0.004, TAIL)
fan = padn(np.roll(padn(load(S + "fs-803447_15375955.mp3", 3.0, 8.5)), int(T["cut3"] * SR)))
fan = lp(hp(fan, 90), 5000)
fan = fan / rms(fan[int(T["cut3"] * SR):int(T["end"] * SR)]) * db(SPEECH - 31) * drift(N, 1.5, 1.8, 53) * g3
beds.put(fan, 0.0, 0.0)
sp_ = load(S3S + "fs-223659_525245.mp3")
spl = padn(np.roll(padn(sp_[int(12.0 * SR):int(20.0 * SR)]), int(T["cut3"] * SR)))
spr = padn(np.roll(padn(sp_[int(15.5 * SR):int(23.5 * SR)]), int(T["cut3"] * SR)))
def window_(x): return lp(hp(x, 300), 5500)        # through the open window: a light top cut
ride3 = db(np.interp(tt, [0, T["aur"] - 0.2, T["aur"], T["mat_end"], T["mat_end"] + 1.0, 99], [0, 0, -4, -4, -1, -1]))
spl = window_(spl); spr = window_(spr)
spl = spl / rms(spl[int(T["cut3"] * SR):int(T["end"] * SR)]) * db(SPEECH - 29) * g3 * ride3 * drift(N, 2.0, 1.4, 54)
spr = spr / rms(spr[int(T["cut3"] * SR):int(T["end"] * SR)]) * db(SPEECH - 29) * g3 * ride3 * drift(N, 2.0, 1.4, 55) * 0.85
beds.put_st(spl * 0.7 + spr * 0.3, spr * 0.7 + spl * 0.3, 0.0)    # window to her right: mostly mono-safe

# ---------------- foley ----------------
fx = Bus()
sc = load(S3S + "fs-423707_8455865.mp3")
roll = fade(lp(sc[int(7.5 * SR):int(7.62 * SR)], 3000), 0.003, 0.06)
roll = roll / rms(roll) * db(SPEECH - 16)
fx.put(roll + wet(roll, IR_SNOW, -14), T["cut2"] + 0.005, 0.1)
th = fade(sc[int(5.82 * SR):int(6.12 * SR)], 0.002, 0.08)
th = th / rms(th) * db(SPEECH - 12)
fx.put(th + wet(th, IR_SNOW, -14), T["stop"], 0.1)

# ---------------- master (a standalone preview; the reel mix uses the stems) ----------------
os.makedirs("stems/r8", exist_ok=True)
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
endf = np.cos(np.clip((tt - T["end"]) / TAIL, 0, 1) * np.pi / 2)[:, None]
stems = {"voice-beta": vb_.arr(), "voice-mummy": vm_.arr(), "beds": beds.arr(), "fx": fx.arr()}
stems = {k: v * endf for k, v in stems.items()}
mix0 = sum(stems.values())
gain = 7.0
for it in range(6):
    write("stems/r8/_pre.wav", (mix0 * db(gain))[: int(END * SR)], "pcm_f32le")
    limit("stems/r8/_pre.wav", "stems/r8/_lim.wav")
    I, P = lufs("stems/r8/_lim.wav")
    print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain, I, P))
    if abs(I - TARGET_LUFS) < 0.2: break
    gain += TARGET_LUFS - I
for k, a_ in stems.items(): write(f"stems/r8/{k}.wav", (a_ * db(gain))[: int(END * SR)], "pcm_f32le")
full = load("stems/r8/_lim.wav", ch=2).T
write("scene4-r8.wav", full[: int(END * SR)])
for f_ in ("_pre", "_lim"): os.remove(f"stems/r8/{f_}.wav")
T = {k: (round(v, 3) if not isinstance(v, tuple) else [round(u, 3) for u in v]) for k, v in T.items()}
meta = {"version": "scene 4 r8 (BUILD-R8-BRIEF.md)", "length_s": END, "picture_end_s": T["end"], "tail_s": TAIL,
        "fps": FPS, "master_db": round(gain, 2), "lufs": I, "true_peak_dbfs": P, "times": T,
        "lines": [{"part": "A direct", "text": "Mummy! Pahunch gaya!", "at": T["L"], "end": T["gaya_end"]},
                  {"part": "B phone", "text": "Aur haan, khaana bhi kha liya!", "at": T["aur"], "end": T["phone_end"]}],
        "files": {"mix": "scene4-r8.wav", "stems": {k: f"stems/r8/{k}.wav" for k in stems}}}
json.dump(meta, open("scene4-r8.json", "w"), indent=1)
print(json.dumps(T))
