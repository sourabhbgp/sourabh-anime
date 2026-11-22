"""Darwaza Hook (0:00 to 0:06): the complete audio. Run from this folder with .venv-voice/bin/python mix_h.py

Voice: takes/line-e.wav (MUMMY, take E). Sounds: sfx/src/ (Freesound CC0, CREDITS.md). No music.
Writes H-mix.wav (48 kHz stereo), H-mix.mp3, stems/*.wav, H-tail-room.wav (the muffled room running on 4 s past the
end, for the S1 join) and timing.json.
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
END = 6.00          # hook length (H-04 held to here; S1's first line enters over the muffled room)
TAIL = 4.0          # extra muffled room for the join
N = int((END + TAIL) * SR)
rng = np.random.default_rng(11)
S = "sfx/src/"

# ---------- timeline (seconds, reel clock); the voice decides these ----------
T = dict(
    bell1=0.03,          # ding on frame 0 (dong 0.50 s later)
    voice_file_at=0.56,  # take placed so "Sourabh?" starts at 0.68 (the dong struck at 0.53 has rung a moment)
    chair_back=1.45,     # on her gasp she pushes up; the slide peaks on "Aayi" and is gone before "beta"
    cut_h02=3.00,        # last "aayi!" runs over the cut
    step1=3.02, step2=3.27,
    slip=3.50,           # v2: her bare foot slips on the smooth tiles (was the saree snag; same moment)
    cut_h03=3.58,
    glasses=3.64,        # glasses hit the tiles, bounce
    skid=3.98,           # and slide toward us
    impact=4.08,         # soft body thud
    cut_h04=4.28,        # hard cut to muffled
    bell2=4.63,          # far, muffled
)


def load(name, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)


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
def peak_to(x, d): return x / (np.abs(x).max() + 1e-12) * db(d)
def rms_to(x, d): return x / rms(x) * db(d)
def shift(x, semis):  # small pitch/speed variation by resampling
    r = 2 ** (semis / 12); idx = np.arange(0, len(x) - 1, r)
    return np.interp(idx, np.arange(len(x)), x)
def drift(n, depth_db, period, seed):  # slow random gain ride, never periodic
    r = np.random.default_rng(seed); k = int(n / SR / period) + 3
    pts = r.normal(0, depth_db / 2, k); t = np.linspace(0, n, k)
    return db(np.interp(np.arange(n), t, pts))


def make_ir(rt60, length=1.2, bright=6000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    r = np.random.default_rng(seed); ir = r.normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2))   # unit energy BEFORE the top cut, so in-band gain stays about 0 dB
    ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0  # small pre-delay
    return ir


IR_HALL = make_ir(0.7)            # the hall, tiled floor
IR_FAR = make_ir(1.4, 2.0, 2500, 5)  # far, muffled world


def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)


class Bus:
    def __init__(self): self.L = np.zeros(N); self.R = np.zeros(N)
    def put(self, x, t, pan=0.0):  # pan -1 left .. +1 right, equal power
        i = int(round(t * SR)); x = x[: max(0, N - i)]
        a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_st(self, l, r, t):
        i = int(round(t * SR)); n = min(len(l), N - i)
        self.L[i:i + n] += l[:n]; self.R[i:i + n] += r[:n]
    def arr(self): return np.stack([self.L, self.R], 1)


# ---------- voice (reference level: active speech RMS -20 dBFS before the master) ----------
v = load("takes/line-e.wav")
v = hp(v, 80, 2)
act = v[np.abs(v) > 0.02 * np.abs(v).max()]
v = v / rms(act) * db(-20)
VPK = 20 * np.log10(np.abs(v).max())
voice = Bus()
voice.put(fade(v, 0.01, 0.03), T["voice_file_at"], 0.0)
voice.put(wet(np.pad(v, (0, SR)), IR_HALL, -19), T["voice_file_at"], 0.0)  # her hall, small wet, same as foley

# ---------- room beds: unlooped real recordings, slow drift, hum filtered ----------
beds = Bus()
L = END + TAIL + 0.1
room = load(S + "fs-635732_612689.mp3", 31.0, L)          # night apartment room, far city
room = notch(notch(hp(room, 130), 200), 300)
beds.put(fade(rms_to(room, -20 - 30) * drift(len(room), 2.5, 1.7, 1), 0.03, 0.05), 0.0, -0.1)
fan = load(S + "fs-803447_15375955.mp3", 6.0, L)          # ceiling fan, soft air
fan = notch(hp(fan, 160), 200)
beds.put(fade(rms_to(fan, -20 - 34) * drift(len(fan), 2.0, 1.3, 2), 0.03, 0.05), 0.0, 0.15)
lane_l = load(S + "fs-451946_612689.mp3", 18.2, L)        # far lane: crickets, a city far off, through the window
lane_r = load(S + "fs-451946_612689.mp3", 28.4, L)        # a second stretch, no owl, for width
lane_l, lane_r = lp(hp(lane_l, 200), 6500), lp(hp(lane_r, 200), 6500)
g = drift(len(lane_l), 3.0, 2.1, 3)
beds.put_st(fade(rms_to(lane_l, -20 - 37) * g, 0.03, 0.05) * 0.6, fade(rms_to(lane_r, -20 - 37) * g, 0.03, 0.05), 0.0)

# ---------- foley and story sounds ----------
fx = Bus()
def hit(x, t, pk, pan=0.0, roomg=-20, fi=0.002, fo=0.03):
    x = fade(peak_to(x, VPK + pk), fi, fo)
    fx.put(x, t, pan); fx.put(wet(np.pad(x, (0, SR)), IR_HALL, roomg), t, pan)

# BELL 1: two-tone ding-dong, close (above the door, frame right), its ring ducked under her name
bell = load(S + "fs-709948_3199363.mp3", 0.88, 1.72)   # ding transient about 0.02 s into this cut
bell = hp(bell, 150)
env = np.ones(len(bell)); a = int((T["voice_file_at"] + 0.06 - (T["bell1"] - 0.02)) * SR)  # duck from her first sound
env[a:] = np.interp(np.arange(len(bell) - a), [0, int(0.12 * SR), len(bell)], [1, db(-19), db(-21)])
hit(bell * env, T["bell1"] - 0.02, -2, 0.35, -16, 0.004, 0.25)

# chair pushed back as she rises (sliding wooden chair, under "Aayi beta")
ch = load(S + "fs-232932_4211564.mp3", 0.27, 0.85)
ch = bp(ch, 250, 7000)
hit(ch, T["chair_back"], -17, 0.1, -18, 0.04, 0.2)

# bare feet on tiles, two quick slaps (ceramic bare-feet run), varied
st = load(S + "fs-272084_4181170.mp3", 7.22, 0.22)
st2 = load(S + "fs-272084_4181170.mp3", 7.58, 0.22)
hit(shift(st, -0.6), T["step1"] - 0.03, -9, 0.25, -17, 0.002, 0.08)
hit(shift(st2, 0.5), T["step2"] - 0.03, -7.5, 0.3, -17, 0.002, 0.08)

# v2 the slip: her bare foot skids on the polished tiles, one short rising skin squeak (about 420 Hz, a real bare foot
# slipping on wet ceramic); the tub's low boom cut, a 20 % saturated copy so a phone hears its harmonics. Its peak
# (0.09 s into this cut) lands on the beat; it dies into the glasses. The chair is no longer touched: no screech, no settle.
sq = load(S + "fs-189678_3491884.mp3", 0.99, 0.22)
sq = lp(hp(sq, 260, 4), 7000, 2)
sq = sq + 0.20 * np.tanh(3 * sq / (np.abs(sq).max() + 1e-9)) * np.abs(sq).max()
hit(sq, T["slip"] - 0.09, -9, 0.15, -17, 0.006, 0.07)

# THE HERO: her glasses hit the tiles, bounce (metal frame), then skid toward us
gl = load(S + "fs-718600_13244981.mp3", 0.0, 0.58)
hit(gl, T["glasses"] - 0.04, -2.5, 0.12, -17, 0.001, 0.06)
sk = load(S + "fs-337755_1720410.mp3", 0.40, 0.50)
hit(hp(sk, 1500), T["skid"], -12, 0.04, -20, 0.03, 0.18)

# soft body thud behind (a real body on a floor), tail dropped, phone-readable harmonics via a saturated copy
th = load(S + "fs-181177_2417094.mp3", 1.14, 0.40)  # impact transient about 0.02 s in
th = lp(th, 3500, 2)
th = th + 0.25 * np.tanh(4 * th / (np.abs(th).max() + 1e-9)) * np.abs(th).max()
hit(th, T["impact"] - 0.02, -6, 0.18, -15, 0.003, 0.18)


# ---------- the stunned world: hard cut to muffled at H-04 ----------
clear = voice.arr() + beds.arr() + fx.arr()
muf = np.stack([lp(lp(clear[:, c], 420, 4), 900, 2) for c in (0, 1)], 1) * db(-3)
muf += np.stack([wet(muf[:, c], IR_FAR, -10) for c in (0, 1)], 1)
x = np.clip((np.arange(N) / SR - (T["cut_h04"] - 0.01)) / 0.02, 0, 1)[:, None]  # 2-frame crossfade on the cut
world = clear * np.cos(x * np.pi / 2) + muf * np.sin(x * np.pi / 2)

subj = Bus()
# BELL 2: the same bell, far away and muffled, as she hears it from the floor
b2 = load(S + "fs-709948_3199363.mp3", 0.88, 1.72)
b2 = lp(lp(b2, 650, 4), 1200, 2)
t2 = np.arange(len(b2)) / SR   # the dong strikes 0.55 s in; its ring dies fast so the HOLD after it is near silence
b2 = b2 * np.where(t2 < 0.70, 1.0, db(-38 * (t2 - 0.70) / 0.8))
b2 = fade(peak_to(b2, VPK - 15), 0.01, 0.3)
b2w = wet(np.pad(b2, (0, 2 * SR)), IR_FAR, -5)
subj.put(b2 * 0.7, T["bell2"], 0.3)      # a little direct
subj.put(b2w, T["bell2"], 0.3)           # mostly the far, smeared room
# a faint high ring in her ears: sine tinnitus moved up to about 5.6 kHz, slow in and slow decay
tn = load(S + "fs-455304_6229882.mp3", 1.0, 8.0)
tn = shift(tn, 24)[: int((END + TAIL - T["cut_h04"]) * SR)]
e = np.interp(np.arange(len(tn)) / SR, [0, 0.35, 1.8, 4.5, 99], [0, 1, 0.55, 0.25, 0.2])
tn = rms_to(tn, -20 - 33) * e
subj.put(fade(tn, 0.01, 0.2), T["cut_h04"], 0.0)

mix = world + subj.arr()

# ---------- stems ----------
def wav(name, a, sec=None):
    a = a[: int(sec * SR)] if sec else a
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", name], input=a.astype(np.float32).tobytes())

import os
os.makedirs("stems", exist_ok=True)
# master gain: voice stem integrated -14 LUFS (speech at the reel's level); limiter only catches peaks
wav("stems/_v.wav", voice.arr(), END)
I = float(subprocess.run(["ffmpeg", "-i", "stems/_v.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True,
                         text=True).stderr.split("I:")[-1].split("LUFS")[0])
G = -14.0 - I
for nm, a in [("voice", voice.arr()), ("beds", beds.arr()), ("fx", fx.arr()), ("subjective", subj.arr())]:
    wav(f"stems/{nm}.wav", a * db(G), END)
os.remove("stems/_v.wav")
# end edge: the hook file stops at END with a short fade so it has no click; H-tail-room.wav carries on from END
out = mix.copy(); k = int(0.08 * SR); e0 = int(END * SR)
out[e0 - k:e0] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 2
wav("_pre.wav", out * db(G), END)
wav("_tail.wav", mix[e0 - int(0.5 * SR):] * db(G))
lim = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000"  # -1.9 dBFS ceiling
for src, dst in [("_pre.wav", "H-mix.wav"), ("_tail.wav", "H-tail-room.wav")]:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", lim, "-c:a", "pcm_s24le", dst])
    os.remove(src)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "H-mix.wav", "-c:a", "libmp3lame", "-b:a", "256k", "H-mix.mp3"])

# ---------- timing.json ----------
vf = T["voice_file_at"]
timing = {
    "scene": "Darwaza H (hook)", "total": END, "sample_rate": SR, "master_gain_db": round(G, 2),
    "file": "H-mix.wav", "tail_for_join": {"file": "H-tail-room.wav", "starts_at": END - 0.5,
                                           "note": "muffled room from 5.5 s on, 4.5 s long; crossfade S1 in over it"},
    "lines": [{"id": "H-mummy", "speaker": "MUMMY", "text": "Sourabh? Aayi beta, aayi!", "file": "takes/line-e.wav",
               "take": "E", "file_placed_at": vf, "start": round(vf + 0.12, 2), "end": round(vf + 2.86, 2),
               "words": [{"w": "Sourabh?", "s": round(vf + 0.12, 2), "e": round(vf + 0.64, 2)},
                         {"w": "(gasp, rising)", "s": round(vf + 1.00, 2), "e": round(vf + 1.28, 2)},
                         {"w": "Aayi", "s": round(vf + 1.52, 2), "e": round(vf + 1.86, 2)},
                         {"w": "beta,", "s": round(vf + 1.88, 2), "e": round(vf + 2.24, 2)},
                         {"w": "aayi!", "s": round(vf + 2.36, 2), "e": round(vf + 2.86, 2)}]}],
    "beats": {"bell1": T["bell1"], "dong": round(T["bell1"] + 0.50, 2), "chair_back": T["chair_back"],
              "cut_h02_run": T["cut_h02"], "step1": T["step1"], "step2": T["step2"], "slip": T["slip"],
              "cut_h03": T["cut_h03"], "glasses_hit": T["glasses"], "glasses_skid": T["skid"],
              "impact_thud": T["impact"], "cut_h04_muffle": T["cut_h04"],
              "bell2": T["bell2"], "end": END},
    "cuts_planned_from_audio": {"H-01": [0.0, T["cut_h02"]], "H-02": [T["cut_h02"], T["cut_h03"]],
                                "H-03": [T["cut_h03"], T["cut_h04"]], "H-04": [T["cut_h04"], END]},
}
json.dump(timing, open("timing.json", "w"), indent=1)
print("master gain", round(G, 2), "dB; wrote H-mix.wav, H-mix.mp3, H-tail-room.wav, stems/, timing.json")
