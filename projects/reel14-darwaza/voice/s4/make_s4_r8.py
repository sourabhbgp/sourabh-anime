"""Reel 14 Darwaza, scene 4 voice r8 (VOICE-R8-S4-BRIEF.md, 2026-12-05). The old make_s4.py stays as it was.

Run from this folder:  ../../../../.venv-voice/bin/python make_s4_r8.py [take]   (take: e = pick, default; b = 2nd)
Sourabh: "daanto mat" in scene 4 repeated scene 3's "Jab tak daantogi nahi" right after it, so the phone half changes.
APPROVED new line: [BETA, happy, fast] "Mummy! Pahunch gaya! Aur haan, khaana bhi kha liya!"
  Part A "Mummy! Pahunch gaya!" DIRECT at the airport: the APPROVED cut (04-beta-pahunch-gaya.wav, take s04-a) is kept
    unchanged, so the shot 2 lip flap (f186-233) keeps its timing.
  Part B "Aur haan, khaana bhi kha liya!" PHONE voice in her shot: from the new take (beats/s04r8-<take>/, recorded
    clean with scripts/take.py, scenes/s04-r8.txt or s04-r8-tease.txt, cast base.json, eleven_v4, stability 0.0),
    same band-limit and crunch as before.
Timing: the phone line ENDS where "daanto mat!" ended (11.75 s), so her smile dissolve (03a > 03b, f332-343), the
4.0 s hold and the scene length (15.75 s) are unchanged; only the phone line's start moves.
Same beds as make_s4.py. No ElevenLabs calls. Writes 04-beta-r8-<take>.wav, and scene4-voice-r8.wav + s4-r8.json
for the pick (scene4-voice-r8-<take>.wav + s4-r8-<take>.json for any other take).
"""

import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = "../"
S4, S3, HK = "../../sound/s4/src/", "../../sound/s3/src/", "../../sound/hook/src/"
FPS = 30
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
    x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def env20(x):
    h = int(0.01 * SR); n = len(x) // h
    return np.array([20 * np.log10(rms(x[i * h:(i + 1) * h])) for i in range(n)])
