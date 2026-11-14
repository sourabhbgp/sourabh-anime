#!/usr/bin/env python3
"""Hook stems and reusable parts, ported from the posted hook recipe
(projects/everyday-ai-mummy-birthday-hi/video-v9c/hook/audio.py, read only: nothing is written there).

Every element of the posted hook is rendered on its own with the posted filter chain and gain, then:
  parts/hook-voice.wav   her call + his shout (hook time, 0 to 14.06 s, pre-limiter)
  parts/hook-sfx.wav     stir clinks, swell, clang + bounces, rewind, clock, simmer (pre-limiter)
  parts/swell.wav        the slow-motion swell alone (starts at its own 0 = the fall start)
  parts/clang.wav        the clang + its two slow bounces and ring (0 = the clang hit)
  parts/hook-null.txt    null test: stems summed through the posted bus chain vs the posted hook.wav
Measured: the posted hook.wav runs 0.148 s ahead of its timeline.json, so every hook event time in the film's
timeline.json is the posted time minus 0.148 (clang 8.412, not 8.56). The film master uses the posted hook.wav itself for 0 to 13.90 s; these stems are for the stems folder and reuse."""
import subprocess, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

H = os.path.join(OLD, "video-v9c/hook/")
V = os.path.join(OLD, "video-v9b/voice/voice-full-b.wav")
K = os.path.join(OLD, "media/sfx/make/kenney/kenney_impact-sounds/Audio/")
SFX = os.path.join(OLD, "media/sfx/")
G = 5.7
T = {"beta": 0.15, "aaj": 0.80, "shout": 2.66, "fall": 6.36, "clang": 8.56, "rewind": 11.06, "pause": 13.06, "end": 14.06}
src = {"beta": (54.28, 0.50), "aaj": (55.16, 1.94), "shout": (59.38, 2.50)}
N = int(T["end"] * SR)
P = os.path.join(AUDIO, "parts/")
os.makedirs(P, exist_ok=True)


def el(path, chain, gain):
    return decode(path, chain) * gain


def at(t):
    return round(t * 1000) / 1000.0     # the posted adelay is whole milliseconds


voice = np.zeros((N + SR, 2), np.float32)
sfx = np.zeros((N + SR, 2), np.float32)
for k, (s, d) in src.items():
    fade = "afade=t=out:st=%.3f:d=0.04" % (d - 0.04) if k == "aaj" else "afade=t=out:st=%.3f:d=0.08" % (d - 0.08)
    room = ",aecho=1.0:0.92:28|47:0.10|0.06" if k == "shout" else ""
    g = 10 ** ((G + (0.6 if k == "shout" else -0.8)) / 20)
    place(voice, el(V, f"atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,{fade}{room}", g), at(T[k]))

place(sfx, el(K + "impactMetal_light_002.ogg", "", 0.05), at(0.02))
place(sfx, el(K + "impactMetal_light_004.ogg", "", 0.04), at(0.55))
swell = el(K + "impactMetal_medium_001.ogg",
           "asetrate=48000*0.5,aresample=48000,aecho=0.8:0.9:400|700|1100:0.5|0.35|0.2,apad=pad_dur=2.5,atrim=0:2.25,areverse,afade=t=in:d=1.2,afade=t=out:st=2.05:d=0.2", 0.06)
place(sfx, swell, at(T["fall"]))
c1 = el(K + "impactMetal_medium_001.ogg", "asetrate=48000*0.62,aresample=48000,aecho=0.8:0.85:180|420|800:0.45|0.3|0.18", 1.6)
c2 = el(K + "impactMetal_light_000.ogg", "asetrate=48000*0.65,aresample=48000,aecho=0.8:0.8:250|600:0.35|0.2", 0.7)
c3 = el(K + "impactMetal_light_003.ogg", "asetrate=48000*0.65,aresample=48000,aecho=0.8:0.8:250|600:0.3|0.15", 0.38)
clang = np.zeros((int(2.5 * SR), 2), np.float32)
place(clang, c1, 0.0); place(clang, c2, 0.42); place(clang, c3, 0.80)
place(sfx, clang, at(T["clang"]))
for f, t, g, ch in [("clock-whir.mp3", 0.0, 0.30, "areverse,asetrate=48000*0.7,aresample=48000"),
                    ("swish-soft.mp3", 0.10, 0.50, "areverse,asetrate=48000*0.8,aresample=48000"),
                    ("clock-whir.mp3", 0.70, 0.35, ""),
                    ("clock-whir.mp3", 1.20, 0.40, "asetrate=48000*1.2,aresample=48000"),
                    ("swish-soft.mp3", 1.30, 0.55, "areverse"),
                    ("riser.mp3", 1.55, 0.30, "")]:
    place(sfx, el(SFX + f, ch, g), at(T["rewind"] + t))
place(sfx, el(SFX + "clock-tick.mp3", "atrim=0:1.0,afade=t=out:st=0.85:d=0.15", 0.30), at(T["pause"]))
# the posted simmer: brown noise, band-limited, wobble (lavfi source)
r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anoisesrc=color=brown:amplitude=0.6:duration=2.3:seed=7", "-af",
                    "aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=180,lowpass=f=1400,tremolo=f=6:d=0.7,"
                    "afade=t=in:d=0.6,afade=t=out:st=1.6:d=0.7,volume=0.025", "-ar", "48000", "-ac", "2", "-f", "f32le", "-"],
                   capture_output=True, check=True).stdout
simmer = np.frombuffer(r, np.float32).reshape(-1, 2)
place(sfx, simmer, at(T["clang"] + 1.2))

# The posted hook.wav runs 7104 samples (0.148 s) AHEAD of its own timeline.json (measured by cross-correlation on the
# voice, the clang and the rewind: the same lag on all three). The stems are shifted to match the posted audio.
LAG = 7104
voice, sfx = voice[LAG:LAG + N], sfx[LAG:LAG + N]
voice = np.concatenate([voice, np.zeros((N - len(voice), 2), np.float32)]); sfx = np.concatenate([sfx, np.zeros((N - len(sfx), 2), np.float32)])
write(P + "hook-voice.wav", voice, 32)
write(P + "hook-sfx.wav", sfx, 32)
write(P + "swell.wav", swell, 32)
write(P + "clang.wav", clang, 32)
write(P + "simmer-hook.wav", simmer, 32)

# null test: the posted bus chain on the stem sum vs the posted hook.wav
bus = filt(voice + sfx, "aresample=192000,alimiter=limit=0.84:attack=2:release=60:level=0,aresample=48000")
ref = decode(H + "hook.wav")[:N]
from scipy.signal import correlate
seg = slice(int(8.3 * SR), int(9.6 * SR))
lag = int(np.argmax(correlate(bus[seg, 0], ref[seg, 0], mode="full")) - (seg.stop - seg.start - 1))   # resampler latency
bus = bus[max(0, lag):max(0, lag) + N]
n = min(len(bus), len(ref))
d = bus[:n] - ref[:n]
rms = lambda a: 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
msg = (f"hook null test (stems through the posted bus chain, {lag} samples resampler latency removed): posted hook.wav RMS "
       f"{rms(ref):.1f} dBFS, ours {rms(bus[:n]):.1f} dBFS, difference {rms(d):.1f} dBFS = {rms(d) - rms(ref):.1f} dB under the hook\n")
open(P + "hook-null.txt", "w").write(msg)
print(msg, end="")
