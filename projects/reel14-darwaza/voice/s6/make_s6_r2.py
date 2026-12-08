"""Reel 14 Darwaza, scene 6 r2: the hook's day from OUTSIDE (Sourabh 2026-12-05). No lines.

Run from this folder:  ../../../../.venv-voice/bin/python make_s6_r2.py
Writes scene6-voice-r2.wav + s6-r2.json (a rough layout for listening and for the builder; not the final mix).
  1. Hook echo (inside): the approved short hook's own audio, sound/hook/hook-short-r2.wav, 0.000 to 2.900 s
     (the chime, "aa rahi hoon!", slap, catch, gasp, THE THUD, the muffled bell on the floor), ending on S1-H9fa.
  2. Outside (from 2.900): the same chime (fs-709948, every 1.24 s) THROUGH the shut door, the dusk lane, stifled
     giggles; the THUD from inside, muffled through the door (the hook's thud recipe, low-passed); the giggles cut
     dead; the chime rings on over the boys' frozen silence; the chime stops 2.61 s after the thud (the hook's own
     gap: thud 1.567, stop 4.18); the finger click; their chappals running away; the lane.
The old r1 files (make_s6.py, scene6-voice.wav, s6.json, 06-*.wav) belong to the DROPPED scene 6 (both lines removed).
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
FPS = 30
HK = "../../sound/hook/"
SRC = HK + "src/"
def load(f, s=0.0, d=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(s)] + (["-t", str(d)] if d else []) + \
          ["-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
def save(f, x):
    import soundfile as sf; sf.write(f, x.astype(np.float32), SR, subtype="PCM_24")
def db(g): return 10 ** (g / 20)
def rms(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def fade(x, i=0.01, o=0.04):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def onset(x, thr_db=-30):
    e = np.abs(x); return int(np.argmax(e > e.max() * db(thr_db)))

HJ = json.load(open(HK + "hook-short-r2.json"))
HOOK_THUD, HOOK_STOP = HJ["sounds"]["thud"], HJ["bell"]["stop"]      # 1.567, 4.18
GAP_STOP = round(HOOK_STOP - HOOK_THUD, 3)                             # 2.613: thud -> chime stops
PERIOD = HJ["bell"]["period_s"]                                        # 1.24

# ---- timeline (scene 6 clock; frames at 30 fps) ----
T = {}
T["echo_H1"] = 0.0                     # r2b (Sourabh 12:40): the echo runs to the hook's END frame, fast
T["echo_H3"] = 17 / FPS                # hook frames 0-46 unchanged: H1b, H1c, H3a-c, F1, F12, F2
T["echo_H5"] = 47 / FPS                # 1.567: the THUD (hook's own), S1-H5 with its jolt, 16 frames
T["echo_H9fa"] = 63 / FPS              # 2.100: S1-H9fa-w, her on the floor (the hook's end frame), held 0.8 s
T["cut_out"] = 87 / FPS                # 2.900: HARD CUT OUTSIDE: S6-02, the small finger on the switch
T["cut_04a"] = 111 / FPS               # 3.700: S6-04a, the boys giggling (the overlap: same moment, outside)
T["thud"] = 129 / FPS                  # 4.300: THE THUD heard from outside (giggles cut dead)
T["swap_04d"] = 138 / FPS              # 4.600: S6-04d, heads to the door, scared (0.3 s reaction)
T["stop"] = round(T["thud"] + GAP_STOP, 3)            # 6.913: the chime stops (the hook's gap)
T["swap_04b"] = round(T["stop"] * FPS) / FPS          # f207: finger off, the big boys bolt
T["swap_04c"] = 219 / FPS              # 7.300: the small one runs, looking back
T["end"] = 250 / FPS                   # 8.333: cut to scene 7 (the SAME floor place, S1-H9fa's camera)
T = {k: round(v, 3) for k, v in T.items()}
N = int(T["end"] * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(round(at * SR))
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x

# 1. the hook echo: its own mix, frames 0-41, hard cut (5 ms) on the cut outside
hook = load(HK + "hook-short-r2.wav", 0.0, T["cut_out"])
ref = rms(hook[: int(T["cut_out"] * SR)])
put(fade(hook, 0.0, 0.005), 0.0)
def lvl(x, rel): return x / rms(x) * ref * db(rel)

# 2. outside: the same chime through the door, every 1.24 s, phase carried on from the hook (strike 2 at 2.48 s)
craw = load(SRC + "fs-709948_3199363.mp3")
c_on = onset(craw, -24); chime = fade(hp(craw[c_on:int(2.86 * SR)], 180), 0.001, 0.35)
door = lp(hp(chime, 220), 2600)
bell = np.zeros(N)
k = 0
while True:
    t = k * PERIOD
    if t >= T["stop"]: break
    if t + 2.9 > T["cut_out"]:
        i = int(t * SR); c = door[: N - i]; bell[i:i + len(c)] += c
    k += 1
tt = np.arange(N) / SR
g = np.clip((tt - T["cut_out"]) / 0.005, 0, 1) * np.clip((T["stop"] - tt) / 0.06 + 1, 0, 1)
bell = bell * g
put(lvl(bell[int(T["cut_out"] * SR):], -8) if rms(bell[int(T["cut_out"] * SR):]) > 0 else bell[:0], T["cut_out"])
# the finger leaving the switch, a dry click on the stop
click = load(SRC + "fs-348225_482507.mp3", 0.0, 0.14)
put(fade(lvl(lp(click, 6000), -22), 0.002, 0.03), T["stop"])

# the dusk lane, open (outside from the cut on)
lane = lvl(hp(load(SRC + "fs-689356_1661766.mp3", 30.0, T["end"] - T["cut_out"] + 0.2), 200, 4), -24)
put(fade(lane, 0.005, 0.05), T["cut_out"])

# stifled giggles (shots 02, 04a), cut dead on the thud
gig = load(SRC + "fs-371342_5302340.mp3", 1.20, 0.45)
put(fade(lvl(gig, -20), 0.01, 0.1), T["cut_out"] + 0.30)
gg = load(SRC + "fs-480702_2524442.mp3", 1.30, T["thud"] - T["cut_04a"] + 0.05)
gg = lvl(hp(gg, 300), -15)
gg = gg * np.clip((T["thud"] + 0.04 - (np.arange(len(gg)) / SR + T["cut_04a"])) / 0.04, 0, 1)
put(fade(gg, 0.05, 0.0), T["cut_04a"])

# THE THUD from inside, through the shut door: the hook's layers (forehead, body, floor bang), low-passed, dull
head = load(SRC + "fs-181177_2417094.mp3", 1.90, 0.40); body = load(SRC + "fs-181177_2417094.mp3", 1.00, 0.55)
bang = load(SRC + "fs-336490_5866833.mp3", 0.03, 0.35)
def tidy(x, d): return fade(x[max(0, onset(x) - int(0.002 * SR)):], 0.001, d)
head, body, bang = tidy(head, 0.12), tidy(lp(body, 900), 0.20), tidy(bang, 0.10)
L = max(len(head), len(body), len(bang)); th = np.zeros(L)
for x, w in [(head, 1.0), (body, 0.8), (bang, 0.9)]: th[:len(x)] += w * x / np.abs(x).max()
th = lp(lp(th, 700), 900)
put(fade(lvl(th, -2), 0.0005, 0.15), T["thud"])

# the boys' chappals: the big two at the stop, the small one a beat later, running away past camera
run = load(SRC + "fs-273100_4181170.mp3", 1.0, 1.5)
put(fade(lvl(run, -12) * np.linspace(1, db(-20), len(run)), 0.01, 0.4), T["swap_04b"])
run2 = load(SRC + "fs-273100_4181170.mp3", 11.0, T["end"] - T["swap_04c"])
put(fade(lvl(run2, -12) * np.linspace(1, db(-14), len(run2)), 0.01, 0.05), T["swap_04c"])

pk = np.abs(out).max()
if pk > db(-1): out *= db(-1) / pk
save("scene6-voice-r2.wav", out)
info = dict(version="scene 6 r2: the hook's day from outside (Sourabh 2026-12-05); no lines",
            times=T, frames_30fps={k: int(round(v * FPS)) for k, v in T.items()}, length=round(N / SR, 3),
            hook_echo=dict(src="sound/hook/hook-short-r2.wav", from_s=0.0, to_s=T["cut_out"],
                           frames="hook 0-46 as built (H1b 0, H1c 5, H3a 17, H3b 24, H3c-cm 31, F1 38, F12 42, F2 45), S1-H5 47-62 (thud), S1-H9fa-w 63-86"),
            matches_hook=dict(chime_period=PERIOD, thud_to_stop=GAP_STOP),
            conflict="the hook mix (mix_hook_short_r2.py) plays the boys' giggle through the door AFTER the thud "
                     "(giggle_muff 2.70 s, rising to ~4.5 s); scene 6 now cuts the giggles dead on the thud. "
                     "Fix in the hook mix (not touched here): drop or shorten giggle_muff.",
            sounds={"hook echo": "hook-short-r2.wav (the approved hook mix)",
                    "chime through the door": "fs-709948 Squidems (the hook's bell), every 1.24 s, HP 220 LP 2.6k",
                    "finger click": "fs-348225 tbrook", "dusk lane": "fs-689356 felix.blume",
                    "giggles": "fs-371342 Iamgiorgio, fs-480702 craigsmith",
                    "thud through the door": "fs-181177 jmdh + fs-336490 Faulkin (the hook's layers), LP 700/900",
                    "chappals running": "fs-273100 sturmankin"},
            note="all Freesound CC0; rough layout for listening and timing, not the final mix")
json.dump(info, open("s6-r2.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info["times"]), info["length"])