def bounds(x, thr=-45):
    e = env20(x); on = np.where(e > thr)[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
def phrases(x, thr=-40, min_gap=0.12):
    e = env20(x) > thr; runs = []; i = 0; n = len(e)
    while i < n:
        if e[i]:
            j = i
            while j < n and e[j]: j += 1
            if runs and i * 0.01 - runs[-1][1] < min_gap: runs[-1][1] = j * 0.01
            else: runs.append([i * 0.01, j * 0.01])
            i = j
        else: i += 1
    return [[round(a, 2), round(b, 2)] for a, b in runs if b - a > 0.05]
def f0(x):
    h, w = int(0.01 * SR), int(0.04 * SR); out = []
    for i in range(0, len(x) - w, h):
        fr = x[i:i + w] - x[i:i + w].mean()
        if rms(fr) < 0.01: out.append(np.nan); continue
        ac = np.correlate(fr, fr, "full")[w - 1:]; lo, hi = SR // 600, SR // 70
        k = lo + np.argmax(ac[lo:hi]); out.append(SR / k if ac[k] / ac[0] > 0.5 else np.nan)
    return np.array(out)


import sys
TAKE = sys.argv[1] if len(sys.argv) > 1 else "e"
PICK = "e"
SFX = "" if TAKE == PICK else "-" + TAKE
TAKES = {"b": "scenes/s04-r8.txt, plain [happy]", "e": "scenes/s04-r8-tease.txt, [happy] + inline [teasing] on 'Aur haan'"}

# part A: the approved cut, unchanged (same split point as make_s4.py: the gap after "gaya!")
old = json.load(open("s4.json"))["04-beta-pahunch-gaya"]
Y = load("04-beta-pahunch-gaya.wav"); PRE = old["handle_pre"]; PHA = old["measure"]["phrases_s"]
SPLIT = (PHA[1][1] + PHA[2][0]) / 2
A = fade(Y[:int((PRE + SPLIT) * SR)], 0.002, 0.04)
ref = rms(Y[int(PRE * SR):int((PRE + old["speech"]) * SR)])

# part B: the new take's second half, cut in its own gap after "gaya!", with handles
BID = "04-beta-pahunch-gaya"
x = load(f"../beats/s04r8-{TAKE}/{BID}.wav")
on, off = bounds(x); m = x[int(on * SR):int(off * SR)]; PH = phrases(m)
assert len(PH) == 4, PH                          # Mummy! | Pahunch gaya! | Aur haan, | khaana bhi kha liya!
b0 = on + (PH[1][1] + PH[2][0]) / 2; pre = on + PH[2][0] - b0
B = fade(x[int(b0 * SR):int(min(len(x) / SR, off + 0.18) * SR)], 0.03, 0.06)
B = B / rms(x[int((on + PH[2][0]) * SR):int(off * SR)]) * ref     # same level as the old phone half
save(f"04-beta-r8-{TAKE}.wav", B)
blen = PH[3][1] - PH[2][0]
F = f0(m[int(PH[2][0] * SR):int(PH[3][1] * SR)])

# ---- scene 4 layout (PLAN-scene4.md, scene clock): as make_s4.py up to cut3, then the phone line END is anchored ----
T = {}
T["plane_in"] = 0.00
T["flight"] = 4.00
T["cut2"] = T["flight"] + 1.20
T["L"] = T["cut2"] + 1.00
T["gaya_end"] = T["L"] + PHA[1][1]
T["cut3"] = T["gaya_end"] + 0.90
OLD_PHONE_END = T["cut3"] + 1.20 + (PHA[3][1] - PHA[2][0])   # where "daanto mat!" ended (11.75)
T["phone_end"] = OLD_PHONE_END                    # "...kha liya!" ends here: her smile dissolve lands on it
T["aur"] = T["phone_end"] - blen                  # "Aur haan," starts
T["khaana"] = T["aur"] + PH[3][0] - PH[2][0]      # "khaana bhi kha liya!" starts
T["smile_peak"] = T["phone_end"] - 0.40
T["end"] = T["phone_end"] + 4.00
T = {k: round(v, 2) for k, v in T.items()}
N = int((T["end"] + 0.4) * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
def lvl(x, rel): return x / rms(x) * ref * db(rel)
def gate(x, t0, t1, ramp=0.03, start=0.0):
    tt = np.arange(len(x)) / SR + start
    g = np.clip((tt - t0) / ramp + 1, 0, 1) * np.clip((t1 - tt) / ramp + 1, 0, 1)
    return x * g

put(A, T["L"] - PRE)
phone = np.tanh(2.2 * lp(hp(B, 320, 4), 3300, 4) / np.abs(B).max()) * np.abs(B).max() * db(-1.5)
put(phone, T["aur"] - pre)

# shot 1: dusk lane (birds settling, far traffic), a jet high overhead, right to left
dusk = lvl(hp(load(HK + "fs-562250_2674794.mp3", 20.0, T["cut2"] + 0.5), 150), -30)
put(fade(gate(dusk, -1, T["flight"] + 0.35, ramp=0.7), 0.3, 0.05), 0.0)          # the lane goes with the dissolve
jet = lvl(lp(hp(load(S4 + "fs-348595_1857065.mp3", 24.5, T["cut2"] + 0.6), 80), 6000), -16)
jet = jet * db(np.interp(np.arange(len(jet)) / SR, [0, 2.0, 3.2, T["flight"], T["cut2"]], [-10, 0, 1, -2, -5]))
put(fade(gate(jet, -1, T["cut2"], ramp=0.03), 0.4, 0.02), 0.0)   # shot 1b: the jet carries on above the clouds, cut hard on the gust

# shot 2: snow hush and wind, the airport front far off (traffic, doors, no readable words), his trolley stopping
snow = lvl(hp(load(S4 + "fs-90898_1487235.mp3", 2.0, T["cut3"] - T["cut2"] + 0.2), 120), -22)
put(gate(snow, T["cut2"], T["cut3"], ramp=0.02, start=T["cut2"]), T["cut2"])
apt = lvl(lp(hp(load(S4 + "fs-843280_13282723.mp3", 186.0, T["cut3"] - T["cut2"] + 0.2), 150), 2500), -26)
put(gate(apt, T["cut2"], T["cut3"], ramp=0.02, start=T["cut2"]), T["cut2"])
sc = load(S3 + "fs-423707_8455865.mp3")
roll = fade(lp(sc[int(7.5 * SR):int(8.3 * SR)], 3000), 0.02, 0.3)
put(lvl(roll, -18) * np.linspace(1, db(-8), len(roll)), T["cut2"] + 0.05)        # he wheels out and stops

# shot 3: her hall in the morning: ceiling fan, sparrows outside the window, quiet
fan = lvl(hp(load(S4 + "fs-803447_15375955.mp3", 6.0, T["end"] - T["cut3"] + 0.5), 60), -30)
put(fade(gate(fan, T["cut3"], 99, ramp=0.02, start=T["cut3"]), 0.02, 0.4), T["cut3"])
spar = lvl(hp(load(S3 + "fs-223659_525245.mp3", 10.0, T["end"] - T["cut3"] + 0.5), 1500), -32)
put(fade(gate(spar, T["cut3"], 99, ramp=0.02, start=T["cut3"]), 0.02, 0.4), T["cut3"])

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.3, 0.4)
save(f"scene4-voice-r8{SFX}.wav", out)
fr = {k: int(round(v * FPS)) for k, v in T.items()}
info = {"line": "Mummy! Pahunch gaya! Aur haan, khaana bhi kha liya!",
        "part_A": dict(text="Mummy! Pahunch gaya!", file="04-beta-pahunch-gaya.wav (approved, take s04-a, unchanged)",
                       direct_at=T["L"], lip_flap_frames="f186-233 unchanged"),
        "part_B": dict(text="Aur haan, khaana bhi kha liya!", take=f"s04r8-{TAKE}", recorded=TAKES[TAKE],
                       file=f"04-beta-r8-{TAKE}.wav", length_s=round(blen, 2),
                       old_length_s=round(PHA[3][1] - PHA[2][0], 2),
                       phrases_in_take_s=[PH[2], PH[3]], f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])]),
        "phone_line": dict(start=T["aur"], end=T["phone_end"], start_frame=fr["aur"], end_frame=fr["phone_end"],
                           aur_haan=[T["aur"], round(T["aur"] + PH[2][1] - PH[2][0], 2)],
                           khaana_bhi_kha_liya=[T["khaana"], T["phone_end"]],
                           old=dict(start=round(T["cut3"] + 1.20, 2), end=T["phone_end"], start_frame=int(round((T["cut3"] + 1.20) * FPS)), end_frame=fr["phone_end"])),
        "layout": dict(times=T, frames_30fps=fr, length=round(N / SR, 2),
                       voice="A direct (dry) at the airport (approved cut); B phone (320-3300 Hz, light saturation, -1.5 dB) in her shot; B ends where the old line ended",
                       video_note="video frames unchanged: 03c f260-295, 03a from the phone line, 03a>03b dissolve f332-343 now on 'kha liya!', hold to f472",
                       sounds="same beds as s4.json (Freesound CC0)")}
json.dump(info, open(f"s4-r8{SFX}.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info, indent=1, ensure_ascii=False))
