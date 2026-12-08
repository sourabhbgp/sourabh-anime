"""Reel 14 Darwaza, scene 6 r3 (Sourabh 2026-12-05 12:55): the hook echo + the OLD hook v7c outside shots. No new lines.

Run from this folder:  ../../../../.venv-voice/bin/python make_s6_r3.py   -> scene6-voice-r3.wav + s6-r3.json
  0.000-2.900  the current short hook's own mix (sound/hook/hook-short-r2.wav 0-2.9: bell, "aa rahi hoon!", slap,
               catch, gasp, THUD, muffled bell, the giggle through the door from 2.70 = the J-cut into H6)
  2.900-7.200  hook v7c's own mix (sound/hook/hook-v2.wav 4.900-9.200 = v7c frames 147-275: the SNAP, the boys'
               laughter, "Aa rahi hai! Bhaag, bhaag!", the bell stopping dead on the H7 lift, the chappals, the lane)
Scene 7 cuts back to S1-H9fa at 7.200. A rough layout for timing; the final mix is the sound agent's.
"""
import json, subprocess
import numpy as np
SR = 48000
def load(f, s, d):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s), "-t", str(d), "-i", f, "-ac", "2", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).astype(np.float64)
H = "../../sound/hook/"
a = load(H + "hook-short-r2.wav", 0.0, 2.9)
b = load(H + "hook-v2.wav", 4.9, 4.3)
n = int(0.004 * SR); a[-n:] *= np.linspace(1, 0, n)[:, None]; b[:n] *= np.linspace(0, 1, n)[:, None]
out = np.concatenate([a[:int(2.9 * SR)], b[:int(4.3 * SR)]])
import soundfile as sf; sf.write("scene6-voice-r3.wav", out.astype(np.float32), SR, subtype="PCM_24")
FPS = 30
info = dict(version="scene 6 r3: hook echo + hook v7c H6-H8 (Sourabh 2026-12-05 12:55)", length=round(len(out) / SR, 3),
            frames=216, segments=[
              dict(src="sound/hook/hook-short-r2.wav", src_s=[0.0, 2.9], scene_f=[0, 86],
                   picture="short hook r3 frames 0-46 as built, S1-H5 47-62 (thud), S1-H9fa-w 63-86"),
              dict(src="sound/hook/hook-v2.wav", src_s=[4.9, 9.2], scene_f=[87, 215],
                   picture="hook-v7c.mp4 frames 147-275 as built: H6 87-163, H7 164-185, H8 186-215")],
            scene_times=dict(cut_out_snap=2.9, boy_words=[2.9 + 0.37, 2.9 + 2.51], bell_stop_lift=2.9 + 2.61,
                             run=2.9 + 2.73, h7=164 / FPS, h8=186 / FPS, end=7.2))
json.dump(info, open("s6-r3.json", "w"), indent=1)
print(info["length"])
