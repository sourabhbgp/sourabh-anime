"""Reel 14 Darwaza, scene 8 voice layout (S8-PLAN-REFS-BRIEF.md, 2026-12-08).

Run from this folder:  ../../../../.venv-voice/bin/python cut_s8.py && ../../../../.venv-voice/bin/python make_s8.py
cut_s8.py cuts both lines from voice/dialogue-full.wav (version A picks, take s08-a) and ages Mummy's with the APPROVED
old-Mummy post chain (OLD-MUMMY-RECIPE.md, age_voice.py defaults, the same as scenes 1 and 7). This file lays the
scene out on director/PLAN-scene8.md's times: the hall (room only), the shoes on the tile, CUT outside (the dusk lane),
her line split in three around the boys' shot, the ringleader's "Pagal Dadi!", the boys' chappals running off, her hold.
"Pagal Dadi!" is Tinku (the ringleader's voice since the hook, 2026-12-04): take s08-tinku-a v3 (2026-12-08).
No humming (the script's "her cheerful humming": no take exists). Voice + rough layout for listening, no music.
"""
import json, sys
sys.path.insert(0, ".")
from s8lib import *

HK = "../../sound/hook/src/"
C = json.load(open("s8-cut.json"))
M, B = C["08-mummy-suno"], C["08-boy-pagal-dadi"]
Ym, Yb = load(M["file"]), load(B["file"])
PHm, PHb = M["measure"]["phrases_s"], B["measure"]["phrases_s"]   # phrases relative to speech onset
Pm, Pb = M["handle_pre"], B["handle_pre"]

T = {}
T["trunk"] = 0.00        # S8-01a (dissolve in from S7-H3-cu ends here): kneeling at the open trunk
T["face"] = 2.00         # S8-01b close: the tiny shoes up by her face, a bright smile
T["insert"] = 4.00       # S8-02a: her hands set the shoes down by the door, side by side
T["tap1"], T["tap2"] = 4.30, 4.62
T["hands_off"] = 4.85    # S8-02i, then S8-02b (the shoes alone, the open door, dusk) to the cut
T["lane_in"] = 6.30      # J: the lane and the boys' chatter/chappals come in under the shoes
T["gate"] = 6.80         # S8-03 her close-up at the gate
T["m1"] = 7.15           # "Suno!"
T["boys"] = T["m1"] + PHm[0][1] + 0.08        # S8-04a/b: the boys going by, they stop and turn
T["m2"] = T["boys"] + 0.25                    # "Mera Beta nahi dikha?" off screen over the boys
T["back"] = T["m2"] + (PHm[1][1] - PHm[1][0]) + 0.12   # back on her close-up
T["m3"] = T["back"] + 0.20                    # "Tumhare saath hi padhta hai."
T["m3_end"] = T["m3"] + PHm[2][1] - PHm[2][0]
T["boys2"] = T["m3_end"] + 0.26               # S8-05a: they back off a step
T["b"] = T["boys2"] + 0.15                    # the nervous laugh, then "Pagal Dadi!"
T["b_end"] = T["b"] + PHb[-1][1] - PHb[0][0]
T["run"] = T["b_end"] + 0.02                  # S8-05b: they turn and run, out of frame
T["hold"] = T["run"] + 0.60                   # S8-06 her close-up, smiling, watching the lane
T["end"] = T["hold"] + 1.60                   # HOLD (script 1.2; slow pace 1.6), dissolve out to scene 9
T = {k: round(v, 2) for k, v in T.items()}

N = int((T["end"] + 0.4) * SR); out = np.zeros(N)
def put(x, at, g=0.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: N - i] * db(g); out[i:i + len(x)] += x
on = int(Pm * SR)
ref = rms(Ym[on:on + int(M["speech"] * SR)])
def lvl(x, rel): return x / rms(x) * ref * db(rel)

# Mummy, DIRECT, split in her two gaps: phrase 1 and 3 on her face, phrase 2 off screen over the boys (same level,
# she is a few steps away from them: a touch of distance only)
def seg(Y, pre, a, b, h0=0.12, h1=0.18):
    i, j = int((pre + a - h0) * SR), int((pre + b + h1) * SR)
    return fade(Y[max(0, i):j], 0.02, 0.06), h0
for k, key in enumerate(("m1", "m2", "m3")):
    s, h = seg(Ym, Pm, PHm[k][0], PHm[k][1])
    put(lp(s, 7000) if key == "m2" else s, T[key] - h, -1.0 if key == "m2" else 0.0)
# the ringleader (Tinku, s08-tinku-a v3), direct on his face, a little under her (he is a few steps off, nervous)
s, h = seg(Yb, Pb, PHb[0][0], PHb[-1][1])
put(s, T["b"] - h, -2.0)

# inside: a very low room (the hook's room tone, never digital zero), cloth in the trunk, the shoes on the tile
room = lvl(hp(load(HK + "fs-635732_612689.mp3", 60.0, T["gate"] + 0.6), 80), -42)
put(fade(room, 0.4, 0.3), 0.0)
cloth = lvl(hp(load(HK + "fs-154630_2592500.mp3", 2.10, 0.45), 900), -34)      # folded cloth lifted in the trunk
put(fade(cloth, 0.05, 0.2), 0.55)
for t in (T["tap1"], T["tap2"]):                                                   # a small sole set on tile
    tp = lvl(hp(load(HK + "fs-369889_1480854.mp3", 6.70, 0.25), 400), -30)
    put(fade(tp, 0.003, 0.1), t)
# outside: the dusk lane (the hook's felix.blume lane), in by J-cut under the shoes, then open
lane = lvl(lp(hp(load(HK + "fs-689356_1661766.mp3", 21.5, T["end"] - T["lane_in"] + 0.4), 150), 8000), -26)
put(fade(lane, 0.5, 0.4), T["lane_in"])
# chappals running off (the hook's slipper slap, a few receding steps)
for i in range(6):
    st = lvl(hp(load(HK + "fs-452865_9101469.mp3", 2.18, 0.16), 300), -26 - 3 * i)
    put(fade(st, 0.003, 0.06), T["run"] + 0.12 + i * 0.17)

out *= db(-1.0) / np.abs(out).max()
out = fade(out, 0.3, 0.4)
save("scene8-voice.wav", out)

info = dict(lines=C, layout=dict(
    times=T, frames_30fps={k: int(round(v * FPS)) for k, v in T.items()}, length=round(N / SR, 2),
    voice="Mummy DIRECT (aged, s08-a Kahani, version A as scene 7): 'Suno!' and 'Tumhare saath hi padhta hai.' on her "
          "close-up with lip flap; 'Mera Beta nahi dikha?' off screen over the boys. 'Pagal Dadi!' direct on the "
          "ringleader (lip flap): Tinku (LANEBOY, the hook's ringleader), take s08-tinku-a v3, nervous half laugh then the line.",
    sounds={"room": "fs-635732 (hook src), very low", "cloth": "fs-154630 (hook src)", "shoe taps": "fs-369889 (hook src)",
            "lane": "fs-689356 felix.blume (hook src)", "chappals": "fs-452865 (hook src)"},
    note="Freesound CC0/CC BY as in the hook; voice + rough layout for listening, not the final mix; no music; no humming"))
json.dump(info, open("s8.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(info["layout"], indent=1))
