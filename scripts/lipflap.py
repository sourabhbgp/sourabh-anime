"""Anime-style lip flap: voice loudness per frame -> mouth state 0..3 (closed, half, open, wide).

Usage: python scripts/lipflap.py <voice.wav> [fps] [--cap START END MAX]... > states.json
  --cap: limit the mouth to MAX between START and END seconds (a hum "hmm" is lips nearly closed).
Rules: open on syllable peaks, half in the dips between them; never open longer than 4 frames; hold each shape at least two
frames; closed in pauses; the mouth leads the sound by one frame.
"""
import json, subprocess, sys
import numpy as np

args = sys.argv[1:]
caps = []
while "--cap" in args:
    i = args.index("--cap")
    caps.append(tuple(float(x) for x in args[i + 1:i + 4]))
    del args[i:i + 4]
wav, fps = args[0], int(args[1]) if len(args) > 1 else 30
sr = 16000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.float32)
hop = sr // fps
n = int(np.ceil(len(a) / hop))
rms = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
db = 20 * np.log10(rms)
top = np.percentile(db, 97)
lvl = np.clip((db - (top - 30)) / 30, 0, 1)          # 0 at 30 dB under the loud peaks, 1 at the peaks

speech = lvl > 0.28                                    # voice present
W = 5                                                  # about a syllable either side
states = []
for i, x in enumerate(lvl):
    if not speech[i]:
        states.append(0); continue
    rel = x / max(lvl[max(0, i - W):i + W + 1].max(), 1e-6)   # dips between syllables
    if rel < 0.6: states.append(1)
    elif rel < 0.9 or x < 0.8: states.append(2)
    else: states.append(3)

run = 0                                                # anime flap: never hold open longer than 4 frames
for i in range(len(states)):
    run = run + 1 if states[i] >= 2 and i and states[i - 1] >= 2 else (1 if states[i] >= 2 else 0)
    if run > 4:
        states[i] = 1; run = 0

out, i = [], 0                                         # hold each shape at least two frames
while i < len(states):
    out += [states[i]] * 2
    i += 2
out = out[:len(states)]
out = out[1:] + [0]                                    # one frame ahead of the sound
for a0, a1, mx in caps:
    for f in range(int(a0 * fps), min(len(out), int(a1 * fps))):
        out[f] = min(out[f], int(mx))
json.dump({"fps": fps, "states": out}, sys.stdout)
