# The doctor's gate: music stem levels (dBFS RMS per 400 ms, left channel) across S4's last 3 s -> S5 v3 -> S6's first 5.5 s,
# against the cue sheet (deltas from S4's end level). Builds the JOIN stems first. Run from P2:
#   /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s5/levels_v3.py
import json, subprocess, sys, numpy as np
SR = 48000; PY = sys.executable
for cmd in (["video-p2/s4/music.py", "23.30"], ["video-p2/s5/music_v3.py", "21.10"], ["video-p2/s6/music.py", "9.20"]):
    subprocess.run([PY] + cmd, env={**__import__("os").environ, "JOIN": "1"}, check=True, capture_output=True)
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", "pan=mono|c0=c0", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float64)
s4, s5, s6 = rd("video-p2/s4/music-join.wav"), rd("video-p2/s5/music-join-v3.wav"), rd("video-p2/s6/music-join.wav")[int(0.005 * SR):]
x = np.concatenate([s4[-3 * SR:], s5, s6[:int(5.6 * SR)]]); t0 = -3.0
L4 = json.load(open("video-p2/s5/s5-end-v3.json"))["S4_end_level_db"]
TG = [(0.0, 0.0), (1.00, 0.0), (1.57, -5.0), (7.76, -5.0), (8.40, -4.0), (13.50, -4.0), (15.90, 1.0), (21.10, 1.0)]
def tgt(t):
    if t < 0: return 0.0
    if t > 21.10: return 1.0 - 3.0 * min(1, (t - 21.10) / 4.10)
    for (a, da), (b, db) in zip(TG[:-1], TG[1:]):
        if a <= t <= b: return da + (db - da) * (1 - np.cos(np.pi * (t - a) / max(b - a, 1e-9))) / 2
h = int(0.4 * SR); rows = []
for i in range(len(x) // h):
    tt = t0 + i * 0.4; l = 20 * np.log10(np.sqrt(np.mean(x[i * h:(i + 1) * h] ** 2)) + 1e-9)
    tag = "S4" if tt < 0 else ("S5" if tt < 21.10 else "S6")
    rows.append(f"{tag} {tt if tt < 21.10 else tt - 21.10:6.1f}  {l:6.1f}  target {L4 + tgt(tt + 0.2):6.1f}  {l - (L4 + tgt(tt + 0.2)):+5.1f}")
print(f"S4 end level (1.5 s RMS) {L4:.1f} dBFS"); print("\n".join(rows))
