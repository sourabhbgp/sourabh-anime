"""Reel 14 Darwaza, scene 6 sound r9 (BUILD-R9-BRIEF.md, 2026-12-05), plan director/PLAN-scene6.md r3,
layout voice/s6/s6-r3.json (make_s6_r3.py). No new sound: each part keeps its own approved mix.
  0.000-2.900  the hook echo = the reel's own hook stems (sound/hook/stems/r6: bell, beds, fx, voice), file 0-2.9:
               bell, "aa rahi hoon!", slap, catch, gasp, THUD, the muffled bell, the giggle through the door from 2.70
  2.900-7.200  hook v7c's own mix (sound/hook/hook-v2.wav 4.900-9.200 = v7c frames 147-275): the SNAP, laughter,
               "Aa rahi hai! Bhaag, bhaag!", the bell stopping dead on the lift, the chappals, the lane; cut dead at
               7.200 (scene 7 cuts back to the floor into silence).
v7c is a finished mix: it is levelled to the hook r6 master (same integrated loudness of the two whole files), then
written at the hook's pre-master level, so the reel mix's hook gain (4.3 dB) puts both where the reel hook sits.
4 ms joins at 2.900 (the snap is a hard cut in v7c too). No music in scene 6 (as the hook).
Run from this folder: ../../../../.venv-voice/bin/python mix_s6_r9.py   Writes stems/r9/, scene6-r9.json.
"""
import json, os, subprocess
import numpy as np
import soundfile as sf

SR, FPS = 48000, 30
HK = "../hook/"
CUT, END = 2.9, 7.2
JH = json.load(open(HK + "hook-r6.json"))
def lufs(path, ss=None, t=None):
    a = (["-ss", str(ss), "-t", str(t)] if ss is not None else [])
    r = subprocess.run(["ffmpeg", "-nostats"] + a + ["-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0])
def rd(p):
    x, sr = sf.read(p, always_2d=True); assert sr == SR, p; return x
N = int(round(END * SR)); nc = int(round(CUT * SR)); r4 = int(0.004 * SR)
def cutout(x):
    y = np.zeros((N, 2)); n = min(nc, len(x)); y[:n] = x[:n]
    y[nc - r4:nc] *= np.linspace(1, 0, r4)[:, None]; return y
voice = cutout(rd(HK + "stems/r6/voice.wav"))
scene = sum(cutout(rd(HK + f"stems/r6/{k}.wav")) for k in ("bell", "beds", "fx"))
I_r6, I_v2 = lufs(HK + "hook-r6.wav"), lufs(HK + "hook-v2.wav")
g = 10 ** ((I_r6 - I_v2 - JH["master_db"]) / 20)                 # v7c at the hook r6 master's loudness, pre-master
v2 = rd(HK + "hook-v2.wav")[int(4.9 * SR):int(4.9 * SR) + N - nc] * g
v2[:r4] *= np.linspace(0, 1, r4)[:, None]
outside = np.zeros((N, 2)); outside[nc:nc + len(v2)] = v2
os.makedirs("stems/r9", exist_ok=True)
for k, a in (("hook-voice", voice), ("hook-scene", scene), ("outside", outside)):
    sf.write(f"stems/r9/{k}.wav", a, SR, subtype="FLOAT")
J6 = json.load(open("../../voice/s6/s6-r3.json"))
meta = dict(version="scene 6 r9 (BUILD-R9-BRIEF.md)", length_s=END, frames=216, cut_s=CUT,
            hook_master_db=JH["master_db"], lufs_hook_r6=I_r6, lufs_hook_v2=I_v2, v7c_gain_db=round(20 * np.log10(g), 2),
            times=dict(J6["scene_times"], words=JH["sounds"]["words"], thud=JH["sounds"]["thud"]),
            lines=[dict(key="s6 hook", text="aa rahi hoon!", at=JH["lines"][0]["words"][0], end=JH["lines"][0]["words"][1]),
                   dict(key="s6 boy", text="Aa rahi hai! Bhaag, bhaag!", at=J6["scene_times"]["boy_words"][0],
                        end=J6["scene_times"]["boy_words"][1])],
            files=dict(stems={k: f"stems/r9/{k}.wav" for k in ("hook-voice", "hook-scene", "outside")}),
            note="stems at the hook's pre-master level: the reel mix adds them at the hook gain, no glue (as the hook)")
json.dump(meta, open("scene6-r9.json", "w"), indent=1)
print(meta)
