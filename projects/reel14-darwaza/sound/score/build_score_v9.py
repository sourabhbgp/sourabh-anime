"""Reel 14 Darwaza score v9 (BUILD-R12-BRIEF.md, reviews/r11/qa-audio.md #5 #6 #7 #8, blind judge 1): the r11 music
as mixed (sound/r11/stems/music.wav = score v8, its ducks and gain, the r11 clock) with these changes, then cut to the
r12 clock (the hook's white-out is 0.533 s shorter: video/r12/build_r12.py; the same two 0.267 s windows as the
voice and scene stems, each inside a quiet stretch of the music, 60 ms equal-power joins):
- #5 "Haan haan, tum kaam karo...": the music 6 dB down 57.8-62.8 (0.3 s ramps), so it sits 15 dB+ under her.
- #6 "...Aapki Maa raah dekh rahi hogi": 6 dB dip 153.4-154.7 so the bansuri attack does not step on "raah dekh".
- #7 the two peaks (her 05c face at 39.5, the last picture 156-161) capped 6 dB under speech level (400 ms RMS).
- #8 the exit before the hook echo starts at 65.3 and reaches -40 dB at 67.6 (no 0.8 s cut-out).
- judge 1 (carry the melody through the doorway, 120-150 s, under the voices, never over "aap kaun"): a very soft
  tanpura drone on Sa and Pa (E, the alap's key), 30 dB under speech, in at 120.0, out before "Ji... aap kaun?"
  (127.23), back after it (129.3), then handing over to the score's own entry on the sob (147.4).
Writes score_v9.wav (r12 clock, at the final mix gain: it is the music stem) and score_v9.json.
Run (repo root): .venv-voice/bin/python projects/reel14-darwaza/sound/score/build_score_v9.py
"""
import json
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

P = Path("projects/reel14-darwaza/sound")
SR = 48000
J11 = json.load(open(P / "r11/reel-r11.json"))
SPEECH = J11["speech_rms_db"]
mus, sr = sf.read(P / "r11/stems/music.wav", always_2d=True); assert sr == SR
N = len(mus); t = np.arange(N) / SR


def db(g): return 10 ** (np.asarray(g) / 20)


def ramp_env(a, b, depth, r=0.3):
    """depth dB between a and b, raised-cosine ramps of r s outside"""
    e = np.zeros(N)
    up = np.clip((t - (a - r)) / r, 0, 1); dn = np.clip(((b + r) - t) / r, 0, 1)
    w = np.minimum(up, dn)
    return depth * (0.5 - 0.5 * np.cos(np.pi * w))


env = ramp_env(57.8, 62.8, -6.0) + ramp_env(153.4, 154.7, -6.0, 0.25)
# #8: the exit before the hook echo
u = np.clip((t - 65.3) / (67.6 - 65.3), 0, 1)
fade = -40.0 * (0.5 - 0.5 * np.cos(np.pi * u))
back = np.clip((t - 70.0) / 0.5, 0, 1)
env += fade * (1 - back)
m = mus * db(env)[:, None]

# #7: cap the two peaks at speech - 6 dB (400 ms RMS), smoothed
cap = SPEECH - 6.0
mm = m.mean(1); h = int(0.4 * SR)
rms = np.sqrt(np.convolve(mm ** 2, np.ones(h) / h, "same")) + 1e-9
over = 20 * np.log10(rms) - cap
zone = ((t > 37.5) & (t < 42.5)) | ((t > 155.0) & (t < 162.5))
red = np.where(zone & (over > 0), -over, 0.0)
k = int(0.5 * SR); red = np.convolve(red, np.hanning(k) / np.hanning(k).sum(), "same")
red = np.minimum(red, 0)
m = m * db(red)[:, None]

# judge 1: a very soft tanpura drone 120-147 (Pa, Sa, Sa, low Sa), never over "aap kaun"
rng = np.random.default_rng(9)
SA = 164.81                                                   # E3
strings = [SA * 1.5 / 2, SA, SA, SA / 2]                      # Pa (B2), Sa, Sa, low Sa (E2)
dr = np.zeros(N)
T0, T1 = 119.0, 149.5
cyc, tk, i = 1.25, T0, 0
L = int(3.2 * SR); tt = np.arange(L) / SR
while tk < T1:
    f0 = strings[i % 4] * (1 + rng.normal(0, 0.0008))
    sig = np.zeros(L)
    for n in range(1, 14):                                    # rich, buzzing (jawari-like) harmonics, slow decay
        a = (1.0 / n ** 0.75) * (1 + 0.6 * np.sin(2 * np.pi * 0.7 * tt + n))
        sig += a * np.sin(2 * np.pi * f0 * n * tt + rng.uniform(0, 6.28)) * np.exp(-tt * (0.9 + 0.12 * n))
    sig *= np.clip(tt / 0.012, 0, 1)
    j = int(tk * SR); e_ = min(N, j + L); dr[j:e_] += sig[: e_ - j]
    tk += cyc / 4 * (1 + rng.normal(0, 0.03)); i += 1
dr = sosfilt(butter(2, [70, 2500], "band", fs=SR, output="sos"), dr)
lines = {l["line"]: l for l in J11["lines"]}
ak = lines["s10 mummy-aap-kaun"]
g = np.clip((t - 120.0) / 1.5, 0, 1)
g *= np.clip(((ak["at"] - 0.25) - t) / 0.5, 0, 1) + np.clip((t - (ak["end"] + 0.05)) / 1.2, 0, 1)
g *= np.clip((148.6 - t) / 1.4, 0, 1)                         # hands over to the score's entry on the sob (147.4)
g = np.clip(g, 0, 1)
act = dr[(t > 121) & (t < 126)]
dr = dr / (np.sqrt(np.mean(act ** 2)) + 1e-12) * db(SPEECH - 30.0) * g
m = m + np.stack([dr * 0.97, dr], 1)

# cut to the r12 clock (the white-out windows)
WIN = [(5.45, 5.45 + 8 / 30), (6.45, 6.45 + 8 / 30)]
N12 = int(round((J11["frames"] - 16) / 30 * SR))
import sys
sys.path.insert(0, str(P / "../video/r11")); import edl11 as E  # noqa: E402
y = E.edl_audio(m, WIN, SR, N12, xf=0.06)                     # 60 ms equal-power join at each cut
sf.write(P / "score/score_v9.wav", y, SR, subtype="FLOAT")
json.dump(dict(version="score v9 (r12)", base="sound/r11/stems/music.wav (score v8 as mixed in r11)", clock="r12",
               speech_rms_db=SPEECH, changes=["-6 dB 57.8-62.8", "-6 dB 153.4-154.7", "fade 65.3 > -40 dB at 67.6",
                                              f"cap {cap:.1f} dB (400 ms RMS) 37.5-42.5 and 155-162.5 (r11 s)",
                                              "tanpura drone Sa/Pa E, speech-30 dB, 120.0-148.6 r11 s, out for 'aap kaun'"],
               cut_windows_r11=WIN, drone_rms_db=SPEECH - 30.0), open(P / "score/score_v9.json", "w"), indent=1)
print("score v9", len(y) / SR, "s; cap", cap)
