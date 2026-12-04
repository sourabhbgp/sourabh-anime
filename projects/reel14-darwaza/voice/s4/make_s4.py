"""Reel 14 Darwaza, scene 4 voice cut + scene-4 voice layout (S4-PLAN-REFS-BRIEF.md, 2026-12-04).

Run from this folder:  ../../../../.venv-voice/bin/python make_s4.py
Cuts the one line of scene 4 from the first full recording (voice/dialogue-full.wav, beat 04-beta-pahunch-gaya, take
s04-a, recorded clean) with handles and fades, measures it, and lays the scene out on director/PLAN-scene4.md's times:
"Mummy! Pahunch gaya!" DIRECT at the airport (his face, lip flap), "Khaana bhi kha liya, daanto mat!" as a PHONE voice
in her shot (band-limited, a little crunch). Beds: dusk lane + a jet high overhead (shot 1), snow wind + the airport
front far off (shot 2), her hall in the morning (fan, sparrows outside) (shot 3). No ElevenLabs calls.
Writes 04-beta-pahunch-gaya.wav, scene4-voice.wav, s4.json here.
Sounds: Freesound CC0 HQ previews, in ../../sound/s4/src/, ../../sound/s3/src/, ../../sound/hook/src/ (ids in s4.json).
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

BID = "04-beta-pahunch-gaya"
b = {x["id"]: x for x in json.load(open(ROOT + "dialogue-full.json"))["beats"]}[BID]
x = load(ROOT + "dialogue-full.wav", b["start"], b["duration"])   # only this beat's window
on, off = bounds(x); pre, post = 0.08, 0.18
a, z = max(0, on - pre), min(len(x) / SR, off + post)
Y = fade(x[int(a * SR):int(z * SR)], 0.01, 0.06); PRE = on - a
save(BID + ".wav", Y)
sp = off - on
m = Y[int(PRE * SR):int((PRE + sp) * SR)]
PH = phrases(m); F = f0(m); talk = sum(q - p for p, q in PH); q4 = len(F) // 4
info = {BID: dict(file=BID + ".wav", text=b["text"], src="voice/dialogue-full.wav", take=b["take"],
                  src_from=round(b["start"] + a, 3), src_to=round(b["start"] + z, 3), handle_pre=round(PRE, 3),
                  length=round(len(Y) / SR, 3), speech=round(sp, 3),
                  measure=dict(phrases_s=PH, words=["Mummy!", "Pahunch gaya!", "Khaana bhi kha liya,", "daanto mat!"],
                               syl_per_s_talking=round(13 / talk, 2),
                               f0_p10_p50_p90=[int(v) for v in np.nanpercentile(F, [10, 50, 90])],
                               f0_first_q=int(np.nanmedian(F[:q4])), f0_last_q=int(np.nanmedian(F[-q4:]))))}

# ---- scene 4 layout (PLAN-scene4.md, scene clock) ----
# Pace (Sourabh 2026-12-04): reel 13 / Mummy ka Birthday pace, not 6 to 8 s: let it breathe, room for music.
# The take is split in its natural gap after "gaya!": part A direct at the airport, part B phone in her shot.
SPLIT = (PH[1][1] + PH[2][0]) / 2                  # in the gap "gaya! | Khaana", from the first word
T = {}
T["plane_in"] = 0.00
T["flight"] = 4.00                                 # the jet crosses and is gone: 4 s on her looking up; 0.7 s dissolve to shot 1b
T["cut2"] = T["flight"] + 1.20                     # shot 1b: the jet above the clouds, night to dawn (Sourabh 2026-12-05); hard cut on the gust
T["L"] = T["cut2"] + 1.00                          # he walks out, stops, looks up at the snow, then "Mummy!"
T["gaya_end"] = T["L"] + PH[1][1]
T["cut3"] = T["gaya_end"] + 0.90                   # his grin, breath white, snow: then cut to her
T["khaana"] = T["cut3"] + 1.20                     # her silent relief (shoulders drop, eyes fill) before the phone voice reaches us
T["mat_end"] = T["khaana"] + PH[3][1] - PH[2][0]
T["smile_peak"] = T["mat_end"] - 0.40              # her silent laugh on "daanto mat"
T["end"] = T["mat_end"] + 4.00                     # the long hold on her wet-eyed relief (Sourabh: slow, emotional, the music carries it)
T = {k: round(v, 2) for k, v in T.items()}
N = int((T["end"] + 0.4) * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
ref = rms(m)
def lvl(x, rel): return x / rms(x) * ref * db(rel)
def gate(x, t0, t1, ramp=0.03, start=0.0):
    """keep x only between t0 and t1 (scene clock; x starts at `start`), short ramps: hard cuts in picture"""
    tt = np.arange(len(x)) / SR + start
    g = np.clip((tt - t0) / ramp + 1, 0, 1) * np.clip((t1 - tt) / ramp + 1, 0, 1)
    return x * g

# voice: part A direct (dry) on his face; part B as a phone voice (320 to 3300 Hz, light saturation, 1.5 dB down)
k = int((PRE + SPLIT) * SR)
A = fade(Y[:k], 0.002, 0.04); B = fade(Y[k:], 0.03, 0.06)
phone = np.tanh(2.2 * lp(hp(B, 320, 4), 3300, 4) / np.abs(B).max()) * np.abs(B).max() * db(-1.5)
put(A, T["L"] - PRE)
put(phone, T["khaana"] - (PH[2][0] - SPLIT))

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
save("scene4-voice.wav", out)
info["layout"] = dict(times=T, frames_30fps={k: int(round(v * FPS)) for k, v in T.items()}, length=round(N / SR, 2),
                      voice="split in the gap after gaya: A direct (dry) at the airport, B phone (320-3300 Hz, light saturation, -1.5 dB) in her shot, 0.6 s after the cut",
                      sounds={"dusk lane": "fs-562250 (hook src)",
                              "jet overhead": "fs-348595 kingsrow 'PlaneFlyoverDistant'",
                              "snow + wind": "fs-90898 krnd 'snowing in Dresden-Heide'",
                              "airport front, far": "fs-843280 joeffl 'Airport, Exterior, Orlando International'",
                              "trolley stopping": "fs-423707 Aurelon 'Rolling suitcase 1' (s3 src)",
                              "hall fan": "fs-803447 Valerie-Vivegnis 'Ceiling fan in silent room'",
                              "sparrows outside": "fs-223659 Trautwein 'sparrows spring street' (s3 src)"},
                      note="all Freesound CC0; voice + rough sound layout for listening, not the final mix")
json.dump(info, open("s4.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info, indent=1, ensure_ascii=False))
